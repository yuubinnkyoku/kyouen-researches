#!/bin/bash
# Independent family-stage rerun for the m51plus xcheck: same engine invocation
# as the published driver_gen.sh family section (node wsearch34x.js 46 Y
# --ia=lo --ib=hi --quiet), executed fresh in this session (2-worker, setsid).
cd /home/user/work/xcheck51/rerun_51
cp ../stage/scripts/wsearch34x.js ../stage/scripts/sat.js .
M=51
NC=8
NSUB=20825
bounds="0 2603 5206 7809 10412 13015 15618 18221 20825"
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
