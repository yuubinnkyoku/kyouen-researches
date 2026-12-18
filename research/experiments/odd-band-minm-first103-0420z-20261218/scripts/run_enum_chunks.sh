#!/bin/bash
# run_enum_chunks.sh — run config_enum_chunk.js over [1..s] in N ux-chunks,
# then merge. Usage: run_enum_chunks.sh Q0 S N TAG
# Writes raw/chunks/TAG-r{i}.json (+ .log) and outputs/merged-TAG.json
set -e
Q0=$1; S=$2; N=$3; TAG=$4
DIR=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$DIR/raw/chunks" "$DIR/outputs"
STEP=$(( (S + N - 1) / N ))
FILES=""
for ((i=0; i<N; i++)); do
  LO=$(( i * STEP + 1 ))
  HI=$(( (i+1) * STEP ))
  if (( HI > S )); then HI=$S; fi
  if (( LO > S )); then break; fi
  node "$DIR/scripts/config_enum_chunk.js" --q0 "$Q0" --s "$S" --uxlo "$LO" --uxhi "$HI" \
    --json "$DIR/raw/chunks/$TAG-r$i.json" > "$DIR/raw/chunks/$TAG-r$i.log" 2>&1
  FILES="$FILES $DIR/raw/chunks/$TAG-r$i.json"
  echo "chunk $i done: $(tail -c 300 "$DIR/raw/chunks/$TAG-r$i.log" | head -1)"
done
node "$DIR/scripts/merge_chunks.js" --q0 "$Q0" --s "$S" --json "$DIR/outputs/merged-$TAG.json" $FILES
