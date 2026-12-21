#!/bin/bash
# third60m_r3006.sh <deadline-epoch> -- third-60M escalation battery for r3006
# (class-34197 lane, this session's): gate resolved result=1 @25,812,344 nodes
# (30M cap, 4/4 node-exact, 34197 lane log 2026-12-08; 15M 4/4 INDET -> 30M
# escalation) but the pinned third_impl.js exhausted its 30M cap
# (runlimit:cap, 30,000,001 nodes, A-side; B skipped per lane protocol on
# deterministic runlimit; r3006.third.done records "0 30000001 30000000 indef").
# This battery re-runs the pinned third_impl.js pair (A/B independent runs)
# at the 60M cap, following the 180th-host r724/r730, 221st-host
# r989/r1814/r2026 and 224th-host r1399 precedents.
# Resume-safe (per-side .out skipped if it already has a verdict line);
# reset-safe (outputs on the knowledge mount; engine restored from battery
# third/). Verdicts NOT consumed; the row remains adoption-pending scratch.
BAT=/home/user/knowledge/kyouen-research/_n11-r3006-third60m-battery-20261208
WORK=/home/user/kwork/n3006t60m
mkdir -p "$WORK"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/third60m.log
CAP=60000000

echo "$(date -u +%F' '%T) THIRD60M_R3006_START pid=$$ deadline=$DL third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

for side in A B; do
  out="$BAT/output/r3006.third.${side}.${CAP}"
  if [ -s "$out" ] && grep -aq "^third," "$out"; then
    echo "$(date -u +%T) r3006 $side SKIP (done)" >> "$LOG"
    continue
  fi
  if [ "$(date +%s)" -ge "$DL" ]; then
    echo "$(date -u +%T) r3006 $side DEADLINE-STOP" >> "$LOG"
    exit 0
  fi
  ( cd "$WORK" && node "$TJS" --lo=1153484455634010113 --hi=67108864 --stones=5 --legal=89 --row=3006 --cap=$CAP \
      > "$out" 2> "$out.err" )
  echo "$(date -u +%T) r3006 $side done: $(head -c 120 "$out")" >> "$LOG"
done
{
  echo "third-60m summary (r3006)"
  for side in A B; do
    f="$BAT/output/r3006.third.${side}.${CAP}"
    if [ -s "$f" ]; then head -1 "$f"; else echo "r3006 $side MISSING"; fi
  done
} > "$BAT/output/third-60m-summary.txt"
echo "$(date -u +%F' '%T) THIRD60M_R3006_DONE" >> "$LOG"
