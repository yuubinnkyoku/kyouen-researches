#!/bin/bash
cd /home/user/work/kyouen
mkdir -p output
echo "=== sweep start $(date -u +%Y-%m-%dT%H:%M:%SZ) (published-pin b1sweep.py, 2 streams)" > output/ext_chunks.log
run_chunk() {
  local lo=$1 hi=$2
  echo "=== chunk $lo..$hi start $(date -u +%H:%M:%SZ)" >> output/ext_chunks.log
  python3 scripts/b1sweep.py "$lo" "$hi" "state_${lo}.txt" "output/chunk_${lo}_${hi}.log"
  local rc=$?
  echo "=== chunk $lo..$hi done $(date -u +%H:%M:%SZ) rc=$rc" >> output/ext_chunks.log
}
(
  for c in "94906269 200000000" "200000001 300000000" "300000001 400000000" "400000001 500000000" "500000001 600000000"; do
    set -- $c; run_chunk $1 $2
  done
) &
(
  for c in "600000001 700000000" "700000001 800000000" "800000001 900000000" "900000001 1000000000"; do
    set -- $c; run_chunk $1 $2
  done
) &
wait
echo "=== ALL DONE $(date -u +%H:%M:%SZ)" >> output/ext_chunks.log
