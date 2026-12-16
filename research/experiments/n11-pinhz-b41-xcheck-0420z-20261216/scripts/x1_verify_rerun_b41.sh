#!/usr/bin/env bash
# X1 for the b41 third-party xcheck (0329z-cont session, 2026-12-16).
# Independently stages the kit (bank output copy + the published
# kit's non-output files fetched from main and pinned in evidence/),
# then runs the published verifier 3x. Requires rc=0, empty stderr,
# and byte-identical verifier output across the 3 runs.
set -u
X="$(cd "$(dirname "$0")" && pwd)"
EV="$X/../evidence"
MOUNT=/home/user/knowledge/kyouen-research
WORK="${X1WORK:-/home/user/kwork/xck41-stage}"
rm -rf "$WORK"; mkdir -p "$WORK/b41/output"
cp "$MOUNT/_n11-pinhorizon41-indefesc-0350z-20261216-bank"/* "$WORK/b41/output/"
cp -r "$EV/b41kit/." "$WORK/b41/"

fail=0
for i in 1 2 3; do
  python3 "$WORK/b41/scripts/verify_pinhz41.py" \
    > "$WORK/b41.x1_rerun$i.log" 2> "$WORK/b41.x1_rerun$i.err"
  rc=$?
  if [ $rc -ne 0 ] || [ -s "$WORK/b41.x1_rerun$i.err" ]; then
    echo "BAD rerun$i rc=$rc stderr-nonempty"; fail=1
  fi
done
if ! cmp -s "$WORK/b41.x1_rerun1.log" "$WORK/b41.x1_rerun2.log" \
   || ! cmp -s "$WORK/b41.x1_rerun1.log" "$WORK/b41.x1_rerun3.log"; then
  echo "BAD rerun logs not byte-identical"; fail=1
fi
tail -1 "$WORK/b41.x1_rerun1.log"

echo
if [ $fail -ne 0 ]; then
  echo "X1RERUN41_BAD"
  exit 1
fi
echo "X1RERUN41_OK (3 runs, rc=0, stderr empty, byte-identical)"
