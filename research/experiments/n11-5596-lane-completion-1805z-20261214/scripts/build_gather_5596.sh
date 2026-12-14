#!/bin/bash
# build_gather_5596.sh -- reconstruct the 5596 lane output dir into the published
# gather format: "==> <filename> <size>\n" + raw bytes, files in sorted order.
# Deterministic; adapted from the 20423 completion kit's build_gather.sh.
# The gather target must live OUTSIDE the lane output dir (self-inclusion hazard).
# Run AFTER LANE5596_DONE (but safe mid-progress for dry-runs).
set -u
LANE=/home/user/knowledge/kyouen-research/_n11-230th-class5596-lane
OUT="${1:?usage: build_gather_5596.sh <output-gather-path>}"
mkdir -p "$(dirname "$OUT")"
: > "$OUT"
n=0
for f in $(cd "$LANE/output" && ls -1 | sort); do
  [ -f "$LANE/output/$f" ] || continue
  sz=$(wc -c < "$LANE/output/$f")
  printf '==> %s %s\n' "$f" "$sz" >> "$OUT"
  cat "$LANE/output/$f" >> "$OUT"
  n=$((n+1))
done
echo "gathered $n files -> $OUT ($(wc -c < "$OUT") bytes)"
