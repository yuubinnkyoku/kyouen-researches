#!/bin/bash
# r26286_battery.sh -- duppin-side battery for far row r26286 (class 12301),
# the only live post-b33 pin-horizon forward-side obligation after the
# 185th class-14102 lane harvest (claim f1d02e9e, claim-before-measure).
# Protocol: 185th lane driver protocol, single row (gate 4 fresh-cold
# passes @15M node-exact on replay fields 4-8; third_impl.js pair A/B
# @15M node-identical on fields 1-8,10-). Pins: partner r3293
# gate 15M result=2 @3,694,271; third pair result=2 @4,296,829.
# Any deviation = WIN/LOSS or node CONFLICT, flagged immediately.
BANK=/home/user/knowledge/kyouen-research/_n11-r26286-duppin-side-0910z-20261216-bank
WORK=/home/user/work/r26286
mkdir -p "$BANK" "$WORK"
cp <lane-bin>/host_bin "$WORK/host_bin"; chmod +x "$WORK/host_bin"   # sha256 36542394eb3f7ab0...
cp <lane-third>/third_impl.js "$WORK/third_impl.js"                  # sha256 08ea958ff59c3234...
printf 'target,0,5,1154328879490400289,0,88,0,0,0,0,0\n' > "$BANK/input.csv"
echo "$(date -u +%F' '%T) R26286_START claim=f1d02e9e key=1154328879490400289:0 legal=88 pins:gate=2@3694271@15M third=2@4296829@15M" > "$BANK/measure.log"
cd "$WORK"
for i in 1 2 3 4; do
  "$WORK/host_bin" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$BANK/input.csv" --exact-replay-budget=15000000 \
    > "$BANK/r26286.15000000.pp$i.out" 2> "$BANK/r26286.15000000.pp$i.err"
done
f1=$(grep -a "^replay," "$BANK/r26286.15000000.pp1.out" | cut -d, -f4-8)
f2=$(grep -a "^replay," "$BANK/r26286.15000000.pp2.out" | cut -d, -f4-8)
f3=$(grep -a "^replay," "$BANK/r26286.15000000.pp3.out" | cut -d, -f4-8)
f4=$(grep -a "^replay," "$BANK/r26286.15000000.pp4.out" | cut -d, -f4-8)
if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ] && [ -n "$f1" ]; then
  res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
  echo "$(date -u +%T) r26286 15M 4/4 node-exact result=$res nodes=$nodes" >> "$BANK/measure.log"
  echo "$res $nodes 15000000" > "$BANK/r26286.done"
fi
node "$WORK/third_impl.js" --lo=1154328879490400289 --hi=0 --stones=5 --legal=88 --row=26286 --cap=15000000 2>/dev/null > "$BANK/r26286.third.A.15000000"
res=$(cut -d, -f6 "$BANK/r26286.third.A.15000000")
if [ "$res" = "1" ] || [ "$res" = "2" ]; then
  node "$WORK/third_impl.js" --lo=1154328879490400289 --hi=0 --stones=5 --legal=88 --row=26286 --cap=15000000 2>/dev/null > "$BANK/r26286.third.B.15000000"
  A=$(cut -d, -f1-8,10- "$BANK/r26286.third.A.15000000")
  B=$(cut -d, -f1-8,10- "$BANK/r26286.third.B.15000000")
  if [ "$A" = "$B" ]; then
    nodes=$(cut -d, -f7 "$BANK/r26286.third.A.15000000")
    echo "$(date -u +%T) r26286 third pair node-identical cap=15000000 result=$res nodes=$nodes" >> "$BANK/measure.log"
    echo "$res $nodes 15000000 pair-identical" > "$BANK/r26286.third.done"
  fi
fi
echo "$(date -u +%T) R26286_DONE" >> "$BANK/measure.log"
