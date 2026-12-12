#!/usr/bin/env bash
#
# 2026-12-12 0415Z census edition (post-drain official census, 10th
# edition): DIRS list = the 2100Z edition PLUS the two drain lane
# outputs that the 2100Z edition excluded by design:
# _n11-187th-class11426-lane/output (LANE11426_DONE 00:17:46Z 12-12,
# completion third-party census 1d6ca6df) and
# _n11-188th-class11779-lane/output (LANE11779_DONE 03:23:57Z 12-12,
# owner completion kit 182e16e4 + repo-only rerun 4629de1d + third-party
# final census audit c5788472). This yields the full post-drain state
# (the 1810z drain-expectations stage-4 row). Both lane dirs were
# verified byte-exact against the published gathers BEFORE the gather:
# 11426 sha256 8bcee31558d56fcbd... (760 files, 129,784 bytes), 11779
# sha256 ce769fc67aef7e05... (721 files, 223,995 bytes). Parser scripts
# byte-identical (git blob SHA-1 verified vs repo pins
# f585362b/585e4b0b). All other DIRS entries and the v3 atomic-section
# mechanics unchanged from the 2100Z edition.
#
# Usage: from the kit root.  Output: input/raw-done-snapshot.txt
set -u
ROOT=/home/user/knowledge/kyouen-research
HERE="$(cd "$(dirname "$0")/.." && pwd)"
SNAP="$HERE/input/raw-done-snapshot.txt"
PROG="$HERE/input/.gather-progress.txt"
SECDIR="$HERE/input/.sections"
DONEFILE="$HERE/input/.assembled"
mkdir -p "$SECDIR"
touch "$PROG"

DIRS="
_n11-120th-lane/output
_n11-143rd-gate-lane/output
_n11-150th-class31600-lane/output
_n11-153rd-class10968-lane/output
_n11-153rd-class16901-lane/output
_n11-153rd-class19749-lane/output
_n11-154th-class23482-lane/output
_n11-156th-class25835-lane/output
_n11-160th-class30565-lane/output
_n11-161st-class5690-lane/output
_n11-162nd-class34263-lane/output
_n11-163rd-class34948-lane/output
_n11-164th-class12857-lane/output
_n11-165th-class8956-lane/output
_n11-166th-class34912-lane/output
_n11-167th-class5160-lane/output
_n11-168th-class11490-lane/output
_n11-169th-class14743-lane/output
_n11-172nd-class5535-lane/output
_n11-173rd-class6040-lane/output
_n11-174th-class11641-lane/output
_n11-199th-class14295-lane/output
_n11-205th-class14338-lane/output
_n11-208th-class16686-lane/output
_n11-209th-class16513-lane/output
_n11-210th-class22637-lane/output
_n11-212th-class23960-lane/output
_n11-211th-r1690-indef100m-battery/output
_n11-188th-r1254-indef100m-battery/output
_n11-189th-r818r847-indef100m-battery/output
_n11-215th-class23966-lane/output
_n11-216th-class5746-lane/output
_n11-217th-class34197-lane/output
_n11-219th-r2023-indef100m-battery/output
_n11-221st-r989-r2026-third60m-battery/output
_n11-222nd-r1816-indef100m-battery/output
_n11-r1399-third60m-battery/output
_n11-r1764-indef100m-battery/output
_n11-170th-class15453-lane/output
_n11-171st-class16008-lane/output
_n11-172nd-class1016-lane/output
_n11-173rd-class6203-lane/output
_n11-218th-class14171-lane/output
_n11-219th-class15601-lane/output
_n11-220th-class14161-lane/output
_n11-176th-class14165-lane/output
_n11-177th-class14168-lane/output
_n11-r1538-r1560-r1827-third60m-battery/output
_n11-r3005-indef100m-battery-20261208/output
_n11-r985-indef100m-battery-20261208/output
_n11-r1009-indef100m-battery-20261208/output
_n11-r3006-third60m-battery-20261208/output
_n11-r1564-third60m-battery/output
_n11-r1572-indef100m-battery/output
_n11-178th-class14170-lane/output
_n11-179th-class8583-lane/output
_n11-r2795-indef100m-battery-20261208/output
_n11-r2802-indef100m-battery-20261208/output
_n11-r3024-indef100m-battery-20261208/output
_n11-r5919-third60m-battery-20261208/output
_n11-r5931-third60m-battery-20261208/output
_n11-r1019-indef100m-battery-20261208/output
_n11-236th-r1016-third60m-battery/output
_n11-r2809-indef100m-battery-20261209/output
_n11-r2770-indef100m-battery-20261209/output
_n11-r3029-third60m-battery-20261209/output
_n11-246th-r5919-r5931-battery-replication/output
_r2773-third60m-battery/output
_r5796-third60m-battery/output
_r5931-third60m-battery/output
_r5952-third60m-battery/output
_n11-r5950-indef100m-battery-20261209/output
_n11-r5961-indef100m-battery-20261209/output
_n11-r5964-third60m-battery-20261209/output
_n11-r1399-r1449-third60m-battery-20261209/output
_n11-r1449-third60m-battery-20261209/output
_n11-r5965-third60m-battery-20261209/output
_n11-r5840-third60m-battery-20261209/output
_n11-r5966-third60m-battery-20261209/output
_n11-r5849-third60m-battery-20261209/output
_n11-r5853-third60m-battery-20261209/output
_n11-186th-class9001-lane/output
_n11-187th-class11426-lane/output
_n11-188th-class11779-lane/output
"

secname() { echo "$1" | tr '/' '_'; }

for d in $DIRS; do
  sec="$SECDIR/$(secname "$d").section"
  [ -f "$sec" ] && { echo "$d" >> "$PROG"; continue; }
  if ls "$ROOT/$d"/r*.done >/dev/null 2>&1; then
    tmp="$SECDIR/$(secname "$d").tmp.$$"
    { echo "### DIR $d"; (cd "$ROOT/$d" && tail -n +1 r*.done); } > "$tmp" \
      && mv "$tmp" "$sec"
  fi
  echo "$d" >> "$PROG"
done

# assemble from complete sections only (idempotent; marker guards re-run)
ndirs=$(printf '%s\n' $DIRS | grep -c .)
if [ ! -f "$DONEFILE" ]; then
  tmp="$SNAP.tmp.$$"
  : > "$tmp"
  for d in $DIRS; do
    sec="$SECDIR/$(secname "$d").section"
    [ -f "$sec" ] && cat "$sec" >> "$tmp"
  done
  mv "$tmp" "$SNAP"
  : > "$DONEFILE"
fi
wc -l "$SNAP"
