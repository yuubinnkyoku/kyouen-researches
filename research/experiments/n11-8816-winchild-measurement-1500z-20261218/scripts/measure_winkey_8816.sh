#!/bin/bash
# measure_winkey_8816.sh -- full-protocol re-measurement of the 8816 win child
# (s5_index 313364, key 5764607797912141824:65600) after the mid-session
# environment reset lost the first battery's raw transcripts.
# Protocol identical to the 1300z residual5 kit (gate 4 fresh-cold passes
# @15M + third A/B at the resolving cap; k18cal brackets both ends).
# Resume-safe per-pass atomic files, max 2 concurrent engine processes.
# Usage: CHUNK_CMD=k18start|k18end|main
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
CAP15=15000000
KID=313364; LO=5764607797912141824; HI=65600
mkdir -p "$RAW" "$ROOT/input"
ts() { date -u +%H:%M:%SZ; }

gate_pass() { # $1=tag
  local out="$RAW/gate-$KID-$1.txt" tmp="$RAW/.tmp-gate-$1"
  [ -s "$out" ] && return 0
  printf '%s,res,5,%s,%s,88,0,0,0,0,0\n' "$KID" "$LO" "$HI" > "$ROOT/input/gate-$KID.csv"
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$KID.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
    | sed "s/^/$KID,$CAP15,$1,/" > "$tmp"
  mv "$tmp" "$out"
}
third_run() { # $1=tag
  local out="$RAW/third-$KID-$1.txt" tmp="$RAW/.tmp-third-$1"
  [ -s "$out" ] && return 0
  "$NODE" "$THIRD" --lo=$LO --hi=$HI --stones=5 --legal=88 --row=$KID --cap=$CAP15 --memo-power=22 \
    | sed "s/^/$KID,$CAP15,$1,/" > "$tmp"
  mv "$tmp" "$out"
}
k18cal() {
  local tag="$1"
  printf 'k18cal,cal,5,%s,%s,88,0,0,0,0,0\n' "1152921504606848033" "268435456" > "$ROOT/input/k18.csv"
  for pp in k1 k2; do
    local out="$RAW/k18cal-gate-$tag-$pp.txt" tmp="$RAW/.tmp-k18g-$tag-$pp"
    [ -s "$out" ] && continue
    "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/k18.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
      | sed "s/^/k18cal,$CAP15,$pp,/" > "$tmp"
    mv "$tmp" "$out"
  done
  local out="$RAW/k18cal-third-$tag.txt" tmp="$RAW/.tmp-k18t-$tag"
  if [ ! -s "$out" ]; then
    "$NODE" "$THIRD" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=$CAP15 --memo-power=22 \
      | sed "s/^/k18cal,$CAP15,third,/" > "$tmp"
    mv "$tmp" "$out"
  fi
  echo "K18CAL_$tag $(ts)"
}

cmd="${CHUNK_CMD:-main}"
case "$cmd" in
  k18start) k18cal START; exit 0;;
  k18end) k18cal END; exit 0;;
esac

if [ ! -s "$RAW/legal-$KID.txt" ]; then
  "$NODE" "$THIRD" --lo=$LO --hi=$HI --stones=5 --row=$KID --cap=1 --memo-power=22 > "$RAW/.tmp-legal"
  mv "$RAW/.tmp-legal" "$RAW/legal-$KID.txt"
fi
echo "LEGAL $KID $(sed -n 's/^third,[^,]*,[^,]*,[^,]*,\([^,]*\),.*/derived=\1/p' "$RAW/legal-$KID.txt") $(ts)"
gate_pass pp1 & gate_pass pp2 & wait
echo "GATE pp1+pp2 done $(ts)"
gate_pass pp3 & gate_pass pp4 & wait
echo "GATE pp3+pp4 done $(ts)"
third_run A & third_run B & wait
echo "THIRD A+B done $(ts)"
echo "WINKEY_DONE $(ts)"
