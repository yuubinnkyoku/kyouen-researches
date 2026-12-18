#!/bin/bash
# m=52 sweep orchestrator — family (24 chunks) + fast (13 profiles) + closure + agg.
# Same engine invocations as the published driver_gen.sh (m45plus kit), with two
# adaptations disclosed in the kit README:
#  (1) the fast stage runs as a 2-worker pool (2 cores) instead of the driver's
#      sequential internal loop (m44plus manual-parallel protocol, adapted to
#      this host's 2 cores); each profile writes a validated temp file and the
#      final dx51_x.jsonl is assembled in profiles13.txt order.
#  (2) the kit-external agg_m32plus.py call is omitted (it is not part of the
#      published kit; the final verdict is agg_m33plus.py 51, appended to the log).
# Resumable: family chunks and fast temp files are skipped when they validate.
cd /home/user/work/m52plus
M=52
NC=8
ENG=wsearch34x.js
LOG=driver_${M}.log
echo "driver start m=$M $(date -u +%FT%TZ) engine=$(md5sum $ENG | cut -d' ' -f1) nchunks=$NC" >> $LOG

python3 - <<EOF > nsub_${M}.txt
from math import comb
print(comb(${M},3))
EOF
NSUB=$(cat nsub_${M}.txt)

bounds=$(python3 - <<EOF
n=${NC}; N=${NSUB}
step=N//n
b=[0]
for i in range(1,n):
    b.append(min(i*step,N))
b.append(N)
print(' '.join(str(x) for x in b))
EOF
)
echo "nsub=$NSUB bounds=[$bounds]" >> $LOG

run_chunk() {
  local Y=$1 lo=$2 hi=$3 tag=$4
  local out=family_${M}_Y${Y}_${tag}.raw
  if [ -s "$out" ] && jq -e --argjson lo "$lo" --argjson hi "$hi" --argjson m "$M" '.ia[0]==$lo and .ia[1]==$hi and .m==$m' "$out" >/dev/null 2>&1; then
    echo "skip existing $out" >> $LOG; return 0
  fi
  node $ENG $M $Y --ia=$lo --ib=$hi --quiet > "$out" 2>>family_${M}.err
  echo "done Y=$Y [$lo,$hi) $(date -u +%T) $(cat $out)" >> $LOG
}

set -- $bounds
ARGS=("$@")
for Y in 0 1 2; do
  i=0
  while [ $i -lt $NC ]; do
    run_chunk $Y ${ARGS[$i]} ${ARGS[$((i+1))]} c$i &
    if [ $(( (i+1) % 2 )) -eq 0 ]; then wait; fi
    i=$((i+1))
  done
  wait
done
echo "family m=$M all chunks done $(date -u +%T)" >> $LOG

# fast stage: 2-worker pool over the 13 profiles (heavy first for packing).
run_fast() {
  local p=$1
  local tmp=dx${M}_tmp_${p//,/_}.json
  if [ -s "$tmp" ] && [ "$(grep -c '^{' $tmp)" = 1 ] && jq -e --arg p "$p" --argjson m "$M" '.mode=="fast" and .m==$m and .prof==$p' "$tmp" >/dev/null 2>&1; then
    echo "skip existing fast $p" >> $LOG; return 0
  fi
  node dx34x.js fast $M "$p" 2>/dev/null | grep '^{' > "$tmp"
  echo "fast m=$M prof=$p done $(date -u +%T) $(cat $tmp)" >> $LOG
}
export M LOG
export -f run_fast

if [ ! -s dx${M}_x.jsonl ] || [ "$(grep -c '^{' dx${M}_x.jsonl)" != 13 ]; then
  ( for p in 3,2,2 2,3,2; do run_fast "$p"; done ) &
  W1=$!
  ( for p in 2,2,3 3,2,1 3,1,2 2,3,1 1,3,2 2,1,3 1,2,3 3,1,1 1,3,1 1,1,3 2,2,2; do run_fast "$p"; done ) &
  W2=$!
  wait $W1 $W2
  # assemble in profiles13.txt order after validating every temp
  : > dx${M}_x.jsonl
  ok=1
  while read p; do
    tmp=dx${M}_tmp_${p//,/_}.json
    if [ -s "$tmp" ] && [ "$(grep -c '^{' $tmp)" = 1 ] && jq -e --arg p "$p" --argjson m "$M" '.mode=="fast" and .m==$m and .prof==$p' "$tmp" >/dev/null 2>&1; then
      cat "$tmp" >> dx${M}_x.jsonl
    else
      ok=0
      echo "FAST TEMP INVALID prof=$p" >> $LOG
    fi
  done < profiles13.txt
  if [ "$ok" = 1 ] && [ "$(grep -c '^{' dx${M}_x.jsonl)" = 13 ]; then
    echo "fast m=$M xword done $(date -u +%T)" >> $LOG
  else
    echo "fast m=$M INCOMPLETE $(date -u +%T)" >> $LOG
  fi
fi
python3 closure_check.py check $M > closure_check_${M}.jsonl 2>>family_${M}.err
python3 agg_m33plus.py $M >> $LOG 2>&1
echo "driver m=$M done $(date -u +%FT%TZ)" >> $LOG
