#!/bin/sh
# Deterministic regeneration of all outputs. Requires zig 0.13.0 (zig c++ -std=c++20 -O2) and python3.
# ZIG can be supplied via env var; otherwise a zig on PATH or next to the kit root is used.
set -e
KITROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [ -z "$ZIG" ]; then
  if command -v zig >/dev/null 2>&1; then ZIG=zig; fi
fi
if [ -z "$ZIG" ]; then
  for c in "$KITROOT/zig-linux-x86_64-0.13.0/zig" "$KITROOT/../zig-linux-x86_64-0.13.0/zig" "$HOME/zig/zig-linux-x86_64-0.13.0/zig"; do
    if [ -x "$c" ]; then ZIG="$c"; break; fi
  done
fi
if [ -z "$ZIG" ]; then echo "zig not found; set ZIG=/path/to/zig" >&2; exit 1; fi
cd "$KITROOT"
$ZIG c++ -std=c++20 -O2 -o scripts/dircover scripts/dircover.cc
mkdir -p out
./scripts/dircover enum 2 > out/out_enum_q4.json
./scripts/dircover enum 3 > out/out_enum_q8.json
./scripts/dircover greedy 4 40000 1 9 > out/out_greedy_q16.json
./scripts/dircover greedy 5 20000 1 15 > out/out_greedy_q32.json
./scripts/dircover greedy 6 3000 1 24 > out/out_greedy_q64.json
./scripts/dircover greedy 7 2000 1 38 > out/out_greedy_q128.json
./scripts/dircover greedy2 6 2000 1 24 > out/out_greedy2_q64.json
./scripts/dircover greedy2 7 800 1 37 > out/out_greedy2_q128.json
for e in 2 3 4 5 6 7; do ./scripts/dircover parabola $e > out/out_parabola_e$e.json; done
python3 scripts/verify_independent.py > out/verify_independent.log 2>&1
echo FRESH-RUN-OK
tail -1 out/verify_independent.log
