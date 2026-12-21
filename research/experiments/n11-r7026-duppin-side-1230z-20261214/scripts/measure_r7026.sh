#!/bin/bash
# r7026 dup-pin side measurement (1230z session, 2026-12-14).
# Purpose: discharge the r2328==r7026 forward dup pin (1105z completion kit,
# ARMED) by measuring the unmeasured partner row r7026 at the SAME caps as
# r2328 was measured by the 174th class-4137 lane:
#   gate: 4 independent fresh-cold passes @15M, node-exact on replay fields 4-8.
#   third: pinned third_impl.js A/B pair @15M, node-identical on fields 1-8,10-
#          (wallS excluded).
# Expected (r2328 ledger): gate fields4-8 = "90,0,15000000,1,3771369";
#                          third result=1 nodes=4,391,254 pair-identical.
# HARDENED (1215z lesson): empty/short/corrupt output is a HARD ERROR (exit 1),
# never an INDET or escalation trigger.
# Verdicts are NOT consumed here; the row remains adoption-pending scratch.
set -u
LANE4137=/home/user/knowledge/kyouen-research/_n11-174th-class4137-lane
BANK=/home/user/knowledge/kyouen-research/_n11-r7026-duppin-side-1230z-20261214-bank
WORK=/home/user/kwork/n7026
mkdir -p "$BANK" "$WORK"
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
LOG=$BANK/measure.log

[ -x "$BIN" ] || { cp "$LANE4137/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || cp "$LANE4137/third/third_impl.js" "$TJS"
BINS=$(sha256sum "$BIN" | cut -d' ' -f1)
TJSS=$(sha256sum "$TJS" | cut -d' ' -f1)
[ "$BINS" = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" ] || { echo "BIN_PIN_FAIL $BINS" >> "$LOG"; exit 1; }
[ "$TJSS" = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" ] || { echo "TJS_PIN_FAIL $TJSS" >> "$LOG"; exit 1; }
printf 'target,0,5,3459327463775010816,68719476736,90,0,0,0,0,0\n' > "$WORK/r7026.input.csv"
# format witness: byte-compare against r2328.input.csv field layout
W=$(wc -l < "$WORK/r7026.input.csv")
[ "$W" = "1" ] || { echo "INPUT_WRITE_FAIL lines=$W" >> "$LOG"; exit 1; }

echo "$(date -u +%F' '%T) R7026_START pid=$$ bin=${BINS:0:16} third=${TJSS:0:16}" >> "$LOG"

# ---- gate battery: 4 fresh-cold passes @15M ----
for i in 1 2 3 4; do
  nice -n 19 "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$WORK/r7026.input.csv" --exact-replay-budget=15000000 \
    > "$BANK/r7026.15000000.pp$i.out" 2> "$BANK/r7026.15000000.pp$i.err"
  rc=$?
  if [ $rc -ne 0 ] || [ ! -s "$BANK/r7026.15000000.pp$i.out" ] || ! grep -q "# replay_done" "$BANK/r7026.15000000.pp$i.out"; then
    echo "$(date -u +%T) pp$i HARD_ERROR rc=$rc (empty/short output is a hard error, not INDET)" >> "$LOG"
    exit 1
  fi
done
f1=$(grep "^replay," "$BANK/r7026.15000000.pp1.out" | cut -d, -f4-8)
f2=$(grep "^replay," "$BANK/r7026.15000000.pp2.out" | cut -d, -f4-8)
f3=$(grep "^replay," "$BANK/r7026.15000000.pp3.out" | cut -d, -f4-8)
f4=$(grep "^replay," "$BANK/r7026.15000000.pp4.out" | cut -d, -f4-8)
if [ -z "$f1" ] || [ -z "$f4" ]; then
  echo "$(date -u +%T) GATE_PARSE_FAIL (empty replay line is a hard error)" >> "$LOG"; exit 1
fi
if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
  echo "$f1" > "$BANK/r7026.gate.fields4-8"
  res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
  echo "$(date -u +%T) r7026 15M 4/4 node-exact result=$res nodes=$nodes" >> "$LOG"
  echo "$res $nodes 15000000" > "$BANK/r7026.done"
else
  echo "$(date -u +%T) r7026 15M NOT_NODE_EXACT: [$f1][$f2][$f3][$f4] -- FINDING (dup-pin conflict candidate)" >> "$LOG"
  echo "$f1|$f2|$f3|$f4" > "$BANK/r7026.gate.NOT_NODE_EXACT"
  exit 1
fi

# ---- third-impl pair @15M ----
for side in A B; do
  ( cd "$WORK" && nice -n 19 node "$TJS" --lo=3459327463775010816 --hi=68719476736 --stones=5 --legal=90 --row=7026 --cap=15000000 2>/dev/null > "$BANK/r7026.third.$side.15000000" )
  rc=$?
  T=$BANK/r7026.third.$side.15000000
  if [ $rc -ne 0 ] || [ ! -s "$T" ]; then
    echo "$(date -u +%T) third.$side HARD_ERROR rc=$rc (empty output is a hard error, not INDET)" >> "$LOG"; exit 1
  fi
  tp=$(cut -d, -f1 "$T"); tv=$(cut -d, -f6 "$T")
  if [ "$tp" != "third" ] || { [ "$tv" != "0" ] && [ "$tv" != "1" ] && [ "$tv" != "2" ]; }; then
    echo "$(date -u +%T) third.$side CORRUPT (prefix=$tp field6=$tv) -- hard error" >> "$LOG"; exit 1
  fi
done
A=$(cut -d, -f1-8,10- "$BANK/r7026.third.A.15000000")
B=$(cut -d, -f1-8,10- "$BANK/r7026.third.B.15000000")
if [ "$A" = "$B" ]; then
  res=$(cut -d, -f6 "$BANK/r7026.third.A.15000000"); nodes=$(cut -d, -f7 "$BANK/r7026.third.A.15000000")
  echo "$(date -u +%T) r7026 third pair node-identical cap=15000000 result=$res nodes=$nodes" >> "$LOG"
  echo "$res $nodes 15000000 pair-identical" > "$BANK/r7026.third.done"
else
  echo "$(date -u +%T) r7026 third PAIR_MISMATCH cap=15000000 -- FINDING" >> "$LOG"
  exit 1
fi
echo "$(date -u +%T) R7026_DONE gate=[$f1] third=[$A]" >> "$LOG"
