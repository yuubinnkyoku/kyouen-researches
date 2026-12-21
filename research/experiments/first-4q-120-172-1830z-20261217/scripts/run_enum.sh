#!/bin/sh
# run_enum.sh Q S OUTBASE — full-sector chunked enumeration at span S for target Q.
# Splits [1..S] into chunks of width 12 (published convention), then merges.
# Usage: sh run_enum.sh 120 127 main
set -e
Q="$1"; S="$2"; TAG="$3"
DIR="chunks/q${Q}-${TAG}"
mkdir -p "$DIR"
i=1
lo=1
while [ "$lo" -le "$S" ]; do
  hi=$((lo + 11))
  if [ "$hi" -gt "$S" ]; then hi="$S"; fi
  node scripts/config_enum_chunk.js --q0 "$Q" --s "$S" --uxlo "$lo" --uxhi "$hi" --blocks 4 --json "$DIR/c_${i}.json" > "$DIR/c_${i}.summary" 2>&1
  lo=$((hi + 1))
  i=$((i + 1))
done
node scripts/merge_chunks.js --q0 "$Q" --s "$S" --json "outputs/${TAG}-q${Q}-s${S}.json" "$DIR"/c_*.json
