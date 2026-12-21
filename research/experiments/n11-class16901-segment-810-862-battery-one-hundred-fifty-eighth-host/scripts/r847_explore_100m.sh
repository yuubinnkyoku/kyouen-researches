#!/bin/bash
# Exploratory (NOT part of the pinned 15M/30M battery): r847 gate 4-pass @100M.
# r847 is the only gate-indef row of the 16901 segment (gate+third INDET at 30M
# runlimit). This script runs a separated 4-pass battery at 100M budget,
# writing r847.100000000.pp{1-4}.out; the pinned battery result (gate-indef-30m)
# is unchanged. Resume-safe per pass (replay_done marker).
LANE=/home/user/knowledge/kyouen-research/_n11-153rd-class16901-lane
WORK=/home/user/kwork/n16901
BIN=$WORK/host_bin
LOG=$LANE/output/lane16901.log
echo "$(date -u +%T) EXPLORATORY r847 100M 4-pass start (not part of pinned battery)" >> "$LOG"
for i in 1 2 3 4; do
  [ -s "$LANE/output/r847.100000000.pp${i}.out" ] && grep -aq "# replay_done" "$LANE/output/r847.100000000.pp${i}.out" && continue
  "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$LANE/input/r847.input.csv" --exact-replay-budget=100000000 \
    > "$LANE/output/r847.100000000.pp${i}.out" 2> "$LANE/output/r847.100000000.pp${i}.err"
done
f1=$(grep -a "^replay," "$LANE/output/r847.100000000.pp1.out" | cut -d, -f4-8)
f2=$(grep -a "^replay," "$LANE/output/r847.100000000.pp2.out" | cut -d, -f4-8)
f3=$(grep -a "^replay," "$LANE/output/r847.100000000.pp3.out" | cut -d, -f4-8)
f4=$(grep -a "^replay," "$LANE/output/r847.100000000.pp4.out" | cut -d, -f4-8)
if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
  echo "$(date -u +%T) EXPLORATORY r847 100M 4/4 node-exact [$f1]" >> "$LOG"
else
  echo "$(date -u +%T) EXPLORATORY r847 100M NOT_NODE_EXACT [$f1][$f2][$f3][$f4]" >> "$LOG"
fi
