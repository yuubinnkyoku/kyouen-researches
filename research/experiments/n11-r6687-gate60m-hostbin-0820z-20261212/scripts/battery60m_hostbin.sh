#!/bin/bash
# battery60m_hostbin.sh -- r6687 gate-side 60M fleet-binary (host_bin) battery.
# Claim: _claim-r6687-gate60m-hostbin-20261212.md (0820z session).
# 4 fresh-cold passes @60M, node-exact on replay fields 4-8 (wall_s excluded).
# Resume-safe per pass; outputs on the knowledge mount (reset-safe).
# Verdicts NOT consumed; lane markers untouched; 11x11 UNKNOWN.
LANE=/home/user/knowledge/kyouen-research/_n11-180th-class18683-lane
OUT=/home/user/knowledge/kyouen-research/_n11-r6687-gate60m-hostbin-20261212/output
WORK=/home/user/kwork/r6687host
LOG=$OUT/battery60m_hostbin.log
BUDGET=60000000
echo "$(date -u +%F' '%T) HOSTBIN60M_START pid=$$ bin=$(sha256sum $WORK/host_bin | cut -c1-16) budget=$BUDGET" >> "$LOG"
for i in 1 2 3 4; do
  if [ -s "$OUT/r6687.60000000.pp${i}.out" ] && grep -aq "# replay_done" "$OUT/r6687.60000000.pp${i}.out"; then
    echo "$(date -u +%T) pp$i SKIP (done)" >> "$LOG"; continue
  fi
  nice -n 19 "$WORK/host_bin" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$LANE/input/r6687.input.csv" --exact-replay-budget=$BUDGET \
    > "$OUT/r6687.60000000.pp${i}.out" 2> "$OUT/r6687.60000000.pp${i}.err"
  f=$(grep -a "^replay," "$OUT/r6687.60000000.pp${i}.out" | cut -d, -f4-8)
  echo "$(date -u +%T) pp$i fields4-8 [$f]" >> "$LOG"
done
f1=$(grep -a "^replay," "$OUT/r6687.60000000.pp1.out" | cut -d, -f4-8)
f2=$(grep -a "^replay," "$OUT/r6687.60000000.pp2.out" | cut -d, -f4-8)
f3=$(grep -a "^replay," "$OUT/r6687.60000000.pp3.out" | cut -d, -f4-8)
f4=$(grep -a "^replay," "$OUT/r6687.60000000.pp4.out" | cut -d, -f4-8)
if [ -n "$f1" ] && [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
  res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
  if [ "$res" = "0" ]; then
    echo "0 $nodes $BUDGET indef" > "$OUT/r6687.hostbin60m.done"
    echo "$(date -u +%T) 60M 4/4 node-exact INDET (gate-indef-60m host_bin)" >> "$LOG"
  else
    echo "$res $nodes $BUDGET" > "$OUT/r6687.hostbin60m.done"
    echo "$(date -u +%T) 60M 4/4 node-exact result=$res nodes=$nodes" >> "$LOG"
  fi
else
  echo "$(date -u +%T) 60M NOT_NODE_EXACT: [$f1][$f2][$f3][$f4]" >> "$LOG"
fi
echo "$(date -u +%T) HOSTBIN60M_DONE" >> "$LOG"
