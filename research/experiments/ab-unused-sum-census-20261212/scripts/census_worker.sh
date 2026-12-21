#!/bin/sh
# census_worker.sh — sequential FORCE-U census over a worklist.
# usage: census_worker.sh <worklist> <tag>
WL=$1; TAG=$2
cd /home/user/kyouen_fastlane/engine
OUT=/home/user/kyouen_fastlane/census
LOG=$OUT/census_${TAG}.log
while read -r a b m u; do
  [ -z "$a" ] && continue
  f=$OUT/w_${a}_${b}_${m}_u${u}.json
  if [ -f "$f" ] && jq -e '.found == true' "$f" >/dev/null 2>&1; then
    echo "skip $a $b $m u=$u (already found)" >> "$LOG"; continue
  fi
  ABSEARCH_FORCE_U=$u node absearch_u.js "$a" "$b" "$m" 40 "$f" 2>>"$LOG"
  if jq -e '.found == true' "$f" >/dev/null 2>&1; then
    echo "FOUND $a $b $m u=$u natural $(jq -c '{nodes,ms}' "$f")" >> "$LOG"; continue
  fi
  for seed in 1 2 3 4 5; do
    ABSEARCH_FORCE_U=$u ABSEARCH_SEED=$seed node absearch_u.js "$a" "$b" "$m" 40 "$f" 2>>"$LOG"
    if jq -e '.found == true' "$f" >/dev/null 2>&1; then
      echo "FOUND $a $b $m u=$u seed=$seed $(jq -c '{nodes,ms}' "$f")" >> "$LOG"; break
    fi
  done
  jq -e '.found == true' "$f" >/dev/null 2>&1 || echo "MISS  $a $b $m u=$u (budget exhausted: natural+5x40s seeds)" >> "$LOG"
done < "$WL"
echo "CENSUS-${TAG}-DONE" >> "$LOG"
