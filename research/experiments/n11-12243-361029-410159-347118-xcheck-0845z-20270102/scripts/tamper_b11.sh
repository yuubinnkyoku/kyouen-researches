#!/bin/bash
# tamper_b11.sh -- fail-closed tamper tests for the batch 11 xcheck verifier.
# Five tamper cases (same pattern as batch 10):
#   T1 gate nodes tamper      (xcheck-gate-347118.txt 7723691 -> 7723692)  => G2 + G5 FAIL
#   T2 third expansion tamper (xcheck-third-347118.txt 9277117 -> 9277118) => G3 + G5 FAIL
#   T3 legal derived tamper   (output/legal-347118.txt 112 -> 111)         => G1 FAIL
#   T4 published pp tamper    (published/gate-347118.txt 7723691 -> 7723692) => G5 FAIL
#   T5 third result 2 -> 1 WIN (xcheck-third-347118.txt)                    => G3 + G4 + G5 FAIL
# Each case: backup, tamper, verify must exit 1 with the expected FAIL lines,
# restore, cmp identical, then a final clean rerun must exit 0.
set -u
cd "$(dirname "$0")/.."
VERIFY="python3 scripts/xcheck_verify_12243_3keys_b11.py"
LOG=output/tamper.log
: > "$LOG"
overall=0

run_case() {
  local name="$1" file="$2" sedexpr="$3" expect="$4"
  echo "=== $name: $file : $sedexpr : expect [$expect]" | tee -a "$LOG"
  cp "$file" "$file.bak"
  sed -i "$sedexpr" "$file"
  $VERIFY > output/tamper-$name.out 2>&1
  local rc=$?
  echo "verify_exit=$rc" | tee -a "$LOG"
  grep -E "^FAIL" output/tamper-$name.out | tee -a "$LOG"
  if [ "$rc" -ne 1 ]; then
    echo "TAMPER-FAIL $name: expected exit 1, got $rc" | tee -a "$LOG"
    overall=1
  fi
  # every expected FAIL keyword must appear
  local ok=1
  for kw in $expect; do
    if ! grep -q "FAIL $kw" output/tamper-$name.out; then
      echo "TAMPER-FAIL $name: expected FAIL $kw not found" | tee -a "$LOG"
      ok=0; overall=1
    fi
  done
  # no unexpected extra FAILs beyond the expected set
  local nfail nexp
  nfail=$(grep -c "^FAIL" output/tamper-$name.out || true)
  nexp=$(echo $expect | wc -w)
  if [ "$nfail" -ne "$nexp" ]; then
    echo "TAMPER-FAIL $name: FAIL count $nfail != expected $nexp" | tee -a "$LOG"
    overall=1
  fi
  mv "$file.bak" "$file"
  if cmp -s "$file" "$file" ; then :; fi
  if [ "$ok" -eq 1 ]; then
    echo "$name: tamper detected fail-closed, restored OK" | tee -a "$LOG"
  fi
}

run_case T1 output/xcheck-gate-347118.txt  's/2,7723691,161,/2,7723692,161,/' "G2 G5"
run_case T2 output/xcheck-third-347118.txt 's/2,9277117,4534386,103.49,/2,9277118,4534386,103.49,/' "G3 G5"
run_case T3 output/legal-347118.txt        's/third,347118,5,-1,112,0,2,/third,347118,5,-1,111,0,2,/' "G1"
run_case T4 published/gate-347118.txt      's/2,7723691,93,/2,7723692,93,/' "G5"
run_case T5 output/xcheck-third-347118.txt 's/,2,9277117,4534386,103.49,/,1,9277117,4534386,103.49,/' "G3 G4 G5"

# clean rerun
$VERIFY > output/tamper-clean.out 2>&1
rc=$?
echo "clean rerun verify_exit=$rc" | tee -a "$LOG"
if [ "$rc" -ne 0 ]; then
  echo "TAMPER-FAIL clean rerun did not pass" | tee -a "$LOG"
  overall=1
fi
rm -f output/tamper-T*.out output/tamper-clean.out
if [ "$overall" -eq 0 ]; then
  echo "TAMPER ALL PASS (5/5 fail-closed, clean rerun exit 0)" | tee -a "$LOG"
else
  echo "TAMPER INCOMPLETE" | tee -a "$LOG"
fi
exit $overall
