#!/usr/bin/env bash
# X1 for the b38/b39 third-party xcheck (0329z session, 2026-12-16).
# Independently stages each kit (bank output copy + the published
# kit's non-output files fetched from main and pinned in evidence/),
# then runs the published verifier 3x per kit. Requires rc=0, empty
# stderr, and byte-identical verifier output across the 3 runs.
set -u
X="$(cd "$(dirname "$0")" && pwd)"
EV="$X/../evidence"
MOUNT=/home/user/knowledge/kyouen-research
WORK="${X1WORK:-/home/user/kwork/xck-stage}"
rm -rf "$WORK"; mkdir -p "$WORK"

stage() { # tag bankdir
  local tag="$1" bank="$2"
  mkdir -p "$WORK/$tag/output"
  cp "$MOUNT/$bank"/* "$WORK/$tag/output/"
  cp -r "$EV/${tag}kit/." "$WORK/$tag/"
}

stage b38 _n11-pinhorizon38-crosscap-0322z-20261216-bank
stage b39 _n11-pinhorizon39-crosscap-0333z-20261216-bank

fail=0
for tag in b38 b39; do
  for i in 1 2 3; do
    python3 "$WORK/$tag/scripts/verify_pinhz${tag#b}.py" \
      > "$WORK/$tag.x1_rerun$i.log" 2> "$WORK/$tag.x1_rerun$i.err"
    rc=$?
    if [ $rc -ne 0 ] || [ -s "$WORK/$tag.x1_rerun$i.err" ]; then
      echo "BAD $tag rerun$i rc=$rc stderr-nonempty"; fail=1
    fi
  done
  if ! cmp -s "$WORK/$tag.x1_rerun1.log" "$WORK/$tag.x1_rerun2.log" \
     || ! cmp -s "$WORK/$tag.x1_rerun1.log" "$WORK/$tag.x1_rerun3.log"; then
    echo "BAD $tag rerun logs not byte-identical"; fail=1
  fi
  tail -1 "$WORK/$tag.x1_rerun1.log"
done

echo
if [ $fail -ne 0 ]; then
  echo "X1RERUN3839_BAD"
  exit 1
fi
echo "X1RERUN3839_OK (2 kits x 3 runs, rc=0, stderr empty, byte-identical)"
