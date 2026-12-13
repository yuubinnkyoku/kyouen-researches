#!/bin/bash
# r2281 60M gate battery (4 passes) + third pair if resolved
W=/home/user/kwork/r2281esc
L=/home/user/knowledge/kyouen-research/_n11-174th-class4137-lane
cp $L/bin/host_bin $W/host_bin && chmod +x $W/host_bin
cp $L/third/third_impl.js $W/
cp $L/input/r2281.input.csv $W/
cd $W
echo "$(date -u +%T) R2281ESC_START bin=$(sha256sum $W/host_bin | cut -c1-16)" >> esc.log
for i in 1 2 3 4; do
  [ -s $W/r2281.60000000.pp$i.out ] && grep -aq "# replay_done" $W/r2281.60000000.pp$i.out || \
  $W/host_bin --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay=$W/r2281.input.csv --exact-replay-budget=60000000 \
    > $W/r2281.60000000.pp$i.out 2> $W/r2281.60000000.pp$i.err
  echo "$(date -u +%T) pass$i done: $(grep -a '^replay,' $W/r2281.60000000.pp$i.out | cut -d, -f4-8)" >> esc.log
done
f1=$(grep -a "^replay," $W/r2281.60000000.pp1.out | cut -d, -f4-8)
f2=$(grep -a "^replay," $W/r2281.60000000.pp2.out | cut -d, -f4-8)
f3=$(grep -a "^replay," $W/r2281.60000000.pp3.out | cut -d, -f4-8)
f4=$(grep -a "^replay," $W/r2281.60000000.pp4.out | cut -d, -f4-8)
echo "$(date -u +%T) sigs [$f1][$f2][$f3][$f4]" >> esc.log
if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ] && [ -n "$f1" ]; then
  res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
  echo "$(date -u +%T) R2281ESC gate result=$res nodes=$nodes" >> esc.log
  echo "$res $nodes 60000000 esc" > $W/r2281.esc.done
  if [ "$res" = "1" ] || [ "$res" = "2" ]; then
    for side in A B; do
      [ -s $W/r2281.third.$side.60000000 ] || \
      node $W/third_impl.js --lo=1729945206863695876 --hi=0 --stones=5 --legal=96 --row=2281 --cap=60000000 > $W/r2281.third.$side.60000000 2>/dev/null
      echo "$(date -u +%T) third $side: $(cat $W/r2281.third.$side.60000000)" >> esc.log
    done
  fi
else
  echo "$(date -u +%T) R2281ESC NOT_NODE_EXACT or empty" >> esc.log
fi
echo "$(date -u +%T) R2281ESC_DONE" >> esc.log
