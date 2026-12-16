#!/bin/bash
# Generic family+fast sweep driver for width m (m>=33, two-word engines).
# Usage: bash driver_gen.sh <m> [nchunks]
# Resumable: skips chunks whose raw output already validates.
cd /home/user/q4ext
M=$1
NC=${2:-3}
ENG=wsearch34x.js
LOG=driver_${M}.log
echo "driver start m=$M $(date -u +%FT%TZ) engine=$(md5sum $ENG | cut -d' ' -f1) nchunks=$NC" >> $LOG

python3 - <<EOF > nsub_${M}.txt
from math import comb
print(comb(${M},3))
EOF
NSUB=$(cat nsub_${M}.txt)

# chunk boundaries: near-equal, last chunk closed at NSUB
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
export M ENG LOG

set -- $bounds
ARGS=("$@")
for Y in 0 1 2; do
  # launch chunks in pairs of 2 (2 cores)
  i=0
  while [ $i -lt $NC ]; do
    run_chunk $Y ${ARGS[$i]} ${ARGS[$((i+1))]} c$i &
    if [ $(( (i+1) % 2 )) -eq 0 ]; then wait; fi
    i=$((i+1))
  done
  wait
done
echo "family m=$M all chunks done $(date -u +%T)" >> $LOG

# fast sweep (two-word engine; pinned engine cannot run at m>=33)
if [ ! -s dx${M}_x.jsonl ] || [ "$(grep -c '^{' dx${M}_x.jsonl)" != 13 ]; then
  : > dx${M}_x.jsonl
  while read p; do node dx34x.js fast $M "$p" 2>/dev/null | grep '^{' >> dx${M}_x.jsonl; done < profiles13.txt
  echo "fast m=$M xword done $(date -u +%T)" >> $LOG
fi
python3 closure_check.py check $M > closure_check_${M}.jsonl 2>>family_${M}.err
python3 agg_m32plus.py $M >> $LOG 2>&1
echo "driver m=$M done $(date -u +%FT%TZ)" >> $LOG
