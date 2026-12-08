#!/bin/bash
# driver.sh — (6,m,8) def-mode band sweep m=159..370, resume-safe (SKIP done widths).
set -u
cd /home/user/work6q8
OUT=band5
for M in $(seq 159 370); do
  if grep -q "\\\"m\\\":$M,\\\"q\\\":8,\\\"lex\\\":\\\"none\\\"" "$OUT/records.jsonl" 2>/dev/null; then echo "SKIP $M"; continue; fi
  O=$(bash lean6q8b.sh 6 "$M" 8 "$OUT")
  REC=$(printf '%s\n' "$O" | grep '^{' | tail -1)
  if [ -z "$REC" ]; then echo "NO_RECORD m=$M — stop"; break; fi
  R=$(printf '%s' "$REC" | python3 -c "import json,sys; r=json.load(sys.stdin); print(r['kissat']['result'],r['kissat']['conflicts'],r['kissat']['sec'])")
  echo "DONE m=$M $R"
  case "$R" in UNSAT*) ;; *) echo "NONUNSAT m=$M — stop"; break;; esac
done
echo "BATCH_END records=$(wc -l < $OUT/records.jsonl 2>/dev/null || echo 0)"