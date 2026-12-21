#!/bin/bash
# Optimized sym queue: unique (non-dominated) faces first.
# T = (3a+2b-3)/2 is strictly smaller in the a<b orientation (3a+2b < 3b+2a
# iff a < b), so (11,9)@24 and (13,9)@27 are the same boards as (9,11)@23 and
# (9,13)@25 rotated, with strictly weaker kill levels - dominated. Run last
# as cross-orientation controls only.
# Wait until no kill_forced.js node process is running.
while true; do
  busy=0
  for p in /proc/[0-9]*/cmdline; do
    if tr '\0' ' ' < "$p" 2>/dev/null | grep -q "kill_forced.js"; then busy=1; break; fi
  done
  [ "$busy" = "0" ] && break
  sleep 20
done
FACES="9 12 24|9 13 25|11 10 25|9 14 26|9 15 27|13 10 28|15 10 31|11 9 24|13 9 27"
IFS='|' read -ra ARR <<< "$FACES"
for f in "${ARR[@]}"; do
  set -- $f
  tag="${1}x${2}_${3}"
  if [ -f "output/kq_${tag}.json" ]; then echo "SKIP $tag (exists)"; continue; fi
  echo "=== START $tag budget=${BUDGET:-3000} $(date -u +%H:%M:%SZ) ==="
  node scripts/kill_forced.js $1 $2 ${BUDGET:-3000} output/kq_${tag}.json sym $3 > output/kq_${tag}.log 2>&1
  echo "=== DONE $tag $(date -u +%H:%M:%SZ) ==="
done
echo "QUEUE2_FINISHED $(date -u +%H:%M:%SZ)"
