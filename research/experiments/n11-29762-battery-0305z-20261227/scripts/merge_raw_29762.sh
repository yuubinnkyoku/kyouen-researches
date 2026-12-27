#!/bin/bash
# merge_raw_29762.sh -- concatenate the per-key gate/third raw files into the
# lane-canonical shared raw-gate-passes.txt / raw-third.txt, in the published
# keys-29762.txt priority order (deterministic; idempotent full rebuild).
# 1104z fix: three r0-era per-key files (gate/third/legal/done for
# 887500/887522/887574) were published without trailing newlines; a plain
# `cat` concatenation glued the last data row of one key onto the first
# row of the next (observed: 25 third rows instead of 28, build_verdict
# "missing third pair"). append_nl guarantees one newline between files
# without touching the published per-key raws (they stay blob-pinned).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
append_nl() { # $1=src $2=dest
  [ -f "$1" ] || return 0
  cat "$1" >> "$2"
  [ -s "$1" ] && [ -n "$(tail -c 1 "$1")" ] && printf '\n' >> "$2"
}
: > "$RAW/raw-gate-passes.txt"
: > "$RAW/raw-third.txt"
while read -r kid key legal_exp; do
  [ -z "${kid:-}" ] && continue
  append_nl "$RAW/gate-$kid.txt" "$RAW/raw-gate-passes.txt"
  append_nl "$RAW/third-$kid.txt" "$RAW/raw-third.txt"
done < "$ROOT/input/keys-29762.txt"
echo "merged: $(grep -c ',replay,' "$RAW/raw-gate-passes.txt") gate rows, $(grep -c ',third,' "$RAW/raw-third.txt") third rows"
