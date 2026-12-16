#!/bin/bash
# 1305z third-party cold re-measure of the 1250z gateesc battery (bank untouched)
cd /home/user/kwork/xcheck-remeasure
echo "REMEASURE1305Z_START $(date -u +%F' '%T)"
./host_bin --n=11 --memo=22 --only=5 --exact-order=count --exact-replay=k18.input.csv --exact-replay-budget=15000000 > k18cal.pp1.out 2> k18cal.pp1.err
echo "k18cal: $(grep -a '^replay,' k18cal.pp1.out | cut -d, -f4-8)"
for row in 3326 3310; do
  for pp in A B; do
    ./host_bin --n=11 --memo=22 --only=5 --exact-order=count --exact-replay=r${row}.input.csv --exact-replay-budget=40000000 > r${row}.${pp}.40000000.out 2> r${row}.${pp}.40000000.err
    echo "r${row} pass${pp}: $(grep -a '^replay,' r${row}.${pp}.40000000.out | cut -d, -f4-8)"
  done
done
echo "REMEASURE1305Z_DONE $(date -u +%F' '%T)"
