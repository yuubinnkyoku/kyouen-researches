#!/bin/bash
# Verification run: published b2scan.py (unmodified logic, slow O(k^2)/board)
# over the full extension range (1000, 10^4], chunked with a ledger so an
# environment reset can resume without losing completed chunks.
cd /home/user/b2ext-0535z/scripts || exit 1
mkdir -p ../output/pubverify
for start in $(seq 1001 250 9751); do
  end=$((start+249))
  if [ "$end" -gt 10000 ]; then end=10000; fi
  if [ -f ../output/pubverify/ledger_${start}.done ]; then continue; fi
  python3 b2scan.py "$start" "$end" "../output/pubverify/pub_k_${start}_${end}.log" >> ../output/pubverify/stdout.log 2>&1
  echo "done $start $end $(date -u +%H:%M:%SZ)" >> ../output/pubverify/ledger.txt
  touch "../output/pubverify/ledger_${start}.done"
done
echo "ALLDONE $(date -u +%H:%M:%SZ)" >> ../output/pubverify/ledger.txt
