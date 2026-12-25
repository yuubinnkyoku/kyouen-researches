#!/bin/bash
# supp60_369389.sh -- third-lane 60M supplement for class-10502 key 369389
# (INDET@30M in both lanes: gate b1-b4 budget-exhausted, third A/B/A30/B30
# runlimit:cap @14,684,954). Same pattern as the published 12146 368339 60M
# supplement (cf16d514): same pinned third_impl.js engine, cap=60000000,
# A60/B60 pair, rows appended to raw/third-369389.txt with a supp copy.
# Resume-safe via skip-grep on the per-tag rows.
set -u
ROOT="/home/user/kit10502/research/experiments/n11-10502-battery-1523z-20261223"
NODE=node
THIRD="$ROOT/scripts/third_impl.js"
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
mkdir -p "$ROOT/output/supp"
echo "SUPP60_369389_START $(ts)"
for tag in A60 B60; do
  if grep -q "^369389,60000000,$tag,third," "$ROOT/output/raw/third-369389.txt" 2>/dev/null; then
    echo "SUPP60_369389 $tag already-present $(ts)"
    continue
  fi
  "$NODE" "$THIRD" --lo=1152921504606847008 --hi=1116708274176 --stones=5 --legal=104 --row=369389 --cap=60000000 --memo-power=22 \
    | sed "s/^/369389,60000000,$tag,/" | tee -a "$ROOT/output/supp/third-369389-60m.txt" >> "$ROOT/output/raw/third-369389.txt"
  echo "SUPP60_369389 $tag done $(ts)"
done
echo "SUPP60_369389_END $(ts)"
