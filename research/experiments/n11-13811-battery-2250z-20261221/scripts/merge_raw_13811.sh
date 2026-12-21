#!/bin/bash
# merge_raw_13811.sh -- concatenate the per-key gate/third raw files into the
# lane-canonical shared raw-gate-passes.txt / raw-third.txt, in the published
# keys-13811.txt priority order (deterministic; idempotent full rebuild).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
: > "$RAW/raw-gate-passes.txt"
: > "$RAW/raw-third.txt"
while read -r kid key legal_exp; do
  [ -z "${kid:-}" ] && continue
  [ -f "$RAW/gate-$kid.txt" ] && cat "$RAW/gate-$kid.txt" >> "$RAW/raw-gate-passes.txt"
  [ -f "$RAW/third-$kid.txt" ] && cat "$RAW/third-$kid.txt" >> "$RAW/raw-third.txt"
done < "$ROOT/input/keys-13811.txt"
echo "merged: $(grep -c ',replay,' "$RAW/raw-gate-passes.txt") gate rows, $(grep -c ',third,' "$RAW/raw-third.txt") third rows"
