#!/bin/bash
# gen-verdict-csv.sh -- regenerate output/costchild-verdict-9211.csv
# PURELY from the append-only raw transcripts + input/keys-9211.txt.
# No hand-written values: every cell is derived and cross-checked.
# Fails closed (non-zero exit, no CSV write) on any inconsistency:
#   - a done key without 4 node-exact gate passes at the resolving cap
#   - a done key without a third A/B pair identical on engine fields
#   - legal mismatch between keys file, gate replay rows, third rows,
#     or the legal-{key}.txt probe
#   - key_lo/key_hi mismatch between keys file and engine rows
# Gate protocol: 4 fresh-cold passes @15M; 4/4 INDET (result 0) escalates
# to a 30M battery (4 passes). The resolving cap is the cap whose 4 passes
# all return result != 0. The CSV reports the resolving cap only.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
KEYS="$ROOT/input/keys-9211.txt"
OUT="$ROOT/output/costchild-verdict-9211.csv"
TMP="$(mktemp)"
trap 'rm -f "$TMP"' EXIT

echo "row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair" > "$TMP"

fail=0
for d in "$RAW"/done-*.txt; do
  row="$(basename "$d" .txt)"; row="${row#done-}"
  # --- keys file entry: row keylo:keyhi legal
  kline="$(awk -v r="$row" '$1==r {print; exit}' "$KEYS")"
  if [ -z "$kline" ]; then echo "FAIL $row: not in keys file" >&2; fail=1; continue; fi
  key="$(echo "$kline" | awk '{print $2}')"
  legal_keys="$(echo "$kline" | awk '{print $3}')"
  klo="${key%%:*}"; khi="${key#*:}"

  # --- gate rows at 15M (pp1..pp4)
  g15="$(grep "^$row,15000000," "$RAW/raw-gate-passes.txt" | grep ",replay,")"
  n15="$(echo "$g15" | grep -c "replay,")"
  # --- battery rows at 30M (b1..b4), if any
  g30="$(grep "^$row,30000000," "$RAW/raw-gate-passes.txt" | grep ",replay,")"
  n30="$(echo "$g30" | grep -c "replay," || true)"

  cap=""; verdict=""; nodes=""
  if [ "$n15" = "4" ]; then
    res15="$(echo "$g15" | awk -F, '{print $10}' | sort -u | tr '\n' ' ')"
    if [ "$(echo "$g15" | awk -F, '{print $10}' | sort -u | wc -l)" = "1" ] && [ "$res15" != "0 " ]; then
      cap=15000000
    elif [ "$n30" = "4" ]; then
      cap=30000000
    fi
  elif [ "$n30" = "4" ]; then
    cap=30000000
  fi
  if [ -z "$cap" ]; then echo "FAIL $row: no 4-pass resolving cap (n15=$n15 n30=$n30)" >&2; fail=1; continue; fi

  grows="$( [ "$cap" = "15000000" ] && echo "$g15" || echo "$g30" )"
  # node-exactness on (legal,is_or,budget,result,nodes) = fields 7..11
  sig="$(echo "$grows" | awk -F, '{print $7","$8","$9","$10","$11}' | sort -u | wc -l)"
  if [ "$sig" != "1" ]; then echo "FAIL $row: gate passes not node-exact at cap $cap" >&2; fail=1; continue; fi
  glegal="$(echo "$grows" | awk -F, 'NR==1{print $7}')"
  verdict="$(echo "$grows" | awk -F, 'NR==1{print $10}')"
  nodes="$(echo "$grows" | awk -F, 'NR==1{print $11}')"
  gklo="$(echo "$grows" | awk -F, 'NR==1{print $13}')"
  gkhi="$(echo "$grows" | awk -F, 'NR==1{print $14}')"
  if [ "$gklo" != "$klo" ] || [ "$gkhi" != "$khi" ]; then echo "FAIL $row: gate key mismatch" >&2; fail=1; continue; fi
  if [ "$glegal" != "$legal_keys" ]; then echo "FAIL $row: legal mismatch gate=$glegal keys=$legal_keys" >&2; fail=1; continue; fi
  # legal probe file cross-check
  lfile="$RAW/legal-$row.txt"
  if [ -f "$lfile" ]; then
    llegal="$(awk -F, '$1=="third" && $2=="'"$row"'" {print $5; exit}' "$lfile")"
    if [ "$llegal" != "$legal_keys" ]; then echo "FAIL $row: legal probe mismatch ($llegal vs $legal_keys)" >&2; fail=1; continue; fi
  fi

  # --- third A/B pair at the resolving cap
  trows="$(grep "^$row,$cap," "$RAW/raw-third.txt" | grep ",third,$row,")"
  if [ "$(echo "$trows" | grep -c "third,$row,")" != "2" ]; then echo "FAIL $row: third pair not 2 rows" >&2; fail=1; continue; fi
  # engine fields: 5..11 minus wall (field 12) -> use fields 5,6,7,8,9,10,11,13,14
  tsig="$(echo "$trows" | awk -F, '{print $5","$6","$7","$8","$9","$10","$11","$13","$14}' | sort -u | wc -l)"
  if [ "$tsig" != "1" ]; then echo "FAIL $row: third A/B not identical on engine fields" >&2; fail=1; continue; fi
  tlegal="$(echo "$trows" | awk -F, 'NR==1{print $7}')"
  tverdict="$(echo "$trows" | awk -F, 'NR==1{print $9}')"
  tnodes="$(echo "$trows" | awk -F, 'NR==1{print $10}')"
  tklo="$(echo "$trows" | awk -F, 'NR==1{print $13}')"
  tkhi="$(echo "$trows" | awk -F, 'NR==1{print $14}')"
  if [ "$tlegal" != "$legal_keys" ] || [ "$tklo" != "$klo" ] || [ "$tkhi" != "$khi" ]; then echo "FAIL $row: third legal/key mismatch" >&2; fail=1; continue; fi
  if [ "$tverdict" != "$verdict" ]; then echo "FAIL $row: gate/third verdict disagree ($verdict vs $tverdict)" >&2; fail=1; continue; fi

  echo "$row,$key,$legal_keys,$cap,$verdict,$nodes,$tverdict,$tnodes,$cap,identical" >> "$TMP"
done

if [ "$fail" != "0" ]; then echo "ABORT: inconsistencies found, CSV not written" >&2; exit 1; fi
mv "$TMP" "$OUT"
echo "OK: $(($(wc -l < "$OUT") - 1)) rows written to $OUT"
