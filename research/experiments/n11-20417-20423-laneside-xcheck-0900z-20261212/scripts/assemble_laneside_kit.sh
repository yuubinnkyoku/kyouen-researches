#!/bin/bash
# assemble_laneside_kit.sh -- assemble the 20417/20423 laneside xcheck kit
# from the live lane output dirs (knowledge mount, read-only source).
# Usage: bash assemble_laneside_kit.sh /path/to/kit
set -euo pipefail

KIT="$1"
MOUNT="/home/user/knowledge/kyouen-research"
L17="$MOUNT/_n11-182nd-class20417-lane/output"
L23="$MOUNT/_n11-183rd-class20423-lane/output"

mkdir -p "$KIT/scripts" "$KIT/input" "$KIT/output"

# obligation + record-only rows per lane
ROWS_20417="6849 6851 6869 6876 6884 6894 6896"
ROWS_20423="6907 6909 6927 6936 6942 6951 6952"

copy_row() {
  local lane_dir="$1" lane="$2" row="$3"
  [ -f "$lane_dir/r${row}.done" ] || return 0   # not landed: skip
  for pp in 1 2 3 4; do
    cp "$lane_dir/r${row}.15000000.pp${pp}.out" "$KIT/input/" 2>/dev/null || true
    cp "$lane_dir/r${row}.15000000.pp${pp}.err" "$KIT/input/" 2>/dev/null || true
  done
  # escalated third caps (e.g. 30M) if present
  for t in "$lane_dir"/r${row}.third.A.* "$lane_dir"/r${row}.third.B.*; do
    [ -f "$t" ] && cp "$t" "$KIT/input/" || true
  done
  cp "$lane_dir/r${row}.done"          "$KIT/input/" 2>/dev/null || true
  cp "$lane_dir/r${row}.third.done"   "$KIT/input/" 2>/dev/null || true
}

for row in $ROWS_20417; do copy_row "$L17" 20417 "$row"; done
for row in $ROWS_20423; do copy_row "$L23" 20423 "$row"; done

# k18cal calibration raws, lane-prefixed to avoid collisions
for f in k18cal.gate.ok k18cal.pp1.err k18cal.pp1.out k18cal.pp2.err k18cal.pp2.out k18cal.third.txt; do
  [ -f "$L17/$f" ] && cp "$L17/$f" "$KIT/input/20417.$f"
  [ -f "$L23/$f" ] && cp "$L23/$f" "$KIT/input/20423.$f"
done

# verifier + this script
cp "$(dirname "$0")/verify_laneside.py"       "$KIT/scripts/"
cp "$(dirname "$0")/assemble_laneside_kit.sh" "$KIT/scripts/"

echo "assembled: $(find "$KIT" -type f | wc -l) files in $KIT"
