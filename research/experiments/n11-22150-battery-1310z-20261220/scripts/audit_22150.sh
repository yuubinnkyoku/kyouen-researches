#!/bin/bash
# audit_22150.sh -- audit-first re-parse of the 51 published done keys (2215z takeover)
# Row formats (driver prepend kid,cap,tag,):
#   gate:  kid,cap,pp,replay,order,stones,legal,is_or,budget,result,nodes,wall_s,lo,hi
#   third: kid,cap,tag,third,row,stones,legal,legalDerived,result,nodes,ttHits,wallS,lo,hi,clean,quads,ttOverwrites,memoPower
# Pair-identical = all fields except wallS (field 12).
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
RAW="$ROOT/output/raw"
PASS=0; FAIL=0; REMAIN=0
fail() { echo "AUDIT_FAIL $*"; FAIL=$((FAIL+1)); }

# 1. k18cal pins from published raws
gp=$(grep ',replay,' "$RAW/raw-k18cal-gate.txt" | awk -F, '{print $10","$11}')
ng=$(echo "$gp" | sort -u)
if [ "$ng" = "2,2794769" ]; then echo "k18cal gate pins OK ($(echo "$gp" | grep -c .) rows, all result=2 nodes=2794769)"; else fail "k18cal gate pins: $ng"; fi
tp=$(grep ',third,' "$RAW/raw-k18cal-third.txt" | awk -F, '{print $7","$8","$9","$10","$11","$17}')
nt=$(echo "$tp" | sort -u)
if [ "$nt" = "88,88,2,3206199,1825665,ttOverwrites=66792" ]; then echo "k18cal third pins OK ($(echo "$tp" | grep -c .) rows)"; else fail "k18cal third pins: $nt"; fi

# 2. per-key audit (done keys only)
while read -r kid key legal_exp; do
  [ -z "${kid:-}" ] && continue
  if [ ! -f "$RAW/done-$kid.txt" ]; then REMAIN=$((REMAIN+1)); continue; fi
  ok=1
  # gate: exactly 4 pp rows @15M, node-exact (all 4 identical on replay fields), result=2
  g=$(grep ',replay,' "$RAW/gate-$kid.txt" 2>/dev/null | awk -F, -v c=15000000 '$2==c && $3 ~ /^pp[0-9]+$/ {print $7","$8","$9","$10","$11}')
  gn=$(echo "$g" | grep -c .)
  gu=$(echo "$g" | sort -u | grep -c .)
  if [ "$gn" != "4" ] || [ "$gu" != "1" ]; then fail "$kid gate rows=$gn unique=$gu"; ok=0; fi
  res_g=$(echo "$g" | awk -F, '{print $4}' | sort -u)
  if [ "$res_g" != "2" ]; then fail "$kid gate result=$res_g (expected 2=LOSS)"; ok=0; fi
  b=$(grep ',replay,' "$RAW/gate-$kid.txt" 2>/dev/null | awk -F, '$2==30000000' | grep -c .)
  [ "$b" = "0" ] || { fail "$kid has $b 30M battery rows"; ok=0; }
  # third A/B pair (identical except wallS field 12)
  tA=$(grep ',third,' "$RAW/third-$kid.txt" 2>/dev/null | awk -F, '$3=="A"')
  tB=$(grep ',third,' "$RAW/third-$kid.txt" 2>/dev/null | awk -F, '$3=="B"')
  [ -n "$tA" ] || { fail "$kid no third A row"; ok=0; }
  [ -n "$tB" ] || { fail "$kid no third B row"; ok=0; }
  if [ -n "$tA" ] && [ -n "$tB" ]; then
    pA=$(echo "$tA" | awk -F, '{s=""; for(i=1;i<=NF;i++) if(i!=12 && i!=3) s=s $i "|"; print s}')
    pB=$(echo "$tB" | awk -F, '{s=""; for(i=1;i<=NF;i++) if(i!=12 && i!=3) s=s $i "|"; print s}')
    [ "$pA" = "$pB" ] || { fail "$kid third A/B pair mismatch (non-wallS)"; ok=0; }
    tres=$(echo "$tA" | awk -F, '{print $9}')
    [ "$tres" = "2" ] || { fail "$kid third verdict=$tres (expected 2)"; ok=0; }
    legal_d=$(echo "$tA" | awk -F, '{print $8}')
    [ "$legal_d" = "$legal_exp" ] || { fail "$kid legal derived=$legal_d expected=$legal_exp"; ok=0; }
  fi
  e=$(grep ',third,' "$RAW/third-$kid.txt" 2>/dev/null | awk -F, '$3=="A30" || $3=="B30"' | grep -c .)
  [ "$e" = "0" ] || { fail "$kid has A30/B30 escalation rows"; ok=0; }
  dm=$(cat "$RAW/done-$kid.txt")
  case "$dm" in
    *"capres=15000000 res15=2"*) : ;;
    *) fail "$kid done marker: $dm"; ok=0 ;;
  esac
  [ $ok = 1 ] && PASS=$((PASS+1))
done < "$ROOT/input/keys-22150.txt"

# 3. merged raw prefix determinism
cp "$RAW/raw-gate-passes.txt" /tmp/pub-gate.txt
cp "$RAW/raw-third.txt" /tmp/pub-third.txt
bash "$ROOT/scripts/merge_raw_22150.sh" >/dev/null
if head -c "$(stat -c%s /tmp/pub-gate.txt)" "$RAW/raw-gate-passes.txt" | cmp -s - /tmp/pub-gate.txt; then
  echo "merged gate: published merged raw is byte-exact prefix of full rebuild OK"
else
  fail "merged gate prefix mismatch"
fi
if head -c "$(stat -c%s /tmp/pub-third.txt)" "$RAW/raw-third.txt" | cmp -s - /tmp/pub-third.txt; then
  echo "merged third: published merged raw is byte-exact prefix of full rebuild OK"
else
  fail "merged third prefix mismatch"
fi
echo "AUDIT done_keys_pass=$PASS done_keys_fail=$FAIL remaining_unmeasured=$REMAIN"
