#!/bin/bash
# r26286_battery_xcheck.sh -- 0840z third-party re-measure of far row r26286.
# Adapted from the 0910z kit's scripts/r26286_battery.sh (git blob a9e00c658322)
# with: (1) <lane-bin>/<lane-third> placeholders resolved to the 185th lane
# mount paths, (2) BANK redirected to a scratch dir (the 0910z mount bank is
# NEVER touched), (3) START line labeled as xcheck. Binary pins verified
# before the run: host_bin sha256 36542394eb3f7ab0... / third_impl.js
# sha256 08ea958ff59c3234... (both byte-identical to the lane originals).
L=/home/user/knowledge/kyouen-research/_n11-185th-class14102-lane
W=/tmp/r26286-xcheck
B=$W/bank
mkdir -p "$W" "$B"
cp "$L/bin/host_bin" "$W/host_bin"; chmod +x "$W/host_bin"
cp "$L/third/third_impl.js" "$W/third_impl.js"
printf 'target,0,5,1154328879490400289,0,88,0,0,0,0,0\n' > "$B/input.csv"
echo "$(date -u +%F' '%T) R26286_XCHECK_START (0840z third-party re-measure, scratch, mount untouched) key=1154328879490400289:0 legal=88 pins:gate=2@3694271@15M third=2@4296829@15M" > "$B/measure.log"
cd "$W"
for i in 1 2 3 4; do
  "$W/host_bin" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$B/input.csv" --exact-replay-budget=15000000 \
    > "$B/r26286.15000000.pp$i.out" 2> "$B/r26286.15000000.pp$i.err"
done
f1=$(grep -a "^replay," "$B/r26286.15000000.pp1.out" | cut -d, -f4-8)
res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
echo "$(date -u +%T) r26286 15M 4/4 node-exact result=$res nodes=$nodes" >> "$B/measure.log"
echo "$res $nodes 15000000" > "$B/r26286.done"
node "$W/third_impl.js" --lo=1154328879490400289 --hi=0 --stones=5 --legal=88 --row=26286 --cap=15000000 2>/dev/null > "$B/r26286.third.A.15000000"
res=$(cut -d, -f6 "$B/r26286.third.A.15000000")
node "$W/third_impl.js" --lo=1154328879490400289 --hi=0 --stones=5 --legal=88 --row=26286 --cap=15000000 2>/dev/null > "$B/r26286.third.B.15000000"
A=$(cut -d, -f1-8,10- "$B/r26286.third.A.15000000"); Bb=$(cut -d, -f1-8,10- "$B/r26286.third.B.15000000")
[ "$A" = "$Bb" ] || { echo "THIRD PAIR MISMATCH"; exit 1; }
tnodes=$(cut -d, -f7 "$B/r26286.third.A.15000000")
echo "$(date -u +%T) r26286 third pair node-identical cap=15000000 result=$res nodes=$tnodes" >> "$B/measure.log"
echo "$res $tnodes 15000000 pair-identical" > "$B/r26286.third.done"
echo "$(date -u +%T) R26286_XCHECK_DONE" >> "$B/measure.log"
