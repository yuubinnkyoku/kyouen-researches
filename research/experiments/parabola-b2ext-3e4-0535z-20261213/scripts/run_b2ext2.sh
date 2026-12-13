#!/bin/bash
# b2 sweep extension (10^4, 3*10^4]: chunked, resumable via ledger.
cd /home/user/b2ext-0535z/scripts || exit 1
mkdir -p ../output/b2ext2
for start in $(seq 10001 500 29501); do
  end=$((start+499))
  if [ "$end" -gt 30000 ]; then end=30000; fi
  if [ -f ../output/b2ext2/ledger_${start}.done ]; then continue; fi
  python3 b2scan_fast.py "$start" "$end" "../output/b2ext2/fast_k_${start}_${end}.log" >> ../output/b2ext2/stdout.log 2>&1
  echo "done $start $end $(date -u +%H:%M:%SZ)" >> ../output/b2ext2/ledger.txt
  touch "../output/b2ext2/ledger_${start}.done"
done
echo "ALLDONE $(date -u +%H:%M:%SZ)" >> ../output/b2ext2/ledger.txt
