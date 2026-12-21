#!/bin/bash
# Independent family-stage rerun for the m47plus xcheck: same engine invocation
# as the published sweep47.sh family section (node wsearch34x.js 47 Y
# --ia=lo --ib=hi --quiet), executed fresh in this session (2-worker, setsid).
cd /home/user/work/kyouen-m57/xcheck
mkdir -p rerun_47
cd rerun_47
cp /home/user/work/kyouen-m57/xcheck/m47kit/scripts/wsearch34x.js /home/user/work/kyouen-m57/xcheck/m47kit/scripts/sat.js .
M=47
NC=8
NSUB=16215
bounds="0 2026 4052 6078 8104 10130 12156 14182 16215"
set -- $bounds
ARGS=("$@")
run_chunk() {
  local Y=$1 lo=$2 hi=$3 tag=$4
  node wsearch34x.js $M $Y --ia=$lo --ib=$hi --quiet > fam_${M}_Y${Y}_${tag}.raw 2>/dev/null
  echo "rerun done Y=$Y [$lo,$hi) $(date -u +%T) $(cat fam_${M}_Y${Y}_${tag}.raw)"
}
for Y in 0 1 2; do
  i=0
  while [ $i -lt $NC ]; do
    run_chunk $Y ${ARGS[$i]} ${ARGS[$((i+1))]} c$i &
    if [ $(( (i+1) % 2 )) -eq 0 ]; then wait; fi
    i=$((i+1))
  done
  wait
done
echo "rerun family m=$M all chunks done $(date -u +%FT%TZ)"
