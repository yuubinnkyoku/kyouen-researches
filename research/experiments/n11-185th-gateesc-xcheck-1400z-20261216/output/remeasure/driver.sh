#!/bin/bash
# XR layer: independent cold re-measurement of the 1250z gateesc battery
# (1330z xcheck session). Bank/lane untouched; all outputs in this scratch dir.
set -u
BANK=/home/user/knowledge/kyouen-research/_n11-185th-gateesc-1250z-20261216-bank
W=/home/user/stage/remeasure1330z
BIN=$W/host_bin
cp "$BANK/bin/host_bin" "$BIN"; chmod +x "$BIN"
LOG=$W/remeasure.log
bpin=36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
[ "$(sha256sum "$BIN" | cut -d' ' -f1)" = "$bpin" ] || { echo "BIN_PIN_FAIL" >> $LOG; exit 1; }
echo "$(date -u +%F' '%T) REMEASURE1330Z_START pid=$$ bin=$bpin" >> $LOG
for i in 1 2; do
  "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$BANK/input/k18.input.csv" --exact-replay-budget=15000000 \
    > "$W/k18cal.pp$i.out" 2> "$W/k18cal.pp$i.err"
  echo "$(date -u +%T) k18cal pp$i done" >> $LOG
done
for row in 3326 3310; do
  for i in 1 2 3 4; do
    "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$BANK/input/r${row}.input.csv" --exact-replay-budget=40000000 \
      > "$W/r${row}.40000000.pp$i.out" 2> "$W/r${row}.40000000.pp$i.err"
    echo "$(date -u +%T) r$row 40M pp$i done" >> $LOG
  done
done
echo "$(date -u +%F' '%T) REMEASURE1330Z_DONE" >> $LOG
