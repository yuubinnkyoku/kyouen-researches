#!/bin/sh
# driver.sh — full-type extension: hunt + witness_window over (2e6, 4e7] in 10 chunks.
cd "$(dirname "$0")"
for PAIR in "2000000 6000000" "6000000 10000000" "10000000 14000000" "14000000 18000000" \
            "18000000 22000000" "22000000 26000000" "26000000 30000000" "30000000 34000000" \
            "34000000 38000000" "38000000 40000000"; do
  set -- $PAIR
  echo "=== chunk $1 $2 hunt start $(date -u +%H%M%S)Z ==="
  MMIN=$1 MMAX=$2 node strict_two_hunt.js || echo "HUNT FAIL $1 $2"
  echo "=== chunk $1 $2 witness start $(date -u +%H%M%S)Z ==="
  MODE=full MMIN=$1 MMAX=$2 node witness_window.js || echo "WIT FAIL $1 $2"
done
echo "=== ALL DONE $(date -u +%H%M%S)Z ==="
