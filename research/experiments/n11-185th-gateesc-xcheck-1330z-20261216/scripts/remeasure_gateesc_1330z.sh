#!/bin/bash
# remeasure_gateesc_xcheck_1330z.sh -- independent cold re-measurement of the
# 1250z gate-esc battery gate side (third-party xcheck, 1330z session).
# Scratch only: the knowledge-mount bank is never written. 2 parallel workers
# (r3310, r3326), 4 fresh-cold passes @40M each; k18cal 2 passes @15M first.
set -u
W=/home/user/xwork-gateesc-xcheck
B=/home/user/knowledge/kyouen-research/_n11-185th-gateesc-1250z-20261216-bank
BIN=$W/host_bin
LOG=$W/remeasure.log

echo "$(date -u +%F' '%T) XREMEASURE1330Z_START bin=$(sha256sum "$BIN" | cut -c1-16)" >> "$LOG"

# ---- k18cal: 2 fresh-cold gate passes @15M ----
for i in 1 2; do
  "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$B/input/k18.input.csv" --exact-replay-budget=15000000 \
    > "$W/k18cal.pp$i.out" 2> "$W/k18cal.pp$i.err"
  echo "$(date -u +%T) k18cal pp$i done" >> "$LOG"
done

# ---- row workers: 4 fresh-cold passes @40M ----
row_worker() { # row
  local row=$1
  for i in 1 2 3 4; do
    "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$B/input/r${row}.input.csv" --exact-replay-budget=40000000 \
      > "$W/r${row}.40000000.pp${i}.out" 2> "$W/r${row}.40000000.pp${i}.err"
    echo "$(date -u +%T) r$row pp$i done" >> "$LOG"
  done
}
row_worker 3326 &
P1=$!
row_worker 3310 &
P2=$!
wait $P1 $P2
echo "$(date -u +%F' '%T) XREMEASURE1330Z_DONE" >> "$LOG"
