#!/usr/bin/env bash
# mutation_battery.sh â inject 4 single-line mutations into sqm_census.js, run each
# on a reduced domain, and require EVERY mutation to be KILLED (anchor failure,
# cross-check failure, consistency violation, or crash). A surviving mutation
# means the battery is too weak.
set -u
cd "$(dirname "$0")/.."
DOM="QMIN=1 QMAX=32 MMAX=1200 DEEP_MMAX=1200 DEEP_Q0="
SRC=scripts/sqm_census.js
pass=0; fail=0

run_mut () {
  local name="$1" sedexpr="$2"
  local dir="outputs-mut-$name"
  sed "$sedexpr" $SRC > scripts/.mut_tmp.js
  env $DOM OUTDIR=$dir node scripts/.mut_tmp.js > "$dir.out" 2>&1
  echo "--- $name ---"
  # KILL criteria: any anchor check false/missing, xcheck mismatch that should
  # match, sqMinBelowFirst non-empty, or a crash (non-JSON / exception).
  if grep -q "ptsMatch\": false\|bestEqualsFirst\": false\|winnerFound\": false\|\"size\": false\|\"ncut5\": false" "$dir.out"; then
    echo "KILLED (anchor mismatch)"; pass=$((pass+1))
  elif grep -q "sqMinBelowFirst" "$dir.out" && [ "$(grep -A3 'sqMinBelowFirst' "$dir.out" | grep -c 'q0')" -gt 0 ]; then
    echo "KILLED (sqMin < first violation)"; pass=$((pass+1))
  elif ! grep -q '"elapsedMs"' "$dir.out"; then
    echo "KILLED (crash / assert fired)"; pass=$((pass+1))
  else
    echo "SURVIVED â BATTERY TOO WEAK"; fail=$((fail+1))
  fi
}

# baseline (unmutated) must PASS on the same domain
env $DOM OUTDIR=outputs-mut-base node $SRC > outputs-mut-base.out 2>&1
if grep -q "ptsMatch\": false\|bestEqualsFirst\": false\|winnerFound\": false" outputs-mut-base.out; then
  echo "BASELINE FAILED â abort"; exit 2
fi
echo "--- baseline: anchors pass on reduced domain ---"

run_mut m1_primfilter 's/if (g3 !== 1) { rec.nonPrim++; continue; }/rec.nonPrim++;/'
run_mut m2_offbyone 's/const ncut5 = span + 1;/const ncut5 = span + 2;/'
run_mut m3_jsnegmod 's/const k = modq(z\[0\], q0) \* q0 + modq(z\[1\], q0);/const k = (z[0] % q0) * q0 + (z[1] % q0);/'
run_mut m4_halfreps  's/for (let c = 0; c <= 2 \* e; c++) {/for (let c = 0; c <= e; c++) {/'

rm -f scripts/.mut_tmp.js
echo "mutation battery: killed=$pass survived=$fail"
[ "$fail" -eq 0 ] || exit 1
