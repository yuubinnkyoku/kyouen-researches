#!/bin/bash
# third100-810161-supp.sh (2136z lane): supplementary third A100/B100 @100M for
# 810161, continuing the supp60 manual-addendum escalation pattern (947460 /
# 956122 precedents) after gate c1-c4 @60M resolved LOSS(2) node-exact
# (53,357,376) while third A60/B60 @60M stayed INDET runlimit:cap.
# No prior third100 precedent: disclosed as a manual supp addendum; the rows
# either upgrade the closure row to two-impl concordance (LOSS @100M) or add
# two disclosed INDET rows. WIN/LOSS adjudication remains the chain owner's
# exclusive right.
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
THIRD="$ROOT/scripts/third_impl.js"
kid=810161; lo=1161928703861723136; hi=68719476736; legal=108; CAP=100000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "THIRD100_810161_SUPP $(date -u +%H:%M:%SZ)"
for tag in A100 B100; do
  if grep -q "^$kid,$CAP,$tag,third," "$RAW/third-$kid.txt" 2>/dev/null; then
    echo "THIRD100 $kid $tag already-present skip"; continue
  fi
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$CAP --memo-power=22 \
    | sed "s/^/$kid,$CAP,$tag,/" >> "$RAW/third-$kid.txt"
  echo "THIRD100 $kid $tag done $(date -u +%H:%M:%SZ)"
done
echo "THIRD100_810161_SUPP_END $(date -u +%H:%M:%SZ)"
