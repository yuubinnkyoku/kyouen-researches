#!/bin/bash
# Independent family-stage rerun for the m49plus xcheck: same engine invocation
# as the published sweep49.sh family section (node wsearch34x.js 49 Y
# --ia=lo --ib=hi --quiet), executed fresh in this session. Per-chunk outputs
# are written to rerun_49/ and compared field-by-field (ms excluded) against
# the published driver_49.log per-chunk JSONs by compare_rerun.py.
cd /home/user/work/m49xcheck
mkdir -p rerun_49
cd rerun_49
cp /home/user/work/q4ext57/wsearch34x.js /home/user/work/q4ext57/sat.js .
M=49
NC=8
NSUB=18424
bounds="0 2303 4606 6909 9212 11515 13818 16121 18424"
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
