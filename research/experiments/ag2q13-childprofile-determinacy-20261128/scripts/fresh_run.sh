#!/bin/sh
# fresh_run.sh — post-declaration fresh double run + verify (fail-closed).
# Usage: ./fresh_run.sh <kitdir> <cone_keys13 binary>
set -e
KD="$1"; BIN="$2"
cd "$KD"
for pass in a b; do
  for q in 5 7 9 11 13; do
    "$BIN" $q 0,1,$q out/fresh${q}_${pass}.json 2>/dev/null
  done
done
for q in 5 7 9 11 13; do
  cmp out/fresh${q}_a.json out/fresh${q}_b.json
  cmp out/fresh${q}_a.json out/cq${q}.json
done
echo "V7 determinism: 2 consecutive runs byte-identical, and identical to scratch outputs"
python3 scripts/verify_keys13.py "$KD"
