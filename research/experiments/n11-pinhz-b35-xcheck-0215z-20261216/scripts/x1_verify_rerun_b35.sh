#!/bin/sh
# X1 for the b35 xcheck kit (0215z session, 2026-12-16): third-party
# re-run of the published batch-35 verifier.
#
# Stages a fresh copy of the published kit
# research/experiments/n11-pinhorizon35-side-0145z-20261216 from:
#   - output/: the append-only measurement bank on the knowledge
#     mount (byte-equality with the published kit output established
#     by X0, git blob SHA per file)
#   - the 13 non-output kit files (scripts x2, input x9, README,
#     MANIFEST-sha256) shipped verbatim in evidence/b35kit/
#     (fetched from main this session; MANIFEST own sha256
#     653eea092a96fcbf86ac26638fc6602714c4b4fae59f17738b17141b10f13c84)
# then runs scripts/verify_pinhz35.py three times and requires:
#   - rc=0 and the PINHZ35_OK checks=242 BAD=0 line every time
#   - the three stdout captures byte-identical
#   - all three stderr captures empty
# The verifier's own S0 layer re-checks every staged file's sha256
# against the published MANIFEST, so a corrupted evidence copy
# cannot pass silently.
set -u
KITDIR=$(cd "$(dirname "$0")/.." && pwd)
BANK=/home/user/knowledge/kyouen-research/_n11-pinhorizon35-side-0145z-20261216-bank
STAGE=$(mktemp -d /tmp/x1b35.XXXXXX)
mkdir -p "$STAGE/output" "$STAGE/scripts" "$STAGE/input"
cp "$BANK"/* "$STAGE/output/"
cp "$KITDIR/evidence/b35kit/scripts/"* "$STAGE/scripts/"
cp "$KITDIR/evidence/b35kit/input/"* "$STAGE/input/"
cp "$KITDIR/evidence/b35kit/README.md" "$STAGE/"
cp "$KITDIR/evidence/b35kit/MANIFEST-sha256" "$STAGE/"
rc=0
for i in 1 2 3; do
  python3 "$STAGE/scripts/verify_pinhz35.py" "$STAGE" \
    > "$KITDIR/output/x1_rerun$i.log" 2> "$KITDIR/output/x1_rerun$i.err"
  this_rc=$?
  [ "$this_rc" -eq 0 ] || { echo "BAD run$i rc=$this_rc"; rc=1; }
  grep -q '^PINHZ35_OK checks=242 BAD=0$' "$KITDIR/output/x1_rerun$i.log" \
    || { echo "BAD run$i missing PINHZ35_OK line"; rc=1; }
  [ -s "$KITDIR/output/x1_rerun$i.err" ] \
    && { echo "BAD run$i stderr nonempty"; rc=1; }
done
cmp -s "$KITDIR/output/x1_rerun1.log" "$KITDIR/output/x1_rerun2.log" \
  || { echo "BAD run1/run2 stdout differ"; rc=1; }
cmp -s "$KITDIR/output/x1_rerun2.log" "$KITDIR/output/x1_rerun3.log" \
  || { echo "BAD run2/run3 stdout differ"; rc=1; }
rm -rf "$STAGE"
if [ "$rc" -eq 0 ]; then
  echo "X1RERUN35_OK runs=3 checks=242 BAD=0 stdout-byte-identical stderr-empty"
else
  echo "X1RERUN35_BAD"
fi
exit $rc
