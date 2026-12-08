#!/bin/bash
# third60m_r1399.sh <deadline-epoch> -- third-60M escalation battery for r1399
# (class-5160 lane, this session's): gate resolved result=2 @25,884,778 nodes
# (30M cap, 4/4 node-exact, lane log 2026-12-07 22:14:30Z) but the pinned
# third_impl.js exhausted its 30M cap (runlimit:cap, 30,000,001 nodes, A-side;
# B skipped per lane protocol on deterministic runlimit; r1399.third.done
# records "0 30000001 30000000 indef"). This battery re-runs the pinned
# third_impl.js pair (A/B independent runs) at the 60M cap, following the
# 180th-host r724/r730 and 221st-host r989/r1814/r2026 precedents.
# Resume-safe (per-side .out skipped if it already has a verdict line);
# reset-safe (outputs on the knowledge mount; engine restored from battery
# third/). Verdicts NOT consumed; the row remains adoption-pending scratch.
BAT=/home/user/knowledge/kyouen-research/_n11-r1399-third60m-battery
WORK=/home/user/kwork/n1399t60m
mkdir -p "$WORK"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp "$BAT/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$BAT/output/third60m.log
CAP=60000000

echo "$(date -u +%F' '%T) THIRD60M_R1399_START pid=$$ deadline=$DL third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

for side in A B; do
  out="$BAT/output/r1399.third.${side}.${CAP}"
  if [ -s "$out" ] && grep -aq "^third," "$out"; then
    echo "$(date -u +%T) r1399 $side SKIP (done)" >> "$LOG"
    continue
  fi
  if [ "$(date +%s)" -ge "$DL" ]; then
    echo "$(date -u +%T) r1399 $side DEADLINE-STOP" >> "$LOG"
    exit 0
  fi
  ( cd "$WORK" && node "$TJS" --lo=1153485622791372804 --hi=0 --stones=5 --legal=94 --row=1399 --cap=$CAP \
      > "$out" 2> "$out.err" )
  echo "$(date -u +%T) r1399 $side done: $(head -c 120 "$out")" >> "$LOG"
done
{
  echo "third-60m summary (r1399)"
  for side in A B; do
    f="$BAT/output/r1399.third.${side}.${CAP}"
    if [ -s "$f" ]; then head -1 "$f"; else echo "r1399 $side MISSING"; fi
  done
} > "$BAT/output/third-60m-summary.txt"
echo "$(date -u +%F' '%T) THIRD60M_R1399_DONE" >> "$LOG"
