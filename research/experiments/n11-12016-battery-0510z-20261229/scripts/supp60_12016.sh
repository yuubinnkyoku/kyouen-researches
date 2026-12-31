#!/bin/bash
# supp60_12016.sh KID KEY LEGAL -- supplementary 60M third pair (A60/B60)
# for class-12016 keys whose A30/B30 @30M pair is also INDET runlimit:cap
# (the 408915 30M-third deep-trap pattern). measure_one_12016.sh automates
# only up to A30/B30 and still writes the KEY_DONE marker; this script
# appends the resolving 60M pair to third-$kid.txt in the exact per-key row
# format. Resume-safe via skip-grep on the per-key file. Consumed by
# build_verdict_12016.py as third-INDET-at-30M-escalated-60M-supp and
# audited by the audit_12016.py A60/B60 deep-trap branch. Advance-disclosed
# in the 0839z RECOVERY62 claim before any 408915 KEY_DONE publication.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
THIRD="$ROOT/scripts/third_impl.js"
kid="$1"; key="$2"; legal="$3"
lo="${key%%:*}"; hi="${key##*:}"
ts() { date -u +%H:%M:%SZ; }

sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

echo "SUPP60_START $kid $(ts)"
for tag in A60 B60; do
  if grep -q "^$kid,60000000,$tag,third," "$RAW/third-$kid.txt" 2>/dev/null; then
    echo "SUPP60 $kid $tag skip-already-present $(ts)"
    continue
  fi
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=60000000 --memo-power=22 \
    | sed "s/^/$kid,60000000,$tag,/" >> "$RAW/third-$kid.txt"
  echo "SUPP60 $kid $tag done $(ts)"
done
echo "SUPP60_END $kid $(ts)"
