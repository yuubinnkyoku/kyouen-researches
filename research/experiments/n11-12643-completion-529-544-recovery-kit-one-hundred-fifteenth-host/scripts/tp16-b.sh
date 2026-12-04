#!/bin/bash
cd /home/user/gatework
run() { cap=${6:-15000000}; node third_impl.js --row=$1 --lo=$2 --hi=$3 --stones=5 --legal=$4 --cap=$cap > traws/$1.t$5.out 2> traws/$1.t$5.err; echo "$(date -u +%H:%M:%S) third $1 pass $5 done" >> third-batch.log; cp -f traws/$1.t$5.* /home/user/knowledge/kyouen-research/_n97-lane-kit/raws-529-544/ 2>/dev/null; }
for p in r0 r1; do
  run 530 1197975093066596352 4 86 $p 30000000
  run 532 1188976689904877568 4 95 $p
  run 534 1152939096792891504 0 85 $p
  run 536 1152991873351024752 0 85 $p
  run 538 1153202979583557744 0 86 $p
  run 540 1152921504606863472 0 81 $p
  run 542 1152921504606851184 0 88 $p
  run 544 1188967893811855360 6 88 $p
done
echo "$(date -u +%H:%M:%S) STREAM-B16 DONE" >> third-batch.log
