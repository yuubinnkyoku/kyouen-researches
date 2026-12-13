#!/usr/bin/env bash
#
# 2026-12-13 0830Z census edition (11th edition, plan-align): DIRS list
# = the 0415Z edition (84 entries) PLUS the six marker-carrying output
# dirs that appeared after the 0415Z gather:
# _n11-180th-class18683-lane/output (LANE18683_DONE, 180th kit),
# _n11-181st-class19299-lane/output (LANE19299_DONE 07:45Z 12-13,
# 181st kit c013749e + third-party xcheck c6077c07),
# _n11-182nd-class20417-lane/output (LANE20417_DONE 58/58, completion
# record 3451e4d4 08:17Z 12-13),
# _n11-183rd-class20423-lane/output (in flight, 0755z session owner,
# contributes only its completed rows),
# _n11-174th-class4137-lane/output (in flight, 0806z session owner,
# contributes only its completed rows),
# _n11-r6687-twoimpl60m-battery-20261212/output.
# In-flight lanes are read atomically per-directory (v3 section
# mechanics); only rows whose rNNNN.done markers exist at gather time
# are counted. Parser scripts byte-identical to the 0415Z kit copies.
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
_n11-174th-class4137-lane/output
_n11-180th-class18683-lane/output
_n11-181st-class19299-lane/output
_n11-182nd-class20417-lane/output
_n11-183rd-class20423-lane/output
_n11-r6687-twoimpl60m-battery-20261212/output
"""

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
