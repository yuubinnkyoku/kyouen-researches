#!/bin/bash
# usage: run_q.sh Q0 S
Q=$1; S=$2
mkdir -p chunks/q${Q}
NB=$(( (S + 11) / 12 ))
for i in $(seq 0 $((NB-1))); do
  lo=$((i*12+1)); hi=$(((i+1)*12))
  if [ $i -eq $((NB-1)) ]; then hi=$S; fi
  node scripts/config_enum_chunk.js --q0 $Q --s $S --uxlo $lo --uxhi $hi --json chunks/q${Q}/c_$i.json 2>/dev/null
done
