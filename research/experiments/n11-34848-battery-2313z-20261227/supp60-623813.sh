#!/bin/bash
# supp60-623813.sh (1436z lane): ad-hoc 623813 supp60 escalation, third side
# only (the gate side already resolves at 30M: b1-b4 result=2 node-exact per
# the cold re-measure; only the third A/B + A30/B30 are INDET runlimit:cap at
# 30M). Same command shape as measure_one_34848.sh third_run with cap=60M,
# skip-grep on third-623813.txt so partial rows resume, not re-run.
# Precedent: supp60-409792-resume.sh (0500z lane, 11868) + third60_496101.sh
# (29762 closure) + 489047 (14425 46th-wave disclosure).
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
THIRD="$ROOT/scripts/third_impl.js"
kid=623813; lo=1153062242095202308; hi=85899345920; legal=114; CAP=60000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "SUPP60_623813 $(date -u +%H:%M:%SZ)"
for tag in A60 B60; do
  if grep -q "^$kid,$CAP,$tag,third," "$RAW/third-$kid.txt" 2>/dev/null; then
    echo "THIRD60 $kid $tag already-present skip"; continue
  fi
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$CAP --memo-power=22 \
    | sed "s/^/$kid,$CAP,$tag,/" >> "$RAW/third-$kid.txt"
  echo "THIRD60 $kid $tag done $(date -u +%H:%M:%SZ)"
done
echo "SUPP60_623813_END $(date -u +%H:%M:%SZ)"
