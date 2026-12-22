#!/bin/bash
# measure_one_6475.sh KID KEY LEGAL_EXP -- measure a single class-6475 cost
# child under the n11 lane protocol (gate 4 fresh-cold passes @15M, 4/4 INDET
# -> 30M battery; third A/B pair at the resolving cap, third INDET at cap ->
# A30/B30 escalation @30M; STOP_AT_WIN honored by the caller's launch loop).
# Per-key raw files (gate-$kid.txt / third-$kid.txt) use the exact row format
# of the kit's raw-gate-passes.txt / raw-third.txt so the merge is a pure
# concatenation in published priority order. Resume-safe via skip-grep on the
# per-key files. Adapted from the published 6419 kit per-key pattern
# (measure_one_6475.sh lineage: 22150 1520z -> 6419 0155z -> here; same
# engines, same pins, same protocol) for the 0250z class-6475 battery
# (from-scratch start on a remote execution host).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
mkdir -p "$RAW"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
CAP15=15000000
CAP30=30000000
kid="$1"; key="$2"; legal_exp="$3"
lo="${key%%:*}"; hi="${key##*:}"
ts() { date -u +%H:%M:%SZ; }

sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

echo "ONE_START $kid $(ts)"
# legal probe (third with cap=1 prints legalDerived without deciding)
if [ ! -f "$RAW/legal-$kid.txt" ]; then
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --row=$kid --cap=1 --memo-power=22 > "$RAW/legal-$kid.txt"
fi
legal=$(sed -n 's/^third,[^,]*,[^,]*,[^,]*,\([^,]*\),.*/\1/p' "$RAW/legal-$kid.txt")
echo "LEGAL $kid derived=$legal expected=$legal_exp $(ts)"
if [ "$legal" != "$legal_exp" ]; then
  echo "LEGAL_MISMATCH $kid derived=$legal expected=$legal_exp $(ts)" >> "$RAW/legal-mismatch.log"
fi

gate_pass() { # $1=cap $2=passtag
  if grep -q "^$kid,$1,$2,replay," "$RAW/gate-$kid.txt" 2>/dev/null; then return 0; fi
  printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$1 --only=5 --memo=22 \
    | sed "s/^/$kid,$1,$2,/" >> "$RAW/gate-$kid.txt"
  echo "GATE $kid $2 done $(ts)"
}
third_run() { # $1=cap $2=tag
  if grep -q "^$kid,$1,$2,third," "$RAW/third-$kid.txt" 2>/dev/null; then return 0; fi
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$1 --memo-power=22 \
    | sed "s/^/$kid,$1,$2,/" >> "$RAW/third-$kid.txt"
  echo "THIRD $kid $2 done $(ts)"
}

for pp in pp1 pp2 pp3 pp4; do gate_pass $CAP15 "$pp"; done
res15=$(awk -F, -v k="$kid" '$1==k && $3 ~ /^pp/ && $4=="replay" {print $10}' "$RAW/gate-$kid.txt" | sort -u)
if [ "$res15" = "0" ]; then
  echo "BATTERY30M $kid start $(ts)"
  for pp in b1 b2 b3 b4; do gate_pass $CAP30 "$pp"; done
  capres=$CAP30
else
  capres=$CAP15
fi
third_run $capres A
third_run $capres B
tresA=$(awk -F, -v k="$kid" -v c="$capres" '$1==k && $2==c && $3=="A" {print $9}' "$RAW/third-$kid.txt" | tail -1)
if [ "$tresA" = "0" ]; then
  echo "THIRD_INDET_AT_CAP $kid escalating A30/B30 @30M $(ts)"
  third_run $CAP30 A30
  third_run $CAP30 B30
fi
echo "KEY_DONE $kid capres=$capres res15=$res15 $(ts)" | tee -a "$RAW/done-$kid.txt"
resfin=$(awk -F, -v k="$kid" -v c="$capres" '$1==k && $2==c && $4=="replay" && ($3 ~ /^pp[0-9]/ || $3 ~ /^b[0-9]/) {print $10}' "$RAW/gate-$kid.txt" | sort -u)
if [ "${STOP_AT_WIN:-1}" = "1" ] && [ "$resfin" = "1" ]; then
  echo "STOP_FIRST_WIN $kid $(ts)" | tee -a "$RAW/stop-first-win.txt"
fi
echo "ONE_END $kid $(ts)"
