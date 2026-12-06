#!/bin/bash
# drive_m20s14.sh — one wave = ONE chunk of the m=20 Sigma=14 sweep (single core).
# Aborted (timeout) chunks are split into halves and retried in later waves.
# Coordination: any session can run this; .done markers prevent duplication.
K=/home/user/knowledge/kyouen-research/_fastlane-q5-m20-s14-kit
cd $K
W=output/m20s14
mkdir -p $W
touch $W/aborts.txt

# permPairs: perms 0,4,7,9 (profile 2,4,4,4) = 920550; perms 1,2,3,5,6,8 (3,3,4,4) = 1299600
plan() {
  for perm in 0 4 7 9; do
    for x in $(seq 0 100000 900000); do
      echo "$perm:$x:$((x+100000>920550?920550:x+100000))"
    done
  done
  for perm in 1 2 3 5 6 8; do
    for x in $(seq 0 100000 1200000); do
      echo "$perm:$x:$((x+100000>1299600?1299600:x+100000))"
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

plan | while IFS=: read -r perm pf pt; do
  if is_done "$perm" "$pf" "$pt"; then continue; fi
  echo "$perm:$pf:$pt"
done | head -1 > /tmp/wave_m20.txt

n=$(wc -l < /tmp/wave_m20.txt)
if [ "$n" -eq 0 ]; then echo "ALL_CHUNKS_DONE"; exit 0; fi

while IFS=: read -r perm pf pt; do
  rec="$W/p${perm}_${pf}_${pt}.jsonl"
  OUT="$rec" PAIR_FROM=$pf PAIR_TO=$pt DUMP_WITNESS="$W/witness.jsonl" \
    timeout 250 node scripts/search_mu5.js run 20 14 "$perm" $((perm+1)) \
    > "$W/p${perm}_${pf}_${pt}.stdout" 2>&1
  rc=$?
  if [ $rc -eq 0 ] || [ $rc -eq 3 ] || [ $rc -eq 4 ]; then
    echo "$rc" > "$rec.done"
  elif [ $rc -eq 124 ]; then
    echo "$perm:$pf:$pt" >> $W/aborts.txt
    rm -f "$rec"
  fi
  echo "rc=$rc perm=$perm from=$pf to=$pt" >> $W/chunk_rc.log
done < /tmp/wave_m20.txt
tail -1 $W/chunk_rc.log
echo "done_total=$(ls $W/*.done 2>/dev/null | wc -l)"
