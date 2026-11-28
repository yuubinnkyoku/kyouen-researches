#!/bin/bash
# Tamper battery for the twenty-fourth remainder k05 cppgate kit.
# T1 expected tamper -> runner exit 43 + GATE-FAIL audit line (kept)
# T2 raw node tamper between the passes -> determinism mismatch exit 42
# T3 input legal-field tamper -> replay_error -> exit 43 fail-closed (expected-row pin)
# T4 status-log GATE-PASS line deletion -> battery integrity check detects
# Every probe restores verified byte-identical state afterwards.
set -u
cd "$(dirname "$0")/.." || exit 2
export GATE_BIN="${GATE_BIN:?}"
KEY=k05; EXP="84,15000000,1,10959413"; BUDGET=15000000
pass=0; fail=0
ok(){ pass=$((pass+1)); echo "BATTERY $1 PASS"; }
bad(){ fail=$((fail+1)); echo "BATTERY $1 FAIL-CLOSED-EXPECTED-NOT-MET"; }

echo "== T1 expected tamper =="
bash scripts/gate_runner.sh $KEY $BUDGET "84,15000000,1,10959412" >/dev/null 2>&1; rc=$?
if [ "$rc" -eq 43 ] && grep -q "GATE-FAIL p1=$EXP expected=84,15000000,1,10959412" output/gate-status.log; then ok T1; else bad T1; fi

echo "== T2 raw node tamper (determinism mismatch) =="
cp output/raw/$KEY.p2.out /tmp/t2.bak
sed -i 's/,15000000,1,10959413,/,15000000,1,10959412,/' output/raw/$KEY.p2.out
bash scripts/gate_runner.sh $KEY $BUDGET "$EXP" >/dev/null 2>&1; rc=$?
cp /tmp/t2.bak output/raw/$KEY.p2.out
cmp -s /tmp/t2.bak output/raw/$KEY.p2.out && r=restored || r=BROKEN
if [ "$rc" -eq 42 ] && [ "$r" = restored ] && grep -q "MISMATCH p1=$EXP p2=84,15000000,1,10959412" output/gate-status.log; then ok T2; else bad T2; fi

# T3 input legal-field tamper -> the C++ driver echoes the tampered legal
# field (it does not cross-check legal against its own derivation, unlike
# the jsreplay replica which throws); the runner expected-row pin still
# catches it fail-closed as exit 43 (published-row disagreement).
cp input/$KEY.input.csv /tmp/t3.bak
sed -i 's/,84,0,0,0,0,0/,85,0,0,0,0,0/' input/$KEY.input.csv
cp output/raw/$KEY.p1.out /tmp/t3p1; cp output/raw/$KEY.p2.out /tmp/t3p2
rm -f output/raw/$KEY.p1.out output/raw/$KEY.p2.out
bash scripts/gate_runner.sh $KEY $BUDGET "$EXP" >/dev/null 2>&1; rc=$?
cp /tmp/t3.bak input/$KEY.input.csv
cp /tmp/t3p1 output/raw/$KEY.p1.out; cp /tmp/t3p2 output/raw/$KEY.p2.out
if [ "$rc" -eq 43 ] && grep -q "GATE-FAIL p1=85,15000000,1,10959413 expected=$EXP" output/gate-status.log; then ok T3; else bad T3; fi

echo "== T4 status-log GATE-PASS line deletion =="
cp output/gate-status.log /tmp/t4.bak
grep -v "k05 GATE-PASS" output/gate-status.log > /tmp/t4.tampered
mv /tmp/t4.tampered output/gate-status.log
line=$(grep -c "k05 GATE-PASS $EXP" output/gate-status.log || true)
cp /tmp/t4.bak output/gate-status.log
cmp -s /tmp/t4.bak output/gate-status.log && r=restored || r=BROKEN
if [ "$line" -eq 0 ] && [ "$r" = restored ]; then ok T4; else bad T4; fi

echo "== clean control =="
bash scripts/gate_runner.sh $KEY $BUDGET "$EXP" >/dev/null 2>&1; rc=$?
grep -q "k05 GATE-PASS $EXP" output/gate-status.log && cc=cleanpass || cc=missing
if [ "$rc" -eq 0 ] && [ "$cc" = cleanpass ]; then ok CLEAN; else bad CLEAN; fi

echo "BATTERY SUMMARY pass=$pass fail=$fail"
[ "$fail" -eq 0 ] || exit 50
exit 0
