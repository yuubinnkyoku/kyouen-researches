#!/bin/sh
# X1 for the b36 cross-cap xcheck kit (0311z session, 2026-12-16):
# third-party re-run of the published b36 verifier.
#
# Stages a fresh copy of the published kit
# research/experiments/n11-pinhorizon36-crosscap-0250z-20261216 from:
#   - output/: the append-only measurement bank on the knowledge
#     mount (byte-equality with the published kit output established
#     by X0, git blob SHA per file against the fresh GitHub API
#     listing recorded in evidence/main-output-listing.txt)
#   - the 10 non-output kit files (scripts x2, input x6, README,
#     MANIFEST-sha256) shipped verbatim in evidence/36kit/
#     (fetched from main this session, git blob SHA verified
#     against the GitHub listings at fetch time)
# then runs scripts/verify_pinhz36.py three times and requires:
#   - rc=0 and the PINHZ36_OK checks=107 BAD=0 line every time
#   - the three stdout captures byte-identical
#   - all three stderr captures empty
# The verifier re-reads the partner lane raws and the pinned worklist
# from the knowledge mount independently, and re-hashes the driver
# against its published sha256 pin, so a corrupted evidence copy
# cannot pass silently.
set -u
KITDIR=$(cd "$(dirname "$0")/.." && pwd)
BANK=/home/user/knowledge/kyouen-research/_n11-pinhorizon36-crosscap-0250z-20261216-bank
STAGE=$(mktemp -d /tmp/x1b36.XXXXXX)
mkdir -p "$STAGE/output" "$STAGE/scripts" "$STAGE/input"
cp "$BANK"/* "$STAGE/output/"
cp "$KITDIR/evidence/36kit/scripts/"* "$STAGE/scripts/"
cp "$KITDIR/evidence/36kit/input/"* "$STAGE/input/"
cp "$KITDIR/evidence/36kit/README.md" "$STAGE/"
cp "$KITDIR/evidence/36kit/MANIFEST-sha256" "$STAGE/"
rc=0
for i in 1 2 3; do
  python3 "$STAGE/scripts/verify_pinhz36.py" \
    > "$KITDIR/output/x1_rerun$i.log" 2> "$KITDIR/output/x1_rerun$i.err"
  this_rc=$?
  [ "$this_rc" -eq 0 ] || { echo "BAD run$i rc=$this_rc"; rc=1; }
  grep -q '^PINHZ36_OK checks=107 BAD=0$' "$KITDIR/output/x1_rerun$i.log" \
    || { echo "BAD run$i missing PINHZ36_OK line"; rc=1; }
  [ -s "$KITDIR/output/x1_rerun$i.err" ] \
    && { echo "BAD run$i stderr nonempty"; rc=1; }
done
cmp -s "$KITDIR/output/x1_rerun1.log" "$KITDIR/output/x1_rerun2.log" \
  || { echo "BAD run1/run2 stdout differ"; rc=1; }
cmp -s "$KITDIR/output/x1_rerun2.log" "$KITDIR/output/x1_rerun3.log" \
  || { echo "BAD run2/run3 stdout differ"; rc=1; }
rm -rf "$STAGE"
if [ "$rc" -eq 0 ]; then
  echo "X1RERUN36_OK runs=3 checks=107 BAD=0 stdout-byte-identical stderr-empty"
else
  echo "X1RERUN36_BAD"
fi
exit $rc
