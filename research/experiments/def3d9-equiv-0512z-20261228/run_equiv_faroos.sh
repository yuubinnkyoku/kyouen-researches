#!/bin/sh
# Far-OOS DEF3-D9 equivalence check s=31..34, 1400 fams/chunk, fresh node per chunk.
# p(31)=6842 (5 chunks), p(32)=8349 (6), p(33)=10143 (8), p(34)=12310 (9).
set -e
run_s () { # s nchunks
  i=0
  while [ $i -lt $2 ]; do
    node equiv_faroos_def3d9.js $1 $i 1400
    i=$((i+1))
  done
}
run_s 31 5
run_s 32 6
run_s 33 8
run_s 34 9
