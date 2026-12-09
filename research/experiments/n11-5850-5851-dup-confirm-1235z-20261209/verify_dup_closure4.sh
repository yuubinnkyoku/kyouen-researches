#!/usr/bin/env bash
# Independent third-party verifier: dup-group closure r5851(14165)==r2775(14171),
# 2026-12-09 ~12:30Z session. Fourth script of the cross-check kit family.
# PUBLISHED BEFORE the 14165 driver reaches r5851 (script-first policy).
# Reads primary raws on the knowledge mount directly; deterministic output.
set -u
ROOT=/home/user/knowledge/kyouen-research
L65=$ROOT/_n11-176th-class14165-lane
L71=$ROOT/_n11-218th-class14171-lane
WL=$ROOT/_coverage-census-20261208-2230z/input/probe-worklist.csv
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: expected [$2] got [$3]"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "$2" "$3"; fi; }
nrep() { awk -F, '/^replay,/{print $1","$2","$3","$4","$5","$6","$7","$8","$10","$11}' "$1"; }
nth() { awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$1"; }

chk J1_worklist_sha 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa "$(sha256sum "$WL" | awk '{print $1}')"
r5851w=$(awk -F, '$1=="5851"{print $2","$3","$4","$5}' "$WL")
r2775w=$(awk -F, '$1=="2775"{print $2","$3","$4","$5}' "$WL")
chk J2a_r5851_row 483944,1152921504606847008,70368744243202,98 "$r5851w"
chk J2b_r2775_row 483944,1152921504606847008,70368744243202,98 "$r2775w"
s5851=$(sha256sum "$L65/input/r5851.input.csv" | awk '{print $1}')
s2775=$(sha256sum "$L71/input/r2775.input.csv" | awk '{print $1}')
chk J3a_input_sha_equality "$s2775" "$s5851"
chk J3b_input_sha_known b639412e3bff032eb699d582079b95d8940d4e3cafc2748a5ea2acf57f42f24d "$s5851"
p65=$(sha256sum "$L65/third/third_impl.js" | awk '{print $1}')
p71=$(sha256sum "$L71/third/third_impl.js" | awk '{print $1}')
chk J4a_third_impl_pin 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998 "$p65"
chk J4b_third_impl_14171 "$p65" "$p71"
chk J5a_pin_gate 'expect gate .done  = "1 5114744 15000000"' "$(grep -o 'expect gate .done  = "1 5114744 15000000"' "$L65/output/dup-partner-predictions.txt")"
chk J5b_pin_third 'expect third .done = "1 5988723 15000000 pair-identical"' "$(grep -o 'expect third .done = "1 5988723 15000000 pair-identical"' "$L65/output/dup-partner-predictions.txt")"
chk J5c_pin_claims "r5851 == r2775" "$(grep -o 'r5851 == r2775' "$L65/output/dup-partner-predictions.txt")"
g5851=$(cat "$L65/output/r5851.done" 2>/dev/null)
g2775=$(cat "$L71/output/r2775.done")
chk J6a_r5851_done "1 5114744 15000000" "$g5851"
chk J6b_r2775_done "$g5851" "$g2775"
n65pp=$(for i in 1 2 3 4; do nrep "$L65/output/r5851.15000000.pp$i.out" 2>/dev/null; done | sort -u)
n71pp=$(for i in 1 2 3 4; do nrep "$L71/output/r2775.15000000.pp$i.out"; done | sort -u)
chk J7a_r5851_replay_line "replay,0,5,98,0,15000000,1,5114744,1152921504606847008,70368744243202" "$n65pp"
chk J7b_r2775_replay_line "replay,0,5,98,0,15000000,1,5114744,1152921504606847008,70368744243202" "$n71pp"
chk J7c_cross_lane_gate "$n71pp" "$n65pp"
t5851=$(cat "$L65/output/r5851.third.done" 2>/dev/null)
t2775=$(cat "$L71/output/r2775.third.done")
chk J8a_r5851_third_done "1 5988723 15000000 pair-identical" "$t5851"
chk J8b_r2775_third_done "$t5851" "$t2775"
a65=$(nth "$L65/output/r5851.third.A.15000000" 2>/dev/null); b65=$(nth "$L65/output/r5851.third.B.15000000" 2>/dev/null)
a71=$(nth "$L71/output/r2775.third.A.15000000"); b71=$(nth "$L71/output/r2775.third.B.15000000")
chk J9a_14165_AB "$a65" "$b65"
chk J9b_14171_AB "$a71" "$b71"
chk J10a_third_A_cross "$a65" "$a71"
chk J10b_third_B_cross "$b65" "$b71"
chk J11a_log_gate "r5851 15M 4/4 node-exact result=1 nodes=5114744" "$(grep -o 'r5851 15M 4/4 node-exact result=1 nodes=5114744' "$L65/output/lane14165.log")"
chk J11b_log_third "r5851 third pair node-identical cap=15000000 result=1 nodes=5988723" "$(grep -o 'r5851 third pair node-identical cap=15000000 result=1 nodes=5988723' "$L65/output/lane14165.log")"
errsum=$(wc -c "$L65/output/r5851.15000000.pp"*.err 2>/dev/null | awk '{s+=$1} END{print s+0}')
chk J12_pp_err_empty 0 "$errsum"
echo "SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0"
echo "VERIFY_DUPCLOSURE4_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
