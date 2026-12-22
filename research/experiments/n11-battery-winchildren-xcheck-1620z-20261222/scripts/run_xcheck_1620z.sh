#!/bin/bash
# run_xcheck_1620z.sh -- independent fresh-cold reproduction (1620z session,
# second host instance) of the four new battery-era STOP_FIRST_WIN WIN
# children published on 2026-12-22:
#   392668  (class-14568 WIN child, key 1225119836133130240:34, legal 98)
#   547560  (class-16246 WIN child, key 1153203082696327168:0, legal 84)
#   528105  (class-16246 WIN child, key 1153203013976854528:0, legal 88)
#   547566  (class-16246 WIN child, key 1152921504606847488:134250560, legal 103)
# Two-impl protocol identical to the 1500z winchildren xcheck: k18cal bracket
# first, then per key: legal probe -> gate 4 fresh-cold passes @15M ->
# third A/B @15M (547566 additionally A30/B30 @30M, the published
# escalation). Engines are sha-pinned below; every measurement is a
# separate fresh process (fresh 2^22 TT). Stages exist so each stage fits
# the 300s command budget; pass pairs run 2-parallel on 2 cores (ordering
# within a raw file is not part of the comparison; each row carries its
# pass tag).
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

stage_k18cal() {
  echo "XCHECK_1620Z_K18CAL_START $(ts)"
  for pp in pp1 pp2; do
    "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/k18.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
      | grep '^replay,' | sed "s/^/k18cal,$CAP15,$pp,/" >> "$RAW/k18cal-gate.txt"
  done
  for t in A B; do
    "$NODE" "$THIRD" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=$CAP15 --memo-power=22 \
      | sed "s/^/k18cal,$CAP15,$t,/" >> "$RAW/k18cal-third.txt"
  done
  echo "XCHECK_1620Z_K18CAL_DONE $(ts)"
}

keyvars() {
  kid="$1"
  line=$(grep -E "^$kid " "$ROOT/input/keys-xcheck.txt")
  key=$(echo "$line" | awk '{print $2}')
  legal_exp=$(echo "$line" | awk '{print $3}')
  lo="${key%%:*}"; hi="${key##*:}"
}

stage_legal() {
  keyvars "$1"
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --row=$kid --cap=1 --memo-power=22 > "$RAW/legal-$kid.txt"
  printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal_exp" > "$ROOT/input/gate-$kid.csv"
  echo "LEGAL_DONE $kid $(ts)"
}

stage_gate12() {
  keyvars "$1"
  for pp in pp1 pp2; do
    ( "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
      | grep '^replay,' | sed "s/^/$kid,$CAP15,$pp,/" >> "$RAW/gate-$kid.txt" ) &
  done
  wait
  echo "GATE12_DONE $kid $(ts)"
}

stage_gate34() {
  keyvars "$1"
  for pp in pp3 pp4; do
    ( "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
      | grep '^replay,' | sed "s/^/$kid,$CAP15,$pp,/" >> "$RAW/gate-$kid.txt" ) &
  done
  wait
  echo "GATE34_DONE $kid $(ts)"
}

stage_third() {
  keyvars "$1"
  for t in A B; do
    ( "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal_exp --row=$kid --cap=$CAP15 --memo-power=22 \
      | sed "s/^/$kid,$CAP15,$t,/" >> "$RAW/third-$kid.txt" ) &
  done
  wait
  echo "THIRD_DONE $kid $(ts)"
}

stage_third30() {
  keyvars "$1"
  for t in A30 B30; do
    ( "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal_exp --row=$kid --cap=$CAP30 --memo-power=22 \
      | sed "s/^/$kid,$CAP30,$t,/" >> "$RAW/third-$kid.txt" ) &
  done
  wait
  echo "THIRD30_DONE $kid $(ts)"
}

stage_key() {
  kid="$1"
  stage_legal "$kid"
  stage_gate12 "$kid"
  stage_gate34 "$kid"
  stage_third "$kid"
  if [ "$kid" = "547566" ]; then stage_third30 "$kid"; fi
  echo "KEY_DONE $kid capres=$( [ "$kid" = "547566" ] && echo $CAP30 || echo $CAP15 ) $(ts)"
}

case "${1:-}" in
  k18cal) stage_k18cal ;;
  legal) stage_legal "$2" ;;
  gate12) stage_gate12 "$2" ;;
  gate34) stage_gate34 "$2" ;;
  third) stage_third "$2" ;;
  third30) stage_third30 "$2" ;;
  key) stage_key "$2" ;;
  all)
    stage_k18cal
    while read -r kid rest; do [ -z "${kid:-}" ] && continue; stage_key "$kid"; done < "$ROOT/input/keys-xcheck.txt"
    echo "XCHECK_1620Z_ALL_DONE $(ts)"
    ;;
  *) echo "usage: $0 {k18cal|legal|gate12|gate34|third|third30|key|all} [kid]"; exit 2 ;;
esac
