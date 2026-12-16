#!/bin/sh
# X6: independent regeneration of the disclosed-lost r61005 pp2 raw with the
# pinned fleet binary, exact pass command from the published b34 driver
# (measure_pinhz34.sh lines 68-70). The knowledge mount is noexec: the driver
# itself copies host_bin to a work dir before executing; we do the same.
set -e
SRC=/home/user/knowledge/kyouen-research/_n11-230th-class5596-lane/bin/host_bin
WORK=$(mktemp -d)
cp "$SRC" "$WORK/host_bin"; chmod +x "$WORK/host_bin"
sha256sum "$WORK/host_bin"   # must be 36542394eb3f7ab0...b7fb
KIT_INPUT=<path-to>/input/r61005.input.csv   # from the published b34 kit
nice -n 19 "$WORK/host_bin" --n=11 --memo=22 --only=5 --exact-order=count \
  --exact-replay="$KIT_INPUT" --exact-replay-budget=15000000 \
  > r61005.15000000.pp2.out 2> r61005.15000000.pp2.err
