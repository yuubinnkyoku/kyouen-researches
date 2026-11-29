#!/bin/sh
# Fresh regeneration of all published artifacts of the prime-power complete-cap
# bounds kit. Deterministic: fixed seeds, no timestamps. zig 0.13.0 pinned.
# Runtime ~25-35 minutes (the five SA witness searches dominate; the q27 k12
# run alone is 600 restarts x 800k iters).
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd)
cd "$HERE"
ZIG=${ZIG:-zig}
[ -x "$ZIG" ] || ZIG=/home/user/tools/zig-linux-x86_64-0.13.0/zig
echo "FRESH-RUN-START"
$ZIG cc -O2 -o gfcap scripts/gfcap.c -lm && echo "BUILD-OK zig=$($ZIG version)"
{
  ./gfcap 5 2 "2,0,1" selftest
  ./gfcap 3 3 "1,2,0,1" selftest
  ./gfcap 2 5 "1,0,1,0,0,1" selftest
  ./gfcap 2 4 "1,1,0,0,1" selftest
  ./gfcap 13 1 "0,1" selftest
  ./gfcap 11 1 "0,1" selftest
  ./gfcap 7 1 "0,1" selftest
} > out/selftest.log 2>&1
echo "SELFTEST-DONE"
python3 scripts/make_outputs.py
echo "OUTPUTS-DONE"
python3 scripts/lemma_bounds_fieldfree.py 25,27,32 > out/lemma_bounds.json
echo "LEMMAS-DONE"
./gfcap 5 2 "2,0,1" sa 12 100 300000 9 3 8 1 50000 > out/final_q25_k12.log 2>&1
./gfcap 3 3 "1,2,0,1" sa 12 60 800000 26 3 8 1 50000 > out/final_q27_k12.log 2>&1
./gfcap 3 3 "1,2,0,1" sa 13 100 300000 10 3 8 1 50000 > out/final_q27_k13.log 2>&1
./gfcap 2 5 "1,0,1,0,0,1" sa 14 136 800000 12 3 8 1 50000 > out/final_q32_k14.log 2>&1
./gfcap 2 5 "1,0,1,0,0,1" sa 15 60 300000 9 3 8 1 50000 > out/final_q32_k15.log 2>&1
echo "SA-DONE"
grep -h AUDIT-FAIL out/final_*.log && { echo "AUDIT-FAIL present"; exit 1; } || true
python3 scripts/make_results.py
echo "FRESH-RUN-OK"
sha256sum out/*.json out/*.log scripts/* gfcap.c DECLARATION.md PROOF.md README.md 2>/dev/null | sort -k2
