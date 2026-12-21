#!/bin/bash
# battery60m_r6687.sh <deadline-epoch> -- pinned two-impl 60M escalation
# battery for r6687 (class-18683, 180th lane, row 22 of 58; key
# 1152922054363713536:32, legal 103, s5_index 603857) -- the ONLY
# two-impl-open row of LANE18683_DONE (07:02:01Z):
#   gate  30M INDET (r6687.done   "0 30000000 30000000 indef")
#   third 30M INDET (r6687.third.done "0 30000001 30000000 indef")
# Pre-registration (pushed BEFORE launch):
#   research/log/2026-12-12-n11-r6687-twoimpl60m-battery-prereg-0810z.md
# Knowledge-mount claim: _claim-r6687-twoimpl60m-20261212.md
#
# ENGINES. Gate side: the published node-exact JS replica jsreplay.js
# (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
# byte-identical copies at n11-s4bd-fresh-corpus-regen-20261121 and
# n11-sixthcost-k38-l50m-thirdimpl-20261126 scripts/), a replica of the
# STANDALONE EXACT REPLAY path of cpp/solvers/kyouen_dfpn_root.cpp.
# The fleet binary host_bin (sha256 36542394eb3f7ab0...) is NOT available
# in this container (no lane-dir mount; 14.5MB, unpublished by size) --
# DISCLOSED. Behavioral pinning instead, both mandatory (ABORT on
# mismatch): (a) k18 gate 2/2 @15M == the fleet expectation
# "88,0,15000000,2,2794769"; (b) r6687 gate 1 pass @30M reproduces the
# lane-recorded INDET form "103,0,30000000,0,30000000" exactly.
# Third side: pinned third_impl.js, sha256
# 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
# (fleet pin; byte-identical to the r7784 battery kit copy, git blob
# 75fe206adf8fba5a37b4154b43ffaeb7d1bfc385). k18 third prefix check
# "third,k18cal,5,88,88,2,3206199,1825655" mandatory.
#
# BATTERY. gate: 4 fresh-cold passes @60M (node-exact on replay fields
# 4-8, wall_s excluded). third: A/B independent pair @60M (node-identical
# on fields 1-8,10-, wallS excluded). At most 2 concurrent node processes,
# all nice -n 19. Resume-safe (per-pass .out with "# replay_done" skipped;
# per-side third .out with a "third," verdict line skipped; .done markers
# skipped). Reset-safe: outputs on the knowledge mount.
#
# Verdicts are NOT consumed here; the row remains adoption-pending
# scratch; WIN/LOSS adjudication is chain-owner only; the 18683 lane
# markers in the owner container are NOT touched by this battery.
# 11x11 empty board: UNKNOWN.
BAT=/home/user/knowledge/kyouen-research/_n11-r6687-twoimpl60m-battery-20261212
WORK=/home/user/work/r6687-battery
mkdir -p "$WORK"
JRS=$WORK/jsreplay.js
TJS=$WORK/third_impl.js
[ -s "$JRS" ] || { cp "$BAT/scripts/jsreplay.js" "$JRS"; }
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/battery60m_r6687.log
CAP=60000000
ROW=6687
LO=1152922054363713536; HI=32; LEGAL=103

echo "$(date -u +%F' '%T) BATTERY60M_R6687_START pid=$$ deadline=$DL jsreplay=$(sha256sum "$JRS" | cut -c1-16) third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

# ---- step 0: k18 calibration (gate 2 passes + third 1 pass) ----
if [ ! -s "$BAT/output/k18cal.gate.ok" ]; then
  for i in 1 2; do
    { [ -s "$BAT/output/k18cal.pp$i.out" ] && grep -aq "# replay_done" "$BAT/output/k18cal.pp$i.out"; } || \
    ( cd "$WORK" && nice -n 19 node "$JRS" --exact-replay="$BAT/input/k18.input.csv" --exact-replay-budget=15000000 \
        > "$BAT/output/k18cal.pp$i.out" 2> "$BAT/output/k18cal.pp$i.err" )
  done
  c1=$(grep -a "^replay," "$BAT/output/k18cal.pp1.out" | cut -d, -f4-8)
  c2=$(grep -a "^replay," "$BAT/output/k18cal.pp2.out" | cut -d, -f4-8)
  if [ ! -s "$BAT/output/k18cal.third.txt" ]; then
    ( cd "$WORK" && nice -n 19 node "$TJS" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=15000000 \
        > "$BAT/output/k18cal.third.txt" 2> "$BAT/output/k18cal.third.err" )
  fi
  t1=$(cat "$BAT/output/k18cal.third.txt")
  texp="third,k18cal,5,88,88,2,3206199,1825665"
  if [ "$c1" = "88,0,15000000,2,2794769" ] && [ "$c1" = "$c2" ] && [ "${t1:0:38}" = "$texp" ]; then
    echo "$(date -u +%T) k18cal OK gate[$c1] third-pair-prefix-ok" >> "$LOG"; echo ok > "$BAT/output/k18cal.gate.ok"
  else
    echo "$(date -u +%T) k18cal MISMATCH [$c1][$c2][$t1] -- ABORT" >> "$LOG"; exit 1
  fi
