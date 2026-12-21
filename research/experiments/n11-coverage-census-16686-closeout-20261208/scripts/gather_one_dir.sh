#!/usr/bin/env bash
# Per-directory append for the fresh census snapshot (same format as
# gather_snapshot_v2.sh; resumable via .gather-progress.txt).
set -u
ROOT=/home/user/knowledge/kyouen-research
HERE=/home/user/knowledge/kyouen-research/_coverage-census-20261208-0050z
SNAP="$HERE/input/raw-done-snapshot.txt"
PROG="$HERE/input/.gather-progress.txt"
for d in "$@"; do
  grep -qx "$d" "$PROG" && { echo "skip(done): $d"; continue; }
  if ls "$ROOT/$d"/r*.done >/dev/null 2>&1; then
    echo "### DIR $d" >> "$SNAP"
    (cd "$ROOT/$d" && tail -n +1 r*.done) >> "$SNAP" 2>/dev/null
    echo "$d" >> "$PROG"
    echo "gathered: $d ($(ls "$ROOT/$d"/r*.done 2>/dev/null | wc -l) files)"
  else
    echo "$d" >> "$PROG"
    echo "empty: $d"
  fi
done
