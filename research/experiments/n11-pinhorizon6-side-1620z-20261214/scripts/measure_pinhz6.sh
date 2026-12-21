#!/bin/bash
# pin-horizon forward side batch 6 (1620z session, 2026-12-14).
# Early discharge of 6 cheap future pin obligations (claim 93d9fe5f,
# research/log/2026-12-14-n11-pinhorizon6-side-claim-1620z.md).
# Protocol identical to the 1530z series (kit 2aa7bc5a): gate 4
# independent fresh-cold passes @15M node-exact on replay fields 4-8;
# third pinned third_impl.js A/B pair @15M node-identical on fields
# 1-8,10- (wallS excluded). Caps match the partners' caps (15M/15M).
# Expected ledgers pinned verbatim from the claim (partners re-read
# from the lane outputs on the knowledge mount this session).
# NOTE: all six groups are exactly-2-member (no 3-member group).
# HARDENED (1215z lesson): empty/short/corrupt output is a HARD ERROR
# (exit 1), never an INDET or escalation trigger.
# RESUME-SAFE: fully-done rows skipped; completed gate passes and
# completed third sides skipped (environment mortality lesson).
# Verdicts are NOT consumed here; all rows remain adoption-pending
# scratch. Standard 11x11 empty board remains UNKNOWN.
set -u
SRC=/home/user/knowledge/kyouen-research/_n11-172nd-class1016-lane
BANK=/home/user/knowledge/kyouen-research/_n11-pinhorizon6-side-1620z-20261214-bank
WORK=/home/user/kwork/npinhz6
DEADLINE=${1:-0}
mkdir -p "$BANK" "$WORK"
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
[ -x "$BIN" ] || { cp "$SRC/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || cp "$SRC/third/third_impl.js" "$TJS"
BINS=$(sha256sum "$BIN" | cut -d' ' -f1)
TJSS=$(sha256sum "$TJS" | cut -d' ' -f1)
[ "$BINS" = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" ] || { echo "BIN_PIN_FAIL $BINS" >> "$BANK/measure.log"; exit 1; }
[ "$TJSS" = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" ] || { echo "TJS_PIN_FAIL $TJSS" >> "$BANK/measure.log"; exit 1; }

if ! grep -q "PINHZ6_START" "$BANK/measure.log" 2>/dev/null; then
  echo "$(date -u +%F' '%T) PINHZ6_START pid=$$ bin=${BINS:0:16} third=${TJSS:0:16} deadline=$DEADLINE" >> "$BANK/measure.log"
fi

measure_row() {
  row=$1; lo=$2; hi=$3; legal=$4; egate=$5; ethird=$6
  if [ -s "$BANK/r${row}.done" ] && [ -s "$BANK/r${row}.third.done" ]; then
    echo "$(date -u +%T) r$row SKIP (done)" >> "$BANK/measure.log"; return 0
  fi
  if [ "$DEADLINE" -gt 0 ] && [ "$(date +%s)" -gt "$DEADLINE" ]; then
    echo "$(date -u +%T) r$row DEADLINE_STOP" >> "$BANK/measure.log"; exit 0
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
    if [ "$f1" = "$egate" ]; then
      echo "$(date -u +%T) r$row GATE_PARTNER_MATCH [$f1]" >> "$BANK/measure.log"
    else
      echo "$(date -u +%T) r$row PINHZ_CONFLICT gate: got [$f1] expected partner [$egate] -- FINDING (dup-pin conflict candidate)" >> "$BANK/measure.log"
      echo "$f1|$egate" > "$BANK/r${row}.gate.PARTNER_CONFLICT"
    fi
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
    PA=$(cut -d, -f3-8,10- "$BANK/r${row}.third.A.15000000")
    if [ "$PA" = "$ethird" ]; then
      echo "$(date -u +%T) r$row THIRD_PARTNER_MATCH (fields3-8,10- node-exact vs partner)" >> "$BANK/measure.log"
    else
      echo "$(date -u +%T) r$row PINHZ_CONFLICT third: got [$PA] expected partner [$ethird] -- FINDING (dup-pin conflict candidate)" >> "$BANK/measure.log"
      echo "$PA|$ethird" > "$BANK/r${row}.third.PARTNER_CONFLICT"
    fi
  else
    echo "$(date -u +%T) r$row third PAIR_MISMATCH cap=15000000 -- FINDING" >> "$BANK/measure.log"
    exit 1
  fi
}

measure_row 15133 1152921505160495104 33024 78 \
  "78,0,15000000,1,2362436" \
  "5,78,78,1,2717466,1489580,1152921505160495104,33024,clean,quads=95670,ttOverwrites=15260,memoPower=22"
measure_row 54009 1161928772849500160 16 101 \
  "101,0,15000000,2,2372640" \
  "5,101,101,2,2713559,1538916,1161928772849500160,16,clean,quads=95670,ttOverwrites=18681,memoPower=22"
measure_row 17691 1152923737989906432 128 90 \
  "90,0,15000000,2,2455385" \
  "5,90,90,2,2780365,1644245,1152923737989906432,128,clean,quads=95670,ttOverwrites=19598,memoPower=22"
measure_row 40571 1152922604185583616 33555456 97 \
  "97,0,15000000,2,2515599" \
  "5,97,97,2,2868450,1646082,1152922604185583616,33555456,clean,quads=95670,ttOverwrites=28075,memoPower=22"
measure_row 15111 1152921505143717888 1081600 82 \
  "82,0,15000000,1,2550656" \
  "5,82,82,1,2957622,1556350,1152921505143717888,1081600,clean,quads=95670,ttOverwrites=31574,memoPower=22"
measure_row 40913 1152921504749617152 0 95 \
  "95,0,15000000,2,2578893" \
  "5,95,95,2,2936119,1710590,1152921504749617152,0,clean,quads=95670,ttOverwrites=36383,memoPower=22"
echo "$(date -u +%T) PINHZ6_DONE (6 rows)" >> "$BANK/measure.log"
