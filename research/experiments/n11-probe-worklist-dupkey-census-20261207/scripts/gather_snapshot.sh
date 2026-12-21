#!/bin/bash
# gather_snapshot.sh -- snapshot the lane measurement records into this
# directory for local parsing (avoids network-mount random-access timeouts:
# the first census version opened ~9,000 raw transcript files over the
# knowledge mount and timed out; grep over globs is sequential and fast).
#
# Sources (all under /home/user/knowledge/kyouen-research/):
#   1. results-gate-<class>.csv from every lane that has been assembled
#      (assembler re-derivations, BAD=0 at publish time).
#   2. per-row .done / .third.done markers from lanes still in progress
#      (driver records: "verdict nodes cap" / "verdict nodes cap pair-identical").
#      NOTE: glob *.done already includes *.third.done (single pass, no
#      double-matching).
#
# Verdicts are NOT consumed; rows are adoption-pending scratch; 11x11 UNKNOWN.
set -u
BASE=/home/user/knowledge/kyouen-research
HERE="$(cd "$(dirname "$0")" && pwd)"

# --- assembled results CSVs ---
for lane in $BASE/_n11-*-lane; do
  cls=$(basename "$lane" | sed 's/.*class\([0-9]*\)-lane/\1/')
  csv="$lane/output/results-gate-$cls.csv"
  if [ -s "$csv" ]; then
    cp "$csv" "$HERE/csv-$cls.txt"
  fi
done

# --- in-progress lane done markers ---
for lane in $BASE/_n11-156th-class25835-lane \
            $BASE/_n11-160th-class30565-lane \
            $BASE/_n11-172nd-class5535-lane \
            $BASE/_n11-173rd-class6040-lane \
            $BASE/_n11-174th-class11641-lane \
            $BASE/_n11-199th-class14295-lane \
            $BASE/_n11-205th-class14338-lane \
            $BASE/_n11-208th-class16686-lane; do
  name=$(basename "$lane" | sed 's/_n11-//; s/-lane//')
  ( cd "$lane/output" && grep -H . *.done 2>/dev/null ) | sed "s|$lane/output/||" \
    > "$HERE/done-$name.txt"
done

echo "snapshot complete:"
ls "$HERE" | sed 's/^/  /'
