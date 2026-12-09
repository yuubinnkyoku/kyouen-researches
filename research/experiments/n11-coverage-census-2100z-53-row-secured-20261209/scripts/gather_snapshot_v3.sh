#!/usr/bin/env bash
#
# 2026-12-09 1730Z census edition: DIRS list extended +3 vs the 1445Z
# edition: _n11-186th-class9001-lane (ACTIVE driver, markers growing at
# gather time, disclosed), _n11-187th-class11426-lane and
# _n11-188th-class11779-lane (staged, no r*.done markers yet, listed for
# completeness). Parser scripts byte-identical (git blob SHA-1 verified
# vs repo publications f585362b/585e4b0b) to the 1445Z kit pins.
# Gather every lane-era raw done marker (rNNN.done / rNNN.third.done)
# into one sequential snapshot file.
#
# 2026-12-09 1445Z census edition: DIRS list extended +3 vs the 1230Z staging
# edition (which extended +2 vs 1130Z and was never gathered): adds
# _n11-r5966-third60m-battery-20261209, _n11-r5849-third60m-battery-20261209
# and _n11-r5853-third60m-battery-20261209 (all third-only batteries with
# no r*.done markers so far, listed for completeness). Takeover of the
# abandoned 12:16Z staging; parser scripts and inputs byte-identical
# (sha256-verified) to the published 1130Z kit pins.
#
# 2026-12-09 1230Z census edition: DIRS list extended +2 vs the 1130Z
# edition: _n11-r5965-third60m-battery-20261209 and
# _n11-r5840-third60m-battery-20261209 (both third-only batteries with
# no r*.done markers, listed for completeness like the other no-marker
# battery dirs). Script otherwise identical to the 1130Z-pinned gather
# v3 (sha256 c6c3b77f... before this DIRS extension).
#
# 2026-12-09 1130Z census edition: DIRS list extended +8 vs the 0800Z
# edition: _r5796-third60m-battery, _r5931-third60m-battery,
# _r5952-third60m-battery, _n11-r5950-indef100m-battery-20261209 (HAS
# csv-format r5950.done + r5950.third.done markers),
# _n11-r5961-indef100m-battery-20261209 (HAS csv-format r5961.done +
# r5961.third.done markers), _n11-r5964-third60m-battery-20261209,
# _n11-r1399-r1449-third60m-battery-20261209,
# _n11-r1449-third60m-battery-20261209 (the last four are third-only
# batteries with no r*.done markers so far, listed for completeness
# like the other no-marker battery dirs). Script otherwise identical
# to the 0800Z-pinned gather v3.
#
# 2026-12-08 v3 edition (1730Z census session): SAME output format and
# same DIRS list as the 1530Z/1730Z gather_snapshot_v2.sh, but each
# directory's section is written to a temp file and moved into place
# ATOMICALLY (per-directory .section files), and the final snapshot is
# assembled from the complete sections in one pass. This eliminates the
# torn-header incident class of the v2 editions (1140Z/1530Z/1730Z
# censuses: a timeout kill between the '### DIR' header append and the
# content append left orphaned duplicate headers with no content,
# requiring manual detection + removal + byte-identical re-verification).
# With v3, a kill can only leave (a) absent section files (re-gathered on
# resume) or (b) complete section files; the assembled snapshot is built
# only from complete sections. Resume: re-invoke; completed sections are
# skipped via the .section files themselves (the .gather-progress.txt of
# v2 is kept for lineage/debugging but is no longer the resume token).
#
#
# 2026-12-09 2100Z census edition (repo-side long-term-lane session):
# DIRS list = the 1845Z edition MINUS _n11-187th-class11426-lane/output
# and _n11-188th-class11779-lane/output (disclosed exclusion): the 11426
# lane driver launched 20:33:58Z (claim e61a5a7d) and its r*.done markers
# are growing at gather time; 11779 is staged unlaunched (queue order).
# Excluding both yields the clean post-9001 closeout state (LANE9001_DONE
# 20:03:35Z, verified 8ea185a6) that the 1810z drain-expectations stage-2
# row describes. All other DIRS entries and the v3 atomic-section
# mechanics are unchanged; parser scripts byte-identical (git blob SHA-1
# verified vs repo pins f585362b/585e4b0b).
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
