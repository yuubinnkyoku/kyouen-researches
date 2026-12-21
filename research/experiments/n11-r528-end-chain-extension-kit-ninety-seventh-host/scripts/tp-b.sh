#!/bin/bash
cd /home/user/gatework
run() { node third_impl.js --row=$1 --lo=$2 --hi=$3 --stones=5 --legal=$4 --cap=15000000 > traws/$1.t$5.out 2> traws/$1.t$5.err; echo "$(date -u +%H:%M:%S) third $1 pass $5 done" >> third-batch.log; }
for p in r0 r1; do
  run 521 1188967893811855872 4 96 $p
  run 523 1152921504611041392 0 93 $p
  run 525 1152921504673955952 0 86 $p
  run 527 1152921521786716272 0 80 $p
done
echo "$(date -u +%H:%M:%S) STREAM-B DONE" >> third-batch.log
