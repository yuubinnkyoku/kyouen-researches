#!/bin/sh
# run_x2.sh — X2: rerun the PUBLISHED independent checker (verify_witness.py,
# byte-identical to the 1645z kit copy, sha256 9c1346e3…) on all 23 chain
# witnesses a=29..51 plus the seed a=28, from this xcheck kit's input/ copies.
cd "$(dirname "$0")/.."
echo "X2 start $(date -u +%H:%M:%SZ)"
for a in $(seq 29 51); do
  T=$((a+7))
  echo "a=$a $(python3 scripts/verify_witness.py "$a" "$a" "$T" --file "input/chain1645z_extdiag_${a}x${a}_${T}.json" | tail -1)"
done
echo "a=28(seed) $(python3 scripts/verify_witness.py 28 28 35 --file input/seed_extdiag_28x28_35.json | tail -1)"
echo "X2 done $(date -u +%H:%M:%SZ)"
