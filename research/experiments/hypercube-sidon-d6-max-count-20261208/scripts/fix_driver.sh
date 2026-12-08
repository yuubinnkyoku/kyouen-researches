#!/bin/bash
# d=6 maximum-Sidon-set counting driver. Resume-safe: skips sub-jobs whose
# output JSON already exists and parses. Usage: count_driver.sh <A|B>
WHICH=$1
cd "$(dirname "$0")"
OUTDIR=../output/d6_count
mkdir -p "$OUTDIR"
LOG="$OUTDIR/fixdriver_${WHICH}.log"
QUEUE="$OUTDIR/queue_fix.txt"
echo "DRIVER $WHICH START $(date -u +%FT%TZ)" >> "$LOG"
n=0
while read -r line; do
  n=$((n+1))
  if [ $((n % 2)) -eq 1 ] && [ "$WHICH" = "B" ]; then continue; fi
  if [ $((n % 2)) -eq 0 ] && [ "$WHICH" = "A" ]; then continue; fi
  w=$(echo "$line" | cut -d' ' -f1)
  p=$(echo "$line" | cut -d' ' -f2)
  r=$(echo "$line" | cut -d' ' -f3)
  OUT="$OUTDIR/j_w${w}_p${p}_r${r}.json"
  if [ -s "$OUT" ] && node -e "const j=require('$OUT');if(typeof j.count!=='number')process.exit(1)" 2>/dev/null; then
    continue
  fi
  node count0.js 6 15 "$w" "$p" "$r" "$OUT" 2>>"$LOG"
  rc=$?
  if [ $rc -ne 0 ]; then echo "JOB FAIL w=$w p=$p r=$r rc=$rc $(date -u +%FT%TZ)" >> "$LOG"; fi
done < "$QUEUE"
echo "DRIVER $WHICH DONE $(date -u +%FT%TZ)" >> "$LOG"
