#!/bin/bash
cd /home/user/work/def3d9
for s in 31 32 33 34; do
  case $s in
    31) P=6842;; 32) P=8349;; 33) P=10143;; 34) P=12310;;
  esac
  i=0
  while [ $i -lt $P ]; do
    node --max-old-space-size=1536 faroos_d8_chunk.js $s $i $((i+1500)) >> /tmp/faroos_d3d8.log 2>/dev/null
    i=$((i+1500))
  done
done
echo "FAROOS_D8_ALL_DONE" >> /tmp/faroos_d3d8.log
