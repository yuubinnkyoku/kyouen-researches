#!/bin/bash
# supp60-925556.sh (0330z lane): ad-hoc 925556 third supp60 A60/B60 @60M
# escalation per the deep-trap precedents: 408915 (12016 battery, ck39
# 7cf234c8), 323428 (9399), 810161 (26781 gate60), 956122 (34070).
# Third side only; the gate side runs separately (gate60-925556.sh).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
NODE="node"
THIRD="$ROOT/scripts/third_impl.js"
kid=925556; lo=1152921504606848004; hi=134250496; legal=105; CAP=60000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
echo "SUPP60_START $kid $(date -u +%H:%M:%SZ)"
run60() { # $1=tag
  if grep -q "^$kid,$CAP,$1,third," "$RAW/third-$kid.txt" 2>/dev/null; then
    echo "SUPP60 $kid $1 already-present skip"; return 0
  fi
  "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$CAP --memo-power=22 \
    | sed "s/^/$kid,$CAP,$1,/" >> "$RAW/third-$kid.txt"
  echo "SUPP60 $kid $1 done $(date -u +%H:%M:%SZ)"
}
run60 A60
run60 B60
echo "SUPP60_END $kid $(date -u +%H:%M:%SZ)"
