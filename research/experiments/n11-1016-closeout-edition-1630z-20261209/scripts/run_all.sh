#!/usr/bin/env bash
# Runner for the 1016 closeout-edition logic tests (sandbox only).
# Builds the fixtures, prepares sed-re-pinned TEST COPIES of the published
# scripts, runs them, and saves every output under output/.
#
# Test copies differ from the published scripts ONLY by sed-substituting:
#   verify_closeout_1016_v2.sh : ROOT, the four engine/input pin sha256
#     constants (dummy fixture bytes), P9/P10 worklist-size expectations
#     (99 rows / 86 unique keys in the fixture vs 63,758 / 59,962 real).
#   verify_closeout_1016_v1_transcribed.sh (the published mid-lane edition,
#     git blob a91f22b1... verified byte-exact): the same five substitutions.
#   preverify_1016.py : KJ, WL_SHA (fixture worklist sha).
# The predictions pin (315ff084...), the addendum pin (0f95aadb...) and all
# S/T-block logic are byte-identical to the published scripts.
set -u
export LC_ALL=C
W=/home/user/work/1016v2
F=$W/fixtures
OUT=$W/output
mkdir -p "$OUT"
cd "$W"

# fixture shas for the sed re-pins
WL_E=$(sha256sum "$F/fixtureE/_n11-172nd-class1016-lane/input/probe-worklist.csv" | cut -d' ' -f1)
HB=$(sha256sum "$F/fixtureE/_n11-172nd-class1016-lane/bin/host_bin" | cut -d' ' -f1)
TI=$(sha256sum "$F/fixtureE/_n11-172nd-class1016-lane/third/third_impl.js" | cut -d' ' -f1)
K18=$(sha256sum "$F/fixtureE/_n11-172nd-class1016-lane/input/k18.input.csv" | cut -d' ' -f1)
echo "fixture pins: WL=$WL_E HB=$HB TI=$TI K18=$K18"

mk_bash_test() { # $1 src $2 dst
  sed -e "s|^ROOT=/home/user/knowledge/kyouen-research|ROOT=$F/$3|" \
      -e "s|36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb|$HB|" \
      -e "s|08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998|$TI|" \
      -e "s|202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa|$WL_E|" \
      -e "s|40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629|$K18|" \
      -e "s|chk \"P9.worklist-total-rows\" \"63758\"|chk \"P9.worklist-total-rows\" \"99\"|" \
      -e "s|chk \"P10.worklist-unique-keys\" \"59962\"|chk \"P10.worklist-unique-keys\" \"86\"|" \
      "$1" > "$2"
}

for FX in E G H; do
  ROOTNAME=fixture$FX
  # v2 (closeout edition) test copy + runs x2
  mk_bash_test verify_closeout_1016_v2.sh "$W/test_v2_$FX.sh" "$ROOTNAME"
  bash "$W/test_v2_$FX.sh" > "$OUT/fixture${FX}-v2-run1.txt" 2>&1; echo "v2 $FX run1 exit=$?"
  bash "$W/test_v2_$FX.sh" > "$OUT/fixture${FX}-v2-run2.txt" 2>&1; echo "v2 $FX run2 exit=$?"
  # preverify test copy + runs x2 (separate dir per run so snapshot/manifest land per-run)
  sed -e "s|^KJ = \"/home/user/knowledge/kyouen-research\"|KJ = \"$F/$ROOTNAME\"|" \
      -e "s|WL_SHA = \"202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa\"|WL_SHA = \"$WL_E\"|" \
      preverify_1016.py > "$W/test_preverify_$FX.py"
  mkdir -p "$W/preverify_run_${FX}_1" "$W/preverify_run_${FX}_2"
  cp "$W/test_preverify_$FX.py" "$W/preverify_run_${FX}_1/preverify_1016.py"
  cp "$W/test_preverify_$FX.py" "$W/preverify_run_${FX}_2/preverify_1016.py"
  ( cd "$W/preverify_run_${FX}_1" && python3 preverify_1016.py > "$OUT/fixture${FX}-preverify-run1.txt" 2>&1; echo "preverify $FX run1 exit=$?" )
  ( cd "$W/preverify_run_${FX}_2" && python3 preverify_1016.py > "$OUT/fixture${FX}-preverify-run2.txt" 2>&1; echo "preverify $FX run2 exit=$?" )
done

# v1 (published mid-lane edition, blob-verified) regression run on fixtureE:
# must reproduce exactly the 3 known BADs (S3.forward-pairs 12!=13,
# S3.map-exact, P7 whole-file fleet identity) -- the A/B regression proof
mk_bash_test verify_closeout_1016_v1_transcribed.sh "$W/test_v1_E.sh" fixtureE
bash "$W/test_v1_E.sh" > "$OUT/fixtureE-v1-midlane-run1.txt" 2>&1; echo "v1 E run1 exit=$?"
bash "$W/test_v1_E.sh" > "$OUT/fixtureE-v1-midlane-run2.txt" 2>&1; echo "v1 E run2 exit=$?"

echo "== summary of all runs =="
for f in "$OUT"/fixture*-run*.txt; do
  echo "$(basename "$f"): $(tail -1 "$f")"
done
