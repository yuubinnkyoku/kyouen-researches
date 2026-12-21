#!/bin/bash
# batch.sh — m=20 q=5 Sigma<=13 sweep: run queue chunks until BUDGET seconds.
# Single process (1.0 CPU cgroup). Resume-safe: .done markers, one bash call
# per invocation, never exceed BUDGET (default 245 < 300s bash limit).
# rc: 0=witness (STOP), 3=complete no-witness, 4=complete with unknown pairs
#     (flagged), 124=timeout (split/retry), other=error (flagged).
K=/home/user/knowledge/kyouen-research/_fastlane-q5-m20-kit
cd "$K" || exit 1
W=output/m20s0_13
mkdir -p "$W"
BUDGET=${BUDGET:-245}
SECONDS=0
ran=0

run_one() { # sig ps pe pf pt
  local sig=$1 ps=$2 pe=$3 pf=$4 pt=$5
  local name="c${sig}_${ps}_${pe}_${pf}_${pt}"
  if [ -f "$W/$name.done" ] || [ -f "$W/$name.abort" ]; then return 0; fi
  local rem=$(( BUDGET - SECONDS ))
  if [ $rem -lt 30 ]; then echo "BUDGET_EXHAUSTED rem=$rem"; return 9; fi
  local rec="$W/$name.jsonl"
  rm -f "$rec"
  OUT="$rec" PAIR_FROM=$pf PAIR_TO=$pt DUMP_WITNESS="$W/witness.jsonl" \
    timeout $rem node scripts/search_mu5.js run 20 "$sig" "$ps" "$pe" \
    < /dev/null > "$W/$name.stdout" 2>&1
  local rc=$?
  echo "rc=$rc $name at=${SECONDS}s" >> "$W/chunk_rc.log"
  if [ $rc -eq 0 ]; then
    touch "$W/$name.done" "$W/$name.witness"
    echo "*** WITNESS in $name — batch stopped ***"
    return 8
  elif [ $rc -eq 3 ]; then
    touch "$W/$name.done"
  elif [ $rc -eq 4 ]; then
    touch "$W/$name.done" "$W/$name.unknown"
  elif [ $rc -eq 124 ]; then
    rm -f "$rec"
    touch "$W/$name.abort"
    if [ "$pe" -eq $((ps+1)) ] && [ "$pf" -ge 0 ] && [ "$pt" -ge 0 ] && [ $((pt-pf)) -ge 40000 ]; then
      local mid=$(( (pf + pt) / 2 ))
      echo "$sig $ps $pe $pf $mid" >> queue_retry.txt
      echo "$sig $ps $pe $mid $pt" >> queue_retry.txt
      echo "ABORT_SPLIT $name -> [$pf,$mid) [$mid,$pt)" >> "$W/chunk_rc.log"
    else
      echo "$sig $ps $pe $pf $pt" >> queue_retry.txt
      echo "ABORT_REQUEUE $name" >> "$W/chunk_rc.log"
    fi
  else
    touch "$W/$name.error"
    echo "$sig $ps $pe $pf $pt rc=$rc" >> "$W/errors.txt"
  fi
  ran=$((ran+1))
  return 0
}

while read -r sig ps pe pf pt; do
  [ -z "${sig:-}" ] && continue
  run_one "$sig" "$ps" "$pe" "$pf" "$pt"; rc=$?
  [ $rc -eq 9 ] && break
  [ $rc -eq 8 ] && break
done < queue.txt

if [ ! -f "$W/witness.flag" ]; then :; fi
if [ $rc -ne 8 ] && [ -f queue_retry.txt ]; then
  while read -r sig ps pe pf pt; do
    [ -z "${sig:-}" ] && continue
    run_one "$sig" "$ps" "$pe" "$pf" "$pt"; rc=$?
    [ $rc -eq 9 ] && break
    [ $rc -eq 8 ] && break
  done < queue_retry.txt
fi

echo "ran=$ran elapsed=${SECONDS}s done=$(ls "$W"/*.done 2>/dev/null | wc -l) abort=$(ls "$W"/*.abort 2>/dev/null | wc -l) err=$(ls "$W"/*.error 2>/dev/null | wc -l)"
