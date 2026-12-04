#!/bin/bash
cd /home/user/gatework
mkdir -p traws
run() { # row lo hi legal cap
  node third_impl.js --row=$1 --lo=$2 --hi=$3 --stones=5 --legal=$4 --cap=$5 > traws/$1.t$6.out 2> traws/$1.t$6.err
  echo "$(date -u +%H:%M:%S) third $1 pass $6 done" >> third-batch.log
}
(
  run 574 1188950507784241184 0 84 30000000 r0
  run 574 1188950507784241184 0 84 30000000 r1
) &
(
  run 582 1188950370345287712 2 78 15000000 r0
  run 582 1188950370345287712 2 78 15000000 r1
) &
(
  run 585 1152922604118474784 70368744177666 82 15000000 r0
  run 585 1152922604118474784 70368744177666 82 15000000 r1
) &
wait
echo "$(date -u +%H:%M:%S) THIRDPAIRS ALL DONE" >> third-batch.log