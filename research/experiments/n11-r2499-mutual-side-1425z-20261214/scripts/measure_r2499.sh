#!/bin/bash
# r2499==r2560 mutual-pair side measurement (1230z session addendum, 2026-12-14 1425z).
# Purpose: early discharge of the r2499==r2560 mutual dup pin (r2560 measured
# by the running lane8247; r2499 is the lane6239 last row, not yet lane-measured):
#   r2499 == r2560 (class 6239 lane last row; partner class 8247, running lane8247)
# Per row: gate 4 independent fresh-cold passes @15M node-exact on replay fields 4-8;
#          third pinned third_impl.js A/B pair @15M node-identical on fields 1-8,10-
#          (wallS excluded). Third cap 15M matches the partner lane8247 third.
# Expected ledger (partner, re-read this session from _n11-222nd-class8247-lane/output):
#   r2499 expected: gate fields4-8 = "88,0,15000000,1,4220602"; third result=1 nodes=4836443
#          pair-identical (secondary 2741194, ttOverwrites 802800).


# HARDENED (1215z lesson): empty/short/corrupt output is a HARD ERROR (exit 1),
# never an INDET or escalation trigger.
# RESUME-SAFE: fully-done rows are skipped; completed gate passes (replay_done
# marker) and completed third sides are skipped (environment mortality lesson).
# Verdicts are NOT consumed here; all rows remain adoption-pending scratch.
set -u
SRC=/home/user/knowledge/kyouen-research/_n11-222nd-class8247-lane
BANK=/home/user/knowledge/kyouen-research/_n11-r2499-mutual-side-1425z-20261214-bank
WORK=/home/user/kwork/n2499
mkdir -p "$BANK" "$WORK"
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
[ -x "$BIN" ] || { cp "$SRC/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || cp "$SRC/third/third_impl.js" "$TJS"
BINS=$(sha256sum "$BIN" | cut -d' ' -f1)
TJSS=$(sha256sum "$TJS" | cut -d' ' -f1)
[ "$BINS" = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" ] || { echo "BIN_PIN_FAIL $BINS" >> "$BANK/measure.log"; exit 1; }
[ "$TJSS" = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" ] || { echo "TJS_PIN_FAIL $TJSS" >> "$BANK/measure.log"; exit 1; }

echo "$(date -u +%F' '%T) R2499MUT_START pid=$$ bin=${BINS:0:16} third=${TJSS:0:16}" >> "$BANK/measure.log"

measure_row() {
  row=$1; lo=$2; hi=$3; legal=$4
  if [ -s "$BANK/r${row}.done" ] && [ -s "$BANK/r${row}.third.done" ]; then
    echo "$(date -u +%T) r$row SKIP (done)" >> "$BANK/measure.log"; return 0
  fi
  printf 'target,0,5,%s,%s,%s,0,0,0,0,0\n' "$lo" "$hi" "$legal" > "$WORK/r${row}.input.csv"
  W=$(wc -l < "$WORK/r${row}.input.csv")
  [ "$W" = "1" ] || { echo "$(date -u +%T) r$row INPUT_WRITE_FAIL lines=$W" >> "$BANK/measure.log"; exit 1; }
  echo "$(date -u +%T) START r$row key=${lo}:${hi} legal=$legal" >> "$BANK/measure.log"
  for i in 1 2 3 4; do
    if [ -s "$BANK/r${row}.15000000.pp$i.out" ] && grep -q "# replay_done" "$BANK/r${row}.15000000.pp$i.out"; then
      continue
    fi
    nice -n 19 "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$WORK/r${row}.input.csv" --exact-replay-budget=15000000 \
      > "$BANK/r${row}.15000000.pp$i.out" 2> "$BANK/r${row}.15000000.pp$i.err"
    rc=$?
    if [ $rc -ne 0 ] || [ ! -s "$BANK/r${row}.15000000.pp$i.out" ] || ! grep -q "# replay_done" "$BANK/r${row}.15000000.pp$i.out"; then
      echo "$(date -u +%T) r$row pp$i HARD_ERROR rc=$rc (empty/short output is a hard error, not INDET)" >> "$BANK/measure.log"
      exit 1
    fi
  done
  f1=$(grep "^replay," "$BANK/r${row}.15000000.pp1.out" | cut -d, -f4-8)
  f2=$(grep "^replay," "$BANK/r${row}.15000000.pp2.out" | cut -d, -f4-8)
  f3=$(grep "^replay," "$BANK/r${row}.15000000.pp3.out" | cut -d, -f4-8)
  f4=$(grep "^replay," "$BANK/r${row}.15000000.pp4.out" | cut -d, -f4-8)
  if [ -z "$f1" ] || [ -z "$f4" ]; then
    echo "$(date -u +%T) r$row GATE_PARSE_FAIL (empty replay line is a hard error)" >> "$BANK/measure.log"; exit 1
  fi
  if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
    echo "$f1" > "$BANK/r${row}.gate.fields4-8"
    res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
    echo "$(date -u +%T) r$row 15M 4/4 node-exact result=$res nodes=$nodes" >> "$BANK/measure.log"
    echo "$res $nodes 15000000" > "$BANK/r${row}.done"
  else
    echo "$(date -u +%T) r$row 15M NOT_NODE_EXACT: [$f1][$f2][$f3][$f4] -- FINDING (dup-pin conflict candidate)" >> "$BANK/measure.log"
    echo "$f1|$f2|$f3|$f4" > "$BANK/r${row}.gate.NOT_NODE_EXACT"
    exit 1
  fi
  for side in A B; do
    T0=$BANK/r${row}.third.$side.15000000
    if [ -s "$T0" ] && [ "$(cut -d, -f1 "$T0" 2>/dev/null)" = "third" ]; then
      continue
    fi
    ( cd "$WORK" && nice -n 19 node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=15000000 2>/dev/null > "$BANK/r${row}.third.$side.15000000" )
    rc=$?
    T=$BANK/r${row}.third.$side.15000000
    if [ $rc -ne 0 ] || [ ! -s "$T" ]; then
      echo "$(date -u +%T) r$row third.$side HARD_ERROR rc=$rc (empty output is a hard error, not INDET)" >> "$BANK/measure.log"; exit 1
    fi
    tp=$(cut -d, -f1 "$T"); tv=$(cut -d, -f6 "$T")
    if [ "$tp" != "third" ] || { [ "$tv" != "0" ] && [ "$tv" != "1" ] && [ "$tv" != "2" ]; }; then
      echo "$(date -u +%T) r$row third.$side CORRUPT (prefix=$tp field6=$tv) -- hard error" >> "$BANK/measure.log"; exit 1
    fi
  done
  A=$(cut -d, -f1-8,10- "$BANK/r${row}.third.A.15000000")
  B=$(cut -d, -f1-8,10- "$BANK/r${row}.third.B.15000000")
  if [ "$A" = "$B" ]; then
    res=$(cut -d, -f6 "$BANK/r${row}.third.A.15000000"); nodes=$(cut -d, -f7 "$BANK/r${row}.third.A.15000000")
    echo "$(date -u +%T) r$row third pair node-identical cap=15000000 result=$res nodes=$nodes" >> "$BANK/measure.log"
    echo "$res $nodes 15000000 pair-identical" > "$BANK/r${row}.third.done"
  else
    echo "$(date -u +%T) r$row third PAIR_MISMATCH cap=15000000 -- FINDING" >> "$BANK/measure.log"
    exit 1
  fi
}


measure_row 2499 1152922947715858432 128 88
echo "$(date -u +%T) R2499MUT_DONE (1 row)" >> "$BANK/measure.log"
