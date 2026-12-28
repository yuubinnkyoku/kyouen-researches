#!/bin/sh
# Far-OOS s=31..34 in 1500-family chunks, fresh node per chunk.
for s in 31 32 33 34; do
  k=0
  while :; do
    out=$(node --max-old-space-size=1536 faroos_def5d8_chunk.js $s $k)
    echo "$out"
    case "$out" in
      *" END") break;;
    esac
    case "$out" in
      *"bad=0") :;;
      *) echo "BAD DETECTED"; exit 1;;
    esac
    k=$((k+1))
  done
done
echo FAROOS_ALL_DONE
