#!/bin/bash
# far-OOS DEF3-D10 s=31..34: dump in 1500-fam chunks (fresh process each), then check vs claim.
cd /home/user/work/def2d9
for S in 31 32 33 34; do
  P=$(node -e "function p(n){let t=0;(function r(rem,max){if(rem===0){t++;return;}for(let x=Math.min(max,rem);x>=1;x--)r(rem-x,x)})(n,n);console.log(t)}" <<< "" 2>/dev/null; node oos_chunk_def3d10.js $S 0 100000000 2>/dev/null | wc -l)
  N=$(( (P + 1499) / 1500 ))
  for ((i=0; i<N; i++)); do
    node oos_chunk_def3d10.js $S $i 1500 2>/dev/null >> /tmp/oos_d3d10_$S.jsonl
  done
  echo "s=$S dumped $(wc -l < /tmp/oos_d3d10_$S.jsonl) / $P"
done
