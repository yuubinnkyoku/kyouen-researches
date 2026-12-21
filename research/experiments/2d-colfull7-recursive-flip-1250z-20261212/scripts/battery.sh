#!/bin/sh
# colfull7 validation battery (deterministic; run twice and diff for determinism)
# Usage: sh battery.sh <outdir>
set -e
OUT="${1:?outdir}"
mkdir -p "$OUT"
run() { # a b mode tag
  node colfull7.js "$1" "$2" 900 "$OUT/o_$4.json" "$3" > "$OUT/t_$4.txt" 2>/dev/null
  sed 's/ms=[0-9]*//' "$OUT/t_$4.txt"
}
# regression vs published colfull5/colfull6 values
run 3 6 noflip 3x6_noflip
run 3 6 sym    3x6_sym
run 3 6 sym7   3x6_sym7
run 5 10 noflip 5x10_noflip
run 5 10 sym    5x10_sym
run 5 10 sym7   5x10_sym7
run 5 11 noflip 5x11_noflip
run 5 11 sym    5x11_sym
run 5 11 sym7   5x11_sym7
# odd-b UNSAT savings + SAT preservation
run 5 9 sym    5x9_sym
run 5 9 sym7   5x9_sym7
run 3 5 sym    3x5_sym
run 3 5 sym7   3x5_sym7
run 3 7 sym    3x7_sym
run 3 7 sym7   3x7_sym7
run 3 9 sym    3x9_sym
run 3 9 sym7   3x9_sym7
run 3 11 sym   3x11_sym
run 3 11 sym7  3x11_sym7
echo "BATTERY_DONE"
