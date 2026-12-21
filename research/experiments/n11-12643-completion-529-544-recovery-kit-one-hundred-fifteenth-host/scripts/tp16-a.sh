#!/bin/bash
cd /home/user/gatework
run() { cap=${6:-15000000}; node third_impl.js --row=$1 --lo=$2 --hi=$3 --stones=5 --legal=$4 --cap=$cap > traws/$1.t$5.out 2> traws/$1.t$5.err; echo "$(date -u +%H:%M:%S) third $1 pass $5 done" >> third-batch.log; cp -f traws/$1.t$5.* /home/user/knowledge/kyouen-research/_n97-lane-kit/raws-529-544/ 2>/dev/null; }
for p in r0 r1; do
  run 529 1188967893811856384 4 88 $p
  run 531 1188967898106822656 4 95 $p
  run 533 1206982292321337344 4 91 $p
  run 535 1152956688978935920 0 80 $p
  run 537 1153062242095202416 0 93 $p
  run 539 1152921504606849136 0 95 $p
  run 541 1152921504606879856 0 87 $p
  run 543 1152921504606855280 0 81 $p
done
echo "$(date -u +%H:%M:%S) STREAM-A16 DONE" >> third-batch.log
