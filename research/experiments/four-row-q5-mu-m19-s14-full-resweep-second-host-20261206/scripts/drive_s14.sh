#!/bin/bash
# drive_s14.sh — one wave of 2 parallel chunks of the m=19 Sigma=14 sweep.
# Aborted (timeout) chunks are automatically split into halves for retry.
K=/home/user/knowledge/kyouen-research/_fastlane-q5-mu-m19s14-kit
cd $K
W=output/m19s14
mkdir -p $W
touch $W/aborts.txt

plan() {
  for perm in 0 4 7 9; do
    for x in 0 100000 200000 300000 400000 500000 600000; do
      echo "$perm:$x:$((x+100000))"
    done
  done
  for perm in 1 2 3 5 6 8; do
    for x in 0 200000 400000 600000 800000; do
      echo "$perm:$x:$((x+200000))"
    done
  done
  # split retries for aborted ranges (skip if the parent range later completed)
  while IFS=: read -r aperm af at; do
    [ -z "$aperm" ] && continue
    if is_done "$aperm" "$af" "$at"; then continue; fi
    mid=$(( (af + at) / 2 ))
    echo "$aperm:$af:$mid"
    echo "$aperm:$mid:$at"
  done < $W/aborts.txt
}

is_done() { [ -f "$W/p$1_$2_$3.jsonl.done" ]; }

plan | sort -u | while IFS=: read -r perm pf pt; do
  if is_done "$perm" "$pf" "$pt"; then continue; fi
  # skip base chunks registered as aborted (they retry only as split halves)
  if grep -q "^$perm:$pf:$pt$" $W/aborts.txt; then continue; fi
  echo "$perm:$pf:$pt"
done | head -2 > /tmp/wave.txt

n=$(wc -l < /tmp/wave.txt)
if [ "$n" -eq 0 ]; then echo "ALL_CHUNKS_DONE"; exit 0; fi

while IFS=: read -r perm pf pt; do
  (
    rec="$W/p${perm}_${pf}_${pt}.jsonl"
    OUT="$rec" PAIR_FROM=$pf PAIR_TO=$pt DUMP_WITNESS="$W/witness.jsonl" \
      timeout 250 node scripts/search_mu5.js run 19 14 "$perm" $((perm+1)) \
      > "$W/p${perm}_${pf}_${pt}.stdout" 2>&1
    rc=$?
    if [ $rc -eq 0 ] || [ $rc -eq 3 ] || [ $rc -eq 4 ]; then
      echo "$rc" > "$rec.done"
    elif [ $rc -eq 124 ]; then
      echo "$perm:$pf:$pt" >> $W/aborts.txt
      rm -f "$rec"
    fi
    echo "rc=$rc perm=$perm from=$pf to=$pt" >> $W/chunk_rc.log
  ) &
done < /tmp/wave.txt
wait
echo "wave_done picked=$n done_total=$(ls $W/*.done 2>/dev/null | wc -l) aborts=$(wc -l < $W/aborts.txt)"
tail -2 $W/chunk_rc.log
