#!/usr/bin/env bash
# Gather every lane-era raw done marker (rNNN.done / rNNN.third.done)
# into one sequential snapshot file, in batches small enough to survive
# a slow knowledge mount (see README "Incidents": a single mount-wide
# pass twice hit the execution-environment timeout; the per-directory
# batching below is the fix - ~0.2s per file open on a busy mount).
#
# 2026-12-08 1730Z census edition: byte-identical logic to the pinned
# gather_snapshot_v2.sh of the 1530Z census kit; ONLY the DIRS list
# changed (+6 entries: the r3005 / r985 / r1009 indef-100M battery
# dirs (232nd / 235th kits, gate+third done markers), the r3006
# third-60M battery dir (233rd kit), the r1564 third-60M battery dir
# (234th kit) and the r1572 indef-100M battery dir (pre-registered
# 16:57Z, in flight at gather time) - all created after the 1530Z
# gather window. Third-only batteries carry no r*.done markers by
# design. Disclosed in the kit README.
#
# 2026-12-08 1530Z census edition (superseded): byte-identical logic to the pinned
# gather_snapshot_v2.sh of the 1140Z census kit; ONLY the DIRS list
# changed (2 new entries: the 14168 lane launched ~12:05Z and the
# r1538-r1560-r1827 third-60M battery output dir, both after the
# 1140Z gather window; the battery is third-only and carries no
# r*.done markers by design). Disclosed in the kit README.
#
# (superseded:) # 2026-12-08 1030Z census edition: byte-identical logic to the pinned
# gather_snapshot_v2.sh of the 0600Z census kit (9a53f5bf...); ONLY
# the DIRS list changed (7 new entries: the 15453/16008/1016/6203
# lanes + the 14171/15601/14161 lanes launched 06:38Z-06:59Z, after
# the 0600Z gather window). Disclosed in the kit README.
#
# Usage: from the kit root.  Output: input/raw-done-snapshot.txt
# (line format: "### DIR <lane>/output" headers, then for each file a
# "==> <filename> <==" header line followed by its content lines, as
# produced by `tail -n +1`).  Re-running skips directories already
# recorded in input/.gather-progress.txt, so an interrupted gather can
# be resumed by re-invoking this script.

set -u
ROOT=/home/user/knowledge/kyouen-research
HERE="$(cd "$(dirname "$0")/.." && pwd)"
SNAP="$HERE/input/raw-done-snapshot.txt"
PROG="$HERE/input/.gather-progress.txt"
touch "$SNAP" "$PROG"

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
"

for d in $DIRS; do
  grep -q "$d" "$PROG" && continue
  if ls "$ROOT/$d"/r*.done >/dev/null 2>&1; then
    echo "### DIR $d" >> "$SNAP"
    (cd "$ROOT/$d" && tail -n +1 r*.done) >> "$SNAP" 2>/dev/null
  fi
  echo "$d" >> "$PROG"
done
wc -l "$SNAP"
