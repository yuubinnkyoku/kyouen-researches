#!/bin/bash
cd /home/user/work/kyouen-fast
# k=20 main campaign (36 runs: T0 in {1.5,3,5} x init in {witness,random} x seeds 1..6)
OUT=output/sls_batch_k20.jsonl
: > $OUT
for T0 in 1.5 3 5; do
  for init in witness random; do
    for s in 1 2 3 4 5 6; do
      node scripts/sls_k10.js 20 2000000 $T0 $s $init 2>/dev/null >> $OUT
    done
  done
done
echo "DONE k=20"
# k=19 calibration + k=21..23 probes (18 runs each)
for k in 19 21 22 23; do
  OUT=output/sls_batch_k$k.jsonl
  : > $OUT
  for T0 in 1.5 3 5; do
    for init in witness random; do
      for s in 1 2 3; do
        node scripts/sls_k10.js $k 2000000 $T0 $s $init 2>/dev/null >> $OUT
      done
    done
  done
  echo "DONE k=$k"
done
echo ALLDONE
