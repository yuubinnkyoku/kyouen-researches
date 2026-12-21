#!/bin/sh
# fresh_run.sh — deterministic pipeline for the AG(2,16)/AG(2,32) odd
# complete-cap refutation (fast lane 2026-11-29). ~9 s total (Python only).
# Optional 4th implementation (C): place zig 0.13.0 at ./zig and rerun; the
# driver runs automatically when ./zig/zig exists.
set -e
cd "$(dirname "$0")"
mkdir -p out
python3 collect.py
python3 verifyB2.py out/witnesses.json
python3 cone_terminals.py
python3 coneG.py
python3 verifyC.py out/witnesses.json out/coneG_q16.json
if [ -x ./zig/zig ]; then
  ./zig/zig cc -O2 -o capverC capverC.c
  python3 capver_driver.py
else
  echo "capverC (4th impl, C) skipped: ./zig not present"
fi
echo "FRESH-RUN-OK"
