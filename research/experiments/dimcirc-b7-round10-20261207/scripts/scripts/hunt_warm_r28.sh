#!/bin/sh
# hunt_warm_r28.sh — SA hunt with optional warm start (round28).
# Usage: sh hunt_warm_r28.sh <catfile> <T> <tag> <iters> <warmfile|-> <seed1> [<seed2> ...]
# If <warmfile> is "-", runs cold. Stops after the first seed that finds a witness.
cd /home/user/knowledge/kyouen-research/_dimcirc-worklist-lane
CAT="$1"; T="$2"; TAG="$3"; ITERS="$4"; WARM="$5"; shift 5
FLUSH="witness_${TAG}.json"
LOG="sa_${TAG}_r28.log"
for seed in "$@"; do
  if [ -s "$FLUSH" ]; then break; fi
  if [ "$WARM" = "-" ]; then
    echo "[$(date -u +%H:%M:%SZ)] START T=$T cold seed=$seed iters=$ITERS" >> "$LOG"
    FLUSH_FILE="$FLUSH" node scripts/anneal_2bm_any2.js "$CAT" "$T" "$ITERS" "$seed" >> "$LOG" 2>&1
  else
    echo "[$(date -u +%H:%M:%SZ)] START T=$T warm=$WARM seed=$seed iters=$ITERS" >> "$LOG"
    WARM_FILE="$WARM" FLUSH_FILE="$FLUSH" node scripts/anneal_2bm_any2.js "$CAT" "$T" "$ITERS" "$seed" >> "$LOG" 2>&1
  fi
  echo "[$(date -u +%H:%M:%SZ)] END seed=$seed warm=$WARM rc=$? flush=$( [ -s "$FLUSH" ] && echo YES || echo no)" >> "$LOG"
  if [ -s "$FLUSH" ]; then break; fi
done
