#!/bin/bash
# pin-horizon forward side measurement (1530z session, 2026-12-14).
# Purpose: early discharge of 3 cheap future pin obligations selected from the
# 1515z dup-audit pin-horizon (output/pin-horizon.json of kit 454bcc55/49d56e5a).
# Each target row is the UNMEASURED member of an exactly-2-member dup group
# (python csv string comparison against the pinned probe-worklist.csv
# 202992f5..., re-verified this session) whose partner is already measured:
#   r52025 == r1065  (key 1152921505143718016:1081344, legal 81, s5_index 903040;
#                      classes 30563/30565; partner measured by 160th-class30565 lane)
#   r19133 == r1029  (key 1153202980120428544:1081344, legal 82, s5_index 552626;
#                      classes 16457/30565; partner measured by 160th-class30565 lane)
#   r3625  == r1416  (key 6341068344057135104:65536, legal 84, s5_index 193734;
#                      classes 9211/5160; partner measured by 167th-class5160 lane;
#                      third backward pin of class 9211 per the 1515z audit DOC-NOTE)
# Per row: gate 4 independent fresh-cold passes @15M node-exact on replay fields
# 4-8; third pinned third_impl.js A/B pair @15M node-identical on fields 1-8,10-
# (wallS excluded). Caps match the partners' caps (15M/15M).
# Expected ledgers (partners, re-read this session from the lane outputs on the
# knowledge mount; pinned verbatim below):
#   r52025: gate fields4-8 = "81,0,15000000,2,791879"; third fields3-8,10- =
#           "5,81,81,2,915860,486031,1152921505143718016,1081344,clean,quads=95670,ttOverwrites=0,memoPower=22"
#   r19133: gate fields4-8 = "82,0,15000000,2,546705"; third fields3-8,10- =
#           "5,82,82,2,630003,342125,1153202980120428544,1081344,clean,quads=95670,ttOverwrites=0,memoPower=22"
#   r3625:  gate fields4-8 = "84,0,15000000,1,4005442"; third fields3-8,10- =
#           "5,84,84,1,4619627,2659785,6341068344057135104,65536,clean,quads=95670,ttOverwrites=647428,memoPower=22"
# Partner comparison is IN-DRIVER (claim pre-registered the expected values;
# measurement is claim-before-measure). A disagreement is logged as
# PINHZ_CONFLICT (dup-pin conflict candidate, WIN/LOSS conflict must be flagged
# at assembly) but does NOT abort the remaining rows.
# HARDENED (1215z lesson): empty/short/corrupt output is a HARD ERROR (exit 1),
# never an INDET or escalation trigger.
# RESUME-SAFE: fully-done rows are skipped; completed gate passes and completed
# third sides are skipped (environment mortality lesson).
# Verdicts are NOT consumed here; all rows remain adoption-pending scratch.
set -u
SRC=/home/user/knowledge/kyouen-research/_n11-160th-class30565-lane
BANK=/home/user/knowledge/kyouen-research/_n11-pinhorizon-side-1530z-20261214-bank
WORK=/home/user/kwork/npinhz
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

echo "$(date -u +%F' '%T) PINHZ_START pid=$$ bin=${BINS:0:16} third=${TJSS:0:16} deadline=$DEADLINE" >> "$BANK/measure.log"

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

measure_row 52025 1152921505143718016 1081344 81 \
  "81,0,15000000,2,791879" \
  "5,81,81,2,915860,486031,1152921505143718016,1081344,clean,quads=95670,ttOverwrites=0,memoPower=22"
measure_row 19133 1153202980120428544 1081344 82 \
  "82,0,15000000,2,546705" \
  "5,82,82,2,630003,342125,1153202980120428544,1081344,clean,quads=95670,ttOverwrites=0,memoPower=22"
measure_row 3625 6341068344057135104 65536 84 \
  "84,0,15000000,1,4005442" \
  "5,84,84,1,4619627,2659785,6341068344057135104,65536,clean,quads=95670,ttOverwrites=647428,memoPower=22"
echo "$(date -u +%T) PINHZ_DONE (3 rows)" >> "$BANK/measure.log"