fi

# ---- step 1: r6687 gate 30M replica-vs-fleet reproduction (mandatory) ----
if [ ! -s "$BAT/output/r${ROW}.30m-repro.ok" ]; then
  { [ -s "$BAT/output/r${ROW}.30000000.repro.out" ] && grep -aq "# replay_done" "$BAT/output/r${ROW}.30000000.repro.out"; } || \
  ( cd "$WORK" && nice -n 19 node "$JRS" --exact-replay="$BAT/input/r${ROW}.input.csv" --exact-replay-budget=30000000 \
      > "$BAT/output/r${ROW}.30000000.repro.out" 2> "$BAT/output/r${ROW}.30000000.repro.err" )
  r1=$(grep -a "^replay," "$BAT/output/r${ROW}.30000000.repro.out" | cut -d, -f4-8)
  if [ "$r1" = "103,0,30000000,0,30000000" ]; then
    echo "$(date -u +%T) r$ROW 30M repro OK [$r1] (lane-recorded INDET form reproduced)" >> "$LOG"
    echo "$r1" > "$BAT/output/r${ROW}.30m-repro.ok"
  else
    echo "$(date -u +%T) r$ROW 30M repro MISMATCH [$r1] -- ABORT" >> "$LOG"; exit 1
  fi
fi
if [ "$(date +%s)" -ge "$DL" ]; then echo "$(date -u +%T) DEADLINE_STOP after 30m-repro" >> "$LOG"; exit 0; fi

# ---- step 2: gate battery 4 fresh-cold passes @60M ----
if [ ! -s "$BAT/output/r${ROW}.60m.done" ]; then
  echo "$(date -u +%T) START r$ROW gate 60M (key=$LO:$HI legal=$LEGAL)" >> "$LOG"
  for i in 1 2 3 4; do
    { [ -s "$BAT/output/r${ROW}.60000000.pp${i}.out" ] && grep -aq "# replay_done" "$BAT/output/r${ROW}.60000000.pp${i}.out"; } || \
    ( cd "$WORK" && nice -n 19 node "$JRS" --exact-replay="$BAT/input/r${ROW}.input.csv" --exact-replay-budget=$CAP \
        > "$BAT/output/r${ROW}.60000000.pp${i}.out" 2> "$BAT/output/r${ROW}.60000000.pp${i}.err" )
    if [ "$(date +%s)" -ge "$DL" ]; then echo "$(date -u +%T) DEADLINE_STOP after pp$i" >> "$LOG"; exit 0; fi
  done
  ok=1
  f1=$(grep -a "^replay," "$BAT/output/r${ROW}.60000000.pp1.out" | cut -d, -f4-8)
  for i in 2 3 4; do
    fx=$(grep -a "^replay," "$BAT/output/r${ROW}.60000000.pp${i}.out" | cut -d, -f4-8)
    [ "$fx" = "$f1" ] || ok=0
  done
  if [ "$ok" = "1" ]; then
    echo "$(date -u +%T) r$ROW gate 60M 4/4 node-exact [$f1]" >> "$LOG"
    echo "$f1" > "$BAT/output/r${ROW}.60m.done"
  else
    echo "$(date -u +%T) r$ROW gate 60M NODE_MISMATCH -- ABORT" >> "$LOG"; exit 1
  fi
fi

# ---- step 3: third-impl A/B pair @60M ----
if [ ! -s "$BAT/output/r${ROW}.third.done" ]; then
  echo "$(date -u +%T) START r$ROW third pair 60M" >> "$LOG"
  for s in A B; do
    { [ -s "$BAT/output/r${ROW}.third.${s}.${CAP}" ] && grep -aq "^third," "$BAT/output/r${ROW}.third.${s}.${CAP}"; } || \
    ( cd "$WORK" && nice -n 19 node "$TJS" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=r6687x60m --cap=$CAP \
        > "$BAT/output/r${ROW}.third.${s}.${CAP}" 2> "$BAT/output/r${ROW}.third.${s}.${CAP}.err" )
    if [ "$(date +%s)" -ge "$DL" ]; then echo "$(date -u +%T) DEADLINE_STOP after third $s" >> "$LOG"; exit 0; fi
  done
  A=$(cut -d, -f1-8,10- "$BAT/output/r${ROW}.third.A.${CAP}")
  B=$(cut -d, -f1-8,10- "$BAT/output/r${ROW}.third.B.${CAP}")
  if [ "$A" = "$B" ]; then
    res=$(cut -d, -f6 "$BAT/output/r${ROW}.third.A.${CAP}")
    nodes=$(cut -d, -f7 "$BAT/output/r${ROW}.third.A.${CAP}")
    echo "$(date -u +%T) r$ROW third pair node-identical cap=$CAP result=$res nodes=$nodes" >> "$LOG"
    echo "$res $nodes $CAP pair-identical" > "$BAT/output/r${ROW}.third.done"
  else
    echo "$(date -u +%T) r$ROW third PAIR_MISMATCH cap=$CAP -- ABORT" >> "$LOG"; exit 1
  fi
fi
echo "$(date -u +%F' '%T) BATTERY60M_R6687_ALL_COMPLETE" >> "$LOG"
