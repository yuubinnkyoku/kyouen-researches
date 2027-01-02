#!/bin/bash
# cross-lane xcheck driver for 12243 keys 376975 + 387417 (resume-safe via skip-grep)
set -u
X="$(cd "$(dirname "$0")" && pwd)"
NODE=node
CAP=15000000
ts() { date -u +%H:%M:%SZ; }
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$X/scripts/jsreplay.js" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$X/scripts/third_impl.js" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

drive_kid() { # $1=kid $2=lo $3=hi $4=legal
  local kid="$1" lo="$2" hi="$3" legal="$4"
  echo "UNIT_START $kid $(ts)"
  if [ ! -f "$X/output/legal-$kid.txt" ]; then
    "$NODE" "$X/scripts/third_impl.js" --lo=$lo --hi=$hi --stones=5 --row=$kid --cap=1 --memo-power=22 > "$X/output/legal-$kid.txt"
  fi
  echo "LEGAL_DONE $kid $(ts)"
  local g
  for g in g1 g2 g3 g4; do
    if ! grep -q "^$kid,$CAP,$g,replay," "$X/output/xcheck-gate-$kid.txt" 2>/dev/null; then
      "$NODE" "$X/scripts/jsreplay.js" --exact-replay="$X/input/gate-$kid.csv" --exact-replay-budget=$CAP --only=5 --memo=22 | sed "s/^/$kid,$CAP,$g,/" >> "$X/output/xcheck-gate-$kid.txt"
      echo "GATE $kid $g done $(ts)"
    fi
  done
  local t
  for t in X Y; do
    if ! grep -q "^$kid,$CAP,$t,third," "$X/output/xcheck-third-$kid.txt" 2>/dev/null; then
      "$NODE" "$X/scripts/third_impl.js" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$CAP --memo-power=22 | sed "s/^/$kid,$CAP,$t,/" >> "$X/output/xcheck-third-$kid.txt"
      echo "THIRD $kid $t done $(ts)"
    fi
  done
  echo "UNIT_END $kid $(ts)"
}

if [ "${PARALLEL2:-1}" = "1" ]; then
  drive_kid 376975 1152921505680590848 34359738369 110 &
  p1=$!
  drive_kid 387417 1152921504607111168 34359738369 111 &
  p2=$!
  wait $p1 $p2
else
  drive_kid 376975 1152921505680590848 34359738369 110
  drive_kid 387417 1152921504607111168 34359738369 111
fi
echo "XCHECK_ALL_DONE $(ts)"
