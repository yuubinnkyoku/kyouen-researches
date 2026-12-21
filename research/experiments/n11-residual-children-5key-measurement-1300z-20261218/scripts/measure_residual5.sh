#!/bin/bash
# measure_residual5.sh -- direct df-pn measurement of the 5 residual children
# published by n11-19root-ifadopted-frontier-refresh-1230z-20261218 (addendum).
# Protocol (n11 lane convention):
#   gate : 4 fresh-cold passes @15M node budget, node-exact on replay fields
#          (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M battery (4 passes).
#   third: pinned third_impl.js A/B pair at the resolving cap, node-identical
#          on fields 1-8,10- (wallS excluded).
# k18cal bracket (gate 2 passes + third 1 run) before and after the battery,
# pins: gate `88,0,15000000,2,2794769`, third `third,k18cal,5,88,88,2,3206199,1825665`.
# Primary engine note: the pinned host bin (36542394eb3f7ab0) is a native cpp
# build unavailable in this sandbox (no compiler); the PRIMARY here is the
# published node-exact replica jsreplay.js (sha256 845856175d3c793a...) of the
# cpp exact-replay path, k18-calibrated against the same pins.
# Third engine: third_impl.js, byte-identical to the lane pin
# (sha256 08ea958ff59c3234...).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/output"
RAW="$OUT/raw"
mkdir -p "$RAW"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
K18_LO=1152921504606848033
K18_HI=268435456
CAP15=15000000
CAP30=30000000
ts() { date -u +%H:%M:%SZ; }
echo "RESIDUAL5_START $(ts) pid=$$"

# ---------- k18 calibration ----------
k18cal() {
  local tag="$1"
  printf 'k18cal,cal,5,%s,%s,88,0,0,0,0,0\n' "$K18_LO" "$K18_HI" > "$ROOT/input/k18.csv"
  for pp in pp1 pp2; do
    "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/k18.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
      | sed "s/^/k18cal,$CAP15,$pp,/" >> "$RAW/raw-k18cal-gate.txt"
  done
  "$NODE" "$THIRD" --lo=$K18_LO --hi=$K18_HI --stones=5 --legal=88 --row=k18cal --cap=$CAP15 --memo-power=22 \
    | sed "s/^/k18cal,$CAP15,third,/" >> "$RAW/raw-k18cal-third.txt"
  echo "K18CAL_$tag $(ts)"
}

# ---------- gate passes ----------
gate_pass() { # $1=keyid $2=lo $3=hi $4=legal $5=cap $6=passtag
  printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$1" "$2" "$3" "$4" > "$ROOT/input/gate-$1.csv"
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$1.csv" --exact-replay-budget=$5 --only=5 --memo=22 \
    | sed "s/^/$1,$5,$6,/" >> "$RAW/raw-gate-passes.txt"
}

# ---------- third runs ----------
third_run() { # $1=keyid $2=lo $3=hi $4=legal $5=cap $6=tag
  "$NODE" "$THIRD" --lo=$2 --hi=$3 --stones=5 --legal=$4 --row=$1 --cap=$5 --memo-power=22 \
    | sed "s/^/$1,$5,$6,/" >> "$RAW/raw-third.txt"
}

k18cal START

# keyid class lo hi
KEYS="93823 11779 1297036830121656320 131073
645317 19299 1153062242096250880 67633152
671129 20417 1155173373140013056 131072
550446 23482 1153203048571469824 16
744767 23482 1152921573611536384 16"

echo "$KEYS" | while read -r kid cls lo hi; do
  [ -z "${kid:-}" ] && continue
  # legal probe (third with cap=1 prints legalDerived without deciding)
  if [ ! -f "$RAW/legal-$kid.txt" ]; then
    "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --row=$kid --cap=1 --memo-power=22 \
      > "$RAW/legal-$kid.txt"
  fi
  legal=$(sed -n 's/^third,[^,]*,[^,]*,[^,]*,\([^,]*\),.*/\1/p' "$RAW/legal-$kid.txt")
  echo "LEGAL $kid derived=$legal $(ts)"
  # gate 4 fresh-cold passes @15M
  for pp in pp1 pp2 pp3 pp4; do
    gate_pass "$kid" "$lo" "$hi" "$legal" $CAP15 "$pp"
    echo "GATE $kid $pp done $(ts)"
  done
  # 30M battery if 4/4 INDET (assembler checks; driver re-runs battery rows)
  # battery decision is made by the assembler; to keep the driver single-pass
  # and resume-safe we always run the 30M battery rows for INDET keys after
  # inspecting the 15M results here:
  res15=$(awk -F, -v k="$kid" '$1==k && $3 ~ /^pp/ {print $10}' "$RAW/raw-gate-passes.txt" | sort -u)
  if [ "$res15" = "0" ]; then
    echo "BATTERY30M $kid start $(ts)"
    for pp in b1 b2 b3 b4; do
      gate_pass "$kid" "$lo" "$hi" "$legal" $CAP30 "$pp"
      echo "GATE30M $kid $pp done $(ts)"
    done
    capres=$CAP30
  else
    capres=$CAP15
  fi
  # third A/B pair at the resolving cap
  third_run "$kid" "$lo" "$hi" "$legal" $capres A
  echo "THIRD $kid A done $(ts)"
  third_run "$kid" "$lo" "$hi" "$legal" $capres B
  echo "THIRD $kid B done $(ts)"
done

k18cal END
echo "RESIDUAL5_DONE $(ts)"
