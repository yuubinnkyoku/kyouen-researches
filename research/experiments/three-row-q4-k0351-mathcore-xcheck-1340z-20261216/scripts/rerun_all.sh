#!/bin/bash
# X1: rerun all 7 audit modes 3x each in an independent container; compare vs published.
cd /home/user/work/k0351x
LOG=xcheck/rerun_all.log
echo "RERUN_START $(date -u +%FT%TZ) node=$(node --version) py=$(python3 --version 2>&1 | cut -d' ' -f2)" > $LOG
for run in 1 2 3; do
  D=xcheck/run$run
  mkdir -p $D
  node scripts/k0351_mathcore_audit.js selftest > $D/selftest.txt 2>$D/selftest.stderr
  node scripts/k0351_mathcore_audit.js witnesses input/witnesses.txt > $D/witnesses.jsonl 2>$D/witnesses.stderr
  node scripts/k0351_mathcore_audit.js completion 9 15 > $D/completion.jsonl 2>$D/completion.stderr
  node scripts/k0351_mathcore_audit.js sweep 4 8 > $D/sweep_4_8.jsonl 2>$D/sweep_4_8.stderr
  node scripts/k0351_mathcore_audit.js sweep 9 31 > $D/sweep_9_31.jsonl 2>$D/sweep_9_31.stderr
  node scripts/k0351_mathcore_audit.js cross 9 23 300 > $D/cross.log 2>$D/cross.stderr
  python3 scripts/witness_check_independent.py input/witnesses.txt > $D/py_witness.jsonl 2>$D/py_witness.stderr
  echo "run$run done $(date -u +%T)" >> $LOG
done
echo "RERUN_DONE $(date -u +%FT%TZ)" >> $LOG
