#!/bin/bash
cd /home/user/gatework
run() { node third_impl.js --row=$1 --lo=$2 --hi=$3 --stones=5 --legal=$4 --cap=15000000 > traws/$1.t$5.out 2> traws/$1.t$5.err; echo "$(date -u +%H:%M:%S) third $1 pass $5 done" >> third-batch.log; }
for p in r0 r1; do
  run 520 1188967895959339008 4 91 $p
  run 522 1188972291858366464 4 93 $p
  run 524 1152921504615235696 0 89 $p
  run 526 1152921513196781680 0 88 $p
  run 528 1152921642045800560 0 87 $p
done
echo "$(date -u +%H:%M:%S) STREAM-A DONE" >> third-batch.log
