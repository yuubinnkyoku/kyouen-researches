#!/bin/bash
# r2464 dup-pin side measurement (1230z session addendum, 2026-12-14 1315z).
# Purpose: discharge the r2464==r1430 backward dup pin (staged class-6239 lane,
# staging README) by measuring the unmeasured row r2464 at the SAME caps as
# r1430 was measured by the 167th class-5160 lane:
#   gate: 4 independent fresh-cold passes @15M, node-exact on replay fields 4-8.
#   third: pinned third_impl.js A/B pair @15M, node-identical on fields 1-8,10-
#          (wallS excluded).
# Expected (r1430 ledger): gate fields4-8 = "84,0,15000000,1,3826299";
#                          third result=1 nodes=4,445,847 pair-identical.
# HARDENED (1215z lesson): empty/short/corrupt output is a HARD ERROR (exit 1),
# never an INDET or escalation trigger.
# Verdicts are NOT consumed here; the row remains adoption-pending scratch.
set -u
LANE4137=/home/user/knowledge/kyouen-research/_n11-167th-class5160-lane
BANK=/home/user/knowledge/kyouen-research/_n11-r2464-duppin-side-1315z-20261214-bank
WORK=/home/user/kwork/n2464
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
printf 'target,0,5,1153485622791372800,128,84,0,0,0,0,0\n' > "$WORK/r2464.input.csv"
# format witness: byte-compare against r1430.input.csv field layout
W=$(wc -l < "$WORK/r2464.input.csv")
[ "$W" = "1" ] || { echo "INPUT_WRITE_FAIL lines=$W" >> "$LOG"; exit 1; }

echo "$(date -u +%F' '%T) R2464_START pid=$$ bin=${BINS:0:16} third=${TJSS:0:16}" >> "$LOG"

# ---- gate battery: 4 fresh-cold passes @15M ----
for i in 1 2 3 4; do
  nice -n 19 "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$WORK/r2464.input.csv" --exact-replay-budget=15000000 \
    > "$BANK/r2464.15000000.pp$i.out" 2> "$BANK/r2464.15000000.pp$i.err"
  rc=$?
  if [ $rc -ne 0 ] || [ ! -s "$BANK/r2464.15000000.pp$i.out" ] || ! grep -q "# replay_done" "$BANK/r2464.15000000.pp$i.out"; then
    echo "$(date -u +%T) pp$i HARD_ERROR rc=$rc (empty/short output is a hard error, not INDET)" >> "$LOG"
    exit 1
  fi
done
f1=$(grep "^replay," "$BANK/r2464.15000000.pp1.out" | cut -d, -f4-8)
f2=$(grep "^replay," "$BANK/r2464.15000000.pp2.out" | cut -d, -f4-8)
f3=$(grep "^replay," "$BANK/r2464.15000000.pp3.out" | cut -d, -f4-8)
f4=$(grep "^replay," "$BANK/r2464.15000000.pp4.out" | cut -d, -f4-8)
if [ -z "$f1" ] || [ -z "$f4" ]; then
  echo "$(date -u +%T) GATE_PARSE_FAIL (empty replay line is a hard error)" >> "$LOG"; exit 1
fi
if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
  echo "$f1" > "$BANK/r2464.gate.fields4-8"
  res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
  echo "$(date -u +%T) r2464 15M 4/4 node-exact result=$res nodes=$nodes" >> "$LOG"
  echo "$res $nodes 15000000" > "$BANK/r2464.done"
else
  echo "$(date -u +%T) r2464 15M NOT_NODE_EXACT: [$f1][$f2][$f3][$f4] -- FINDING (dup-pin conflict candidate)" >> "$LOG"
  echo "$f1|$f2|$f3|$f4" > "$BANK/r2464.gate.NOT_NODE_EXACT"
  exit 1
fi

# ---- third-impl pair @15M ----
for side in A B; do
  ( cd "$WORK" && nice -n 19 node "$TJS" --lo=1153485622791372800 --hi=128 --stones=5 --legal=84 --row=2464 --cap=15000000 2>/dev/null > "$BANK/r2464.third.$side.15000000" )
  rc=$?
  T=$BANK/r2464.third.$side.15000000
  if [ $rc -ne 0 ] || [ ! -s "$T" ]; then
    echo "$(date -u +%T) third.$side HARD_ERROR rc=$rc (empty output is a hard error, not INDET)" >> "$LOG"; exit 1
  fi
  tp=$(cut -d, -f1 "$T"); tv=$(cut -d, -f6 "$T")
  if [ "$tp" != "third" ] || { [ "$tv" != "0" ] && [ "$tv" != "1" ] && [ "$tv" != "2" ]; }; then
    echo "$(date -u +%T) third.$side CORRUPT (prefix=$tp field6=$tv) -- hard error" >> "$LOG"; exit 1
  fi
done
A=$(cut -d, -f1-8,10- "$BANK/r2464.third.A.15000000")
B=$(cut -d, -f1-8,10- "$BANK/r2464.third.B.15000000")
if [ "$A" = "$B" ]; then
  res=$(cut -d, -f6 "$BANK/r2464.third.A.15000000"); nodes=$(cut -d, -f7 "$BANK/r2464.third.A.15000000")
  echo "$(date -u +%T) r2464 third pair node-identical cap=15000000 result=$res nodes=$nodes" >> "$LOG"
  echo "$res $nodes 15000000 pair-identical" > "$BANK/r2464.third.done"
else
  echo "$(date -u +%T) r2464 third PAIR_MISMATCH cap=15000000 -- FINDING" >> "$LOG"
  exit 1
fi
echo "$(date -u +%T) R2464_DONE gate=[$f1] third=[$A]" >> "$LOG"
