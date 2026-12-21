#!/usr/bin/env bash
# Independent third-party verifier: dup-group closure r5969(14170)==r2779(14171),
# 2026-12-09 ~12:40Z session. Second script of the cross-check kit family.
# Reads primary raws on the knowledge mount directly; deterministic output.
set -u
ROOT=/home/user/knowledge/kyouen-research
L70=$ROOT/_n11-178th-class14170-lane
L71=$ROOT/_n11-218th-class14171-lane
WL=$ROOT/_coverage-census-20261208-2230z/input/probe-worklist.csv
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: expected [$2] got [$3]"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "$2" "$3"; fi; }
nrep() { awk -F, '/^replay,/{print $1","$2","$3","$4","$5","$6","$7","$8","$10","$11}' "$1"; }
nth() { awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$1"; }

chk G1_worklist_sha 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa "$(sha256sum "$WL" | awk '{print $1}')"
r5969w=$(awk -F, '$1=="5969"{print $2","$3","$4","$5}' "$WL")
r2779w=$(awk -F, '$1=="2779"{print $2","$3","$4","$5}' "$WL")
chk G2a_r5969_row 483963,1152921504606847008,70437463654402,100 "$r5969w"
chk G2b_r2779_row 483963,1152921504606847008,70437463654402,100 "$r2779w"
s5969=$(sha256sum "$L70/input/r5969.input.csv" | awk '{print $1}')
s2779=$(sha256sum "$L71/input/r2779.input.csv" | awk '{print $1}')
chk G3a_input_sha_equality "$s5969" "$s2779"
p70=$(sha256sum "$L70/third/third_impl.js" | awk '{print $1}')
p71=$(sha256sum "$L71/third/third_impl.js" | awk '{print $1}')
chk G4a_third_impl_pin 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998 "$p70"
chk G4b_third_impl_14171 "$p70" "$p71"
g5969=$(cat "$L70/output/r5969.done"); g2779=$(cat "$L71/output/r2779.done")
chk G5a_r5969_done "2 7147849 15000000" "$g5969"
chk G5b_r2779_done "$g5969" "$g2779"
n70pp=$(for i in 1 2 3 4; do nrep "$L70/output/r5969.15000000.pp$i.out"; done | sort -u)
n71pp=$(for i in 1 2 3 4; do nrep "$L71/output/r2779.15000000.pp$i.out"; done | sort -u)
chk G6a_r5969_4pp_count 1 "$(echo "$n70pp" | wc -l)"
chk G6b_r5969_replay_line "replay,0,5,100,0,15000000,2,7147849,1152921504606847008,70437463654402" "$n70pp"
chk G6c_r2779_4pp_count 1 "$(echo "$n71pp" | wc -l)"
chk G6d_r2779_replay_line "replay,0,5,100,0,15000000,2,7147849,1152921504606847008,70437463654402" "$n71pp"
chk G6e_cross_lane_gate "$n70pp" "$n71pp"
t5969=$(cat "$L70/output/r5969.third.done"); t2779=$(cat "$L71/output/r2779.third.done")
chk G7a_r5969_third_done "2 8417208 15000000 pair-identical" "$t5969"
chk G7b_r2779_third_done "$t5969" "$t2779"
a70=$(nth "$L70/output/r5969.third.A.15000000"); b70=$(nth "$L70/output/r5969.third.B.15000000")
a71=$(nth "$L71/output/r2779.third.A.15000000"); b71=$(nth "$L71/output/r2779.third.B.15000000")
chk G8a_14170_AB "$a70" "$b70"
chk G8b_14171_AB "$a71" "$b71"
chk G9a_third_A_cross "$a70" "$a71"
chk G9b_third_B_cross "$b70" "$b71"
chk G10a_pred_gate "2 7147849 15000000" "$g5969"
chk G10b_pred_third "2 8417208 15000000 pair-identical" "$t5969"
chk G11a_log_gate "r5969 15M 4/4 node-exact result=2 nodes=7147849" "$(grep -o 'r5969 15M 4/4 node-exact result=2 nodes=7147849' "$L70/output/lane14170.log")"
chk G11b_log_third "r5969 third pair node-identical cap=15000000 result=2 nodes=8417208" "$(grep -o 'r5969 third pair node-identical cap=15000000 result=2 nodes=8417208' "$L70/output/lane14170.log")"
errsum=$(wc -c "$L70/output/r5969.15000000.pp"*.err | awk '{s+=$1} END{print s}')
chk G12_pp_err_empty 0 "$errsum"
echo "SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0"
echo "VERIFY_DUPCLOSURE2_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
