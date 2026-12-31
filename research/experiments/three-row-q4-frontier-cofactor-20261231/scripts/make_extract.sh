#!/bin/bash
# make_extract.sh — extract a compact, reviewable excerpt of an engine output file.
# Keeps every header/RESULT/STATS/GROUP line, the first N HIT lines, and appends the
# total HIT count plus the sha256 of the FULL file so the excerpt is anchored to it.
# Usage: bash make_extract.sh <output-file> [N-first-hits]
set -euo pipefail
f="$1"
n="${2:-20}"
echo "# EXCERPT of $(basename "$f") (full file sha256 below)"
grep '^#\|^GROUP\|^RESULT\|^STATS' "$f" || true
echo "# --- first $n HIT lines ---"
grep '^HIT' "$f" | head -n "$n" || true
echo "# --- HIT line count ---"
grep -c '^HIT' "$f" || true
echo "# --- full file ---"
sha256sum "$f"