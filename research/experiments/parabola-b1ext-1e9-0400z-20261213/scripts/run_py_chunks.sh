#!/bin/bash
# run_py_chunks.sh — published Python pin (b1fast_scan.py, unmodified) over the
# new territory 94,906,269..1e9 in 1e7-k chunks with a per-chunk ledger for
# resumability. Survivors append to py_1e9_survivors.jsonl after each chunk
# completes (chunk stdout to a temp file first, so an interrupted chunk never
# leaves partial lines in the global file).
cd "$(dirname "$0")"
OUT="$(dirname "$0")/../output"
LEDGER=$OUT/py_1e9_chunk_ledger.log
SURV=$OUT/py_1e9_survivors.jsonl
touch "$LEDGER" "$SURV"
KMIN=94906269
KMAX=1000000000
CH=10000000
k=$KMIN
while [ $k -le $KMAX ]; do
  hi=$(( k + CH - 1 )); [ $hi -gt $KMAX ] && hi=$KMAX
  if grep -q "k=$k\.\." "$LEDGER" 2>/dev/null; then k=$((hi+1)); continue; fi
  python3 b1fast_scan.py "$k" "$hi" > "$OUT/.py_chunk_tmp.jsonl" 2> "$OUT/.py_chunk_tmp.err"
  rc=$?
  if [ $rc -ne 0 ]; then echo "CHUNK FAIL k=$k..$hi rc=$rc" >> "$LEDGER"; exit 1; fi
  cat "$OUT/.py_chunk_tmp.jsonl" >> "$SURV"
  sums=$(tail -1 "$OUT/.py_chunk_tmp.err")
  echo "$sums" >> "$LEDGER"
  k=$((hi+1))
done
echo "ALL CHUNKS DONE $(date -u +%FT%TZ)" >> "$LEDGER"
