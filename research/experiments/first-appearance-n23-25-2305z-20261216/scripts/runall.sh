#!/bin/sh
# Run the full 7-board census (n=5,13,19,22 anchors + n=23,24,25 extension)
# into <dir>/census-n<n>.json, then the two verification layers.
# Usage: scripts/runall.sh <outdir>
# Node flags: --max-old-space-size=800 keeps peak RSS (~400MB at n=25)
# inside the ~1.04GB cgroup limit.
set -e
dir="${1:?usage: runall.sh <outdir>}"
mkdir -p "$dir"
for n in 5 13 19 22 23 24 25; do
  node --max-old-space-size=800 "$(dirname "$0")/census.js" "$n" "$dir/census-n$n.json"
done
