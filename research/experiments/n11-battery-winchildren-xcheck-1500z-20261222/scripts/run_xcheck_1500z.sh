#!/bin/bash
# run_xcheck_1500z.sh -- reproduces the 1500z battery-era WIN-children xcheck
# (three keys, two-impl, fresh cold-start) exactly as run on the 1500z host
# instance (sandbox host, 2 cores, node <v22). Deterministic engines are
# sha-pinned below; every run is a separate fresh process (fresh 2^22 TT).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
mkdir -p "$RAW"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
CAP15=15000000
CAP30=30000000
ts() { date -u +%H:%M:%SZ; }

sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

echo "XCHECK_START $(ts)"
# k18cal bracket (published lineage pins)
for pp in pp1 pp2; do
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/k18.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
    | grep '^replay,' | sed "s/^/k18cal,$CAP15,$pp,/" >> "$RAW/k18cal-gate.txt"
done
"$NODE" "$THIRD" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=$CAP15 --memo-power=22 \
  | sed "s/^/k18cal,$CAP15,third,/" >> "$RAW/k18cal-third.txt"

while read -r kid key legal_exp; do
  [ -z "${kid:-}" ] && continue
  lo="${key%%:*}"; hi="${key##*:}"
  # legal probe (cap=1 prints legalDerived without deciding)
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --row=$kid --cap=1 --memo-power=22 > "$RAW/legal-$kid.txt"
  printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal_exp" > "$ROOT/input/gate-$kid.csv"
  # gate 4 fresh-cold passes @15M
  for pp in pp1 pp2 pp3 pp4; do
    "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
      | grep '^replay,' | sed "s/^/$kid,$CAP15,$pp,/" >> "$RAW/gate-$kid.txt"
  done
  # 30M battery only for keys whose 15M gate is 4/4 INDET (162806)
  res15=$(awk -F, -v k="$kid" '$1==k && $3 ~ /^pp/ && $4=="replay" {print $10}' "$RAW/gate-$kid.txt" | sort -u)
  if [ "$res15" = "0" ]; then
    for pp in b1 b2 b3 b4; do
      "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP30 --only=5 --memo=22 \
        | grep '^replay,' | sed "s/^/$kid,$CAP30,$pp,/" >> "$RAW/gate-$kid.txt"
    done
    capres=$CAP30
  else
    capres=$CAP15
  fi
  # third A/B pair at the resolving cap
  for t in A B; do
    "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal_exp --row=$kid --cap=$capres --memo-power=22 \
      | sed "s/^/$kid,$capres,$t,/" >> "$RAW/third-$kid.txt"
  done
  echo "KEY_DONE $kid capres=$capres res15=$res15 $(ts)"
done < "$ROOT/input/keys-xcheck.txt"
python3 "$ROOT/scripts/compare_xcheck_1500z.py" > "$ROOT/output/compare-out.txt"
echo "XCHECK_END $(ts)"
