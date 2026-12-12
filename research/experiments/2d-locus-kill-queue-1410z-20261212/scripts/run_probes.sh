#!/bin/bash
# Probe the b=10 column faces (tight S=17) with 1200s budgets, then (9,12) restart.
# Faces: a b T budget  (budget 0 = use time until 17:45Z cap, minus 60s slack)
cd /home/user/kyouen_fastlane/work
FACES="15 10 31 1200|13 10 28 1200|11 10 25 1200|9 12 24 0"
IFS='|' read -ra ARR <<< "$FACES"
for f in "${ARR[@]}"; do
  set -- $f
  tag="${1}x${2}_${3}"
  if [ "$4" = "0" ]; then
    NOW=$(date +%s)
    if date -u -d "2026-12-12T17:45:00Z" +%s >/dev/null 2>&1; then
      CAP=$(date -u -d "2026-12-12T17:45:00Z" +%s)
    else
      CAP=$((NOW + 10000))
    fi
    BUD=$(( CAP - NOW - 60 ))
    [ "$BUD" -lt 600 ] && BUD=600
  else
    BUD=$4
  fi
  if [ -f "output/kq_${tag}.json" ]; then echo "SKIP $tag (exists)"; continue; fi
  echo "=== START $tag budget=${BUD}s $(date -u +%H:%M:%SZ) ==="
  node scripts/kill_forced.js "$1" "$2" "$BUD" "output/kq_${tag}.json" sym "$3" > "output/kq_${tag}.log" 2>&1
  echo "=== DONE $tag $(date -u +%H:%M:%SZ) ==="
done
echo "PROBES_FINISHED $(date -u +%H:%M:%SZ)"
