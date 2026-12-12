#!/bin/sh
# usage: ./sweep_worker.sh <workerTag> <firstSeed> <count> <secPerSeed>
TAG=$1; S=$2; CNT=$3; SEC=$4
cd /home/user/kyouen_27sat/scripts
i=0
while [ $i -lt $CNT ]; do
  seed=$((S + i))
  ABSEARCH_SEED=$seed node absearch3.js 2 7 23 $SEC /home/user/kyouen_27sat/output/sweep_${TAG}_${seed}.json 2>>/home/user/kyouen_27sat/output/sweep_${TAG}.log
  r=$(cat /home/user/kyouen_27sat/output/sweep_${TAG}_${seed}.json 2>/dev/null)
  echo "seed=$seed $(echo "$r" | jq -c '{found,nodes,ms}')" >> /home/user/kyouen_27sat/output/sweep_${TAG}.log
  case "$r" in *'"found":true'*) echo "FOUND seed=$seed" >> /home/user/kyouen_27sat/output/sweep_${TAG}.log; break;; esac
  i=$((i+1))
done
echo "SWEEP-${TAG}-DONE" >> /home/user/kyouen_27sat/output/sweep_${TAG}.log
