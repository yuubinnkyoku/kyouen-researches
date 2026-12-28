#!/bin/sh
# Three-way equivalence far range s=31..34 in 1500-family chunks, fresh node per chunk.
for s in 31 32 33 34; do
  k=0
  while :; do
    out=$(node --max-old-space-size=1536 equiv_def3d7_threeway_chunk.js $s $k)
    echo "$out"
    case "$out" in
      *" END") break;;
    esac
    case "$out" in
      *"disagree=0 badMine=0 badCanon=0") :;;
      *) echo "BAD DETECTED"; exit 1;;
    esac
    k=$((k+1))
  done
done
echo TW_FAROOS_ALL_DONE
