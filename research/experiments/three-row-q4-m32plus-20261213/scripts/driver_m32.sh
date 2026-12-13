#!/bin/bash
# m32 family sweep driver: wsearch34p (patched pinned engine) at m=32, Y=0,1,2,
# 3 ia-chunks each, 2 jobs in parallel, resumable (skips completed chunks).
# Also runs the m=28 Y=0 calibration row (vs published ext28plus) first.
cd /home/user/q4ext
ENG=wsearch34p.js
LOG=driver_m32.log
echo "driver start $(date -u +%FT%TZ) engine=$(md5sum $ENG | cut -d' ' -f1)" >> $LOG

# calibration row (m=28 Y=0 full run, pinned-identical below m=32)
if [ ! -s family_28_Y0_cal.raw ]; then
  node wsearch34p.js 28 0 --quiet > family_28_Y0_cal.raw 2>>family_m32.err
  echo "cal m28 Y0 done $(date -u +%T) $(cat family_28_Y0_cal.raw)" >> $LOG
fi

# m=32 family: 3 Y x 3 chunks
CHUNKS="0 1654 1654 3307 3307 4960"
run_chunk() {
  local Y=$1 lo=$2 hi=$3 tag=$4
  local out=family_32_Y${Y}_${tag}.raw
  if [ -s "$out" ] && jq -e --argjson lo "$lo" --argjson hi "$hi" '.ia[0]==$lo and .ia[1]==$hi and .m==32' "$out" >/dev/null 2>&1; then
    echo "skip existing $out" >> $LOG; return 0
  fi
  node $ENG 32 $Y --ia=$lo --ib=$hi --quiet > "$out" 2>>family_m32.err
  echo "done Y=$Y [$lo,$hi) $(date -u +%T) $(cat $out)" >> $LOG
}
export -f run_chunk
export ENG LOG

JOBS=""
for Y in 0 1 2; do
  set -- $CHUNKS
  run_chunk $Y $1 $2 c0 &
  run_chunk $Y $3 $4 c1 &
  wait
  run_chunk $Y $5 $6 c2 &
  wait
done
echo "family m32 all chunks done $(date -u +%T)" >> $LOG

# m=32 fast sweep: patched pinned engine + two-word engine cross-check
if [ ! -s dx32_p.jsonl ]; then
  : > dx32_p.jsonl
  while read p; do node dx34p.js fast 32 "$p" 2>/dev/null | grep '^{' >> dx32_p.jsonl; done < profiles13.txt
  echo "fast m32 pinned done $(date -u +%T)" >> $LOG
fi
if [ ! -s dx32_x.jsonl ]; then
  : > dx32_x.jsonl
  while read p; do node dx34x.js fast 32 "$p" 2>/dev/null | grep '^{' >> dx32_x.jsonl; done < profiles13.txt
  echo "fast m32 xword done $(date -u +%T)" >> $LOG
fi
python3 closure_check.py check 32 > closure_check_32.jsonl 2>>family_m32.err
echo "driver done $(date -u +%FT%TZ)" >> $LOG
