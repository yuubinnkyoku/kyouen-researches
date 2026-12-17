#!/bin/bash
Q=$1; S=$2; DIR=$3
cd /home/user/work/first-even
rm -f chunks/q${Q}_*.json
NB=$(( (S + 11) / 12 ))
for i in $(seq 0 $((NB-1))); do
  lo=$((i*12+1)); hi=$(((i+1)*12))
  if [ $i -eq $((NB-1)) ]; then hi=$S; fi
  node config_enum_chunk.js --q0 $Q --s $S --uxlo $lo --uxhi $hi --json chunks/q${Q}_$i.json 2>/dev/null
done
node merge_chunks.js --q0 $Q --s $S --json ${DIR}/Q${Q}.json chunks/q${Q}_*.json 2>/dev/null
