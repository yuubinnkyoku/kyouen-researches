#!/bin/bash
# run_sensitivity_1500z.sh -- reproduces the 1500z memo-power sensitivity
# measurement (third_impl only; the jsreplay gate replica hard-caps memo at
# 2^22 via Math.min(memo, 22) and cannot be sized up).
# Each run is a separate fresh process; memo-power in {21, 23} measured here;
# the pw22 baselines are the published lineage rows (see README).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
NODE="node"
THIRD="$ROOT/scripts/third_impl.js"
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
while read -r kid key legal cap; do
  [ -z "${kid:-}" ] && continue
  lo="${key%%:*}"; hi="${key##*:}"
  for pw in 21 23; do
    "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$cap --memo-power=$pw \
      | sed "s/^/$kid,pw$pw,/"
  done
done < "$ROOT/input/keys.txt"
