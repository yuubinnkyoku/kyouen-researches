#!/usr/bin/env bash
# Runner for the ranks 3-5 closeout-verifier logic tests (sandbox only).
# Builds the fixtures, prepares sed-re-pinned TEST COPIES of the published
# script, runs each class x2, and saves every output under output/.
#
# Test copies differ from the published script ONLY by sed-substituting:
#   ROOT, the four engine/input pin sha256 constants (dummy fixture bytes),
#   and the P9/P10 worklist-size expectations (94/90 rows/keys in the
#   E35/G35 fixtures vs 63,758/59,962 real; 93/89 in H35 after the partner
#   corruption). All S/T-block logic and the 12-row pinned table are
# byte-identical to the published script.
set -u
export LC_ALL=C
W=$(cd "$(dirname "$0")/.." && pwd)
F=$W/fixtures
OUT=$W/output
mkdir -p "$OUT"
cd "$W"

HB=$(sha256sum "$F/fixtureE35/_n11-217th-class9001-lane/bin/host_bin" | cut -d' ' -f1)
TI=$(sha256sum "$F/fixtureE35/_n11-217th-class9001-lane/third/third_impl.js" | cut -d' ' -f1)
K18=$(sha256sum "$F/fixtureE35/_n11-217th-class9001-lane/input/k18.input.csv" | cut -d' ' -f1)
echo "fixture fleet pins: HB=$HB TI=$TI K18=$K18"

mk_test() { # $1 fixture-name $2 dst
  local FX=$1 DST=$2 WL_E ROWS KEYS
  WL_E=$(sha256sum "$F/$FX"/_n11-*th-class*-lane/input/probe-worklist.csv | cut -d' ' -f1)
  ROWS=$(awk 'NR>1' "$F/$FX"/_n11-*th-class*-lane/input/probe-worklist.csv | wc -l | awk '{print $0+0}')
  KEYS=$(awk -F, 'NR>1{print $3":"$4}' "$F/$FX"/_n11-*th-class*-lane/input/probe-worklist.csv | sort -u | wc -l | awk '{print $0+0}')
  sed -e "s|^ROOT=/home/user/knowledge/kyouen-research|ROOT=$F/$FX|" \
      -e "s|36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb|$HB|" \
      -e "s|08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998|$TI|" \
      -e "s|202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa|$WL_E|" \
      -e "s|40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629|$K18|" \
      -e "s|chk \"P9.worklist-total-rows\" \"63758\"|chk \"P9.worklist-total-rows\" \"$ROWS\"|" \
      -e "s|chk \"P10.worklist-unique-keys\" \"59962\"|chk \"P10.worklist-unique-keys\" \"$KEYS\"|" \
      "$W/verify_closeout_ranks35.sh" > "$DST"
}

run_fixture() { # $1 fixture-name $2 class $3 expected-BAD
  local FX=$1 CLS=$2 EXP=$3
  mk_test "$FX" "$W/test_$FX.sh"
  bash "$W/test_$FX.sh" "$CLS" > "$OUT/$FX-run1.txt" 2>&1
  echo "$FX run1 exit=$?"
  bash "$W/test_$FX.sh" "$CLS" > "$OUT/$FX-run2.txt" 2>&1
  echo "$FX run2 exit=$?"
  if cmp -s "$OUT/$FX-run1.txt" "$OUT/$FX-run2.txt"; then
    echo "$FX runs byte-identical: yes"
  else
    echo "$FX runs byte-identical: NO (determinism failure)"
  fi
  local GOT
  GOT=$(grep -o 'BAD=[0-9]*' "$OUT/$FX-run1.txt" | tail -1)
  echo "$FX summary: $GOT (expected BAD=$EXP)"
}

run_fixture fixtureE35 9001 0
run_fixture fixtureG35 11426 0
run_fixture fixtureH35 11779 11

echo "== all summaries =="
for f in "$OUT"/fixture*-run1.txt; do
  echo "$(basename "$f"): $(tail -1 "$f")"
done
