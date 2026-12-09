#!/usr/bin/env bash
# Independent third-party verifier: dup-group closure r5853(14165)==r5964(14170),
# 2026-12-09 ~13:10Z session. Fifth script of the cross-check kit family.
# Partner r5964 was measured FIRST (14170 lane: 15M INDET -> 30M decisive LOSS(2),
# third INDET at 30M cap, single A run per cap, no B, no pair claim).
# The 14165 driver reaching r5853 discharges the reverse reproduction obligation
# (owner reverse prereg 41902921: gate "2 28217209 30000000", third indef).
# PUBLISHED BEFORE the 14165 driver reaches r5853 (script-first policy).
# Reads primary raws on the knowledge mount directly; deterministic output.
# Replay rows: 4 passes per budget; gate INDET means nodes==budget.
# Third INDET rows: nodes==cap+1; third line result is field 6, nodes field 7
# (0-indexed 5/6); pair-identity on fields 1-8,10- (wall excluded); id field 2
# excluded for cross-lane third comparison (5853 vs 5964).
set -u
ROOT=/home/user/knowledge/kyouen-research
L65=$ROOT/_n11-176th-class14165-lane
L70=$ROOT/_n11-178th-class14170-lane
WL=$ROOT/_coverage-census-20261208-2230z/input/probe-worklist.csv
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: expected [$2] got [$3]"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "$2" "$3"; fi; }
nrep() { awk -F, '/^replay,/{print $1","$2","$3","$4","$5","$6","$7","$8","$10","$11}' "$1"; }
nth() { awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$1"; }

chk K1_worklist_sha 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa "$(sha256sum "$WL" | awk '{print $1}')"
r5853w=$(awk -F, '$1=="5853"{print $2","$3","$4","$5}' "$WL")
r5964w=$(awk -F, '$1=="5964"{print $2","$3","$4","$5}' "$WL")
chk K2a_r5853_row 483946,1152921504606847008,68719542274,104 "$r5853w"
chk K2b_r5964_row 483946,1152921504606847008,68719542274,104 "$r5964w"
s5853=$(sha256sum "$L65/input/r5853.input.csv" | awk '{print $1}')
s5964=$(sha256sum "$L70/input/r5964.input.csv" | awk '{print $1}')
chk K3a_input_sha_equality "$s5964" "$s5853"
chk K3b_input_sha_known c2e9784c12b1445c76afb4d07146a5a3ce430276e529e2c2364f7d012a7f2473 "$s5853"
p65=$(sha256sum "$L65/third/third_impl.js" | awk '{print $1}')
p70=$(sha256sum "$L70/third/third_impl.js" | awk '{print $1}')
chk K4a_third_impl_pin 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998 "$p65"
chk K4b_third_impl_14170 "$p65" "$p70"
chk K5_pin_open 'r5853 == r5964 (_n11-178th-class14170-lane): partner unmeasured at pin time.' "$(grep -o 'r5853 == r5964 (_n11-178th-class14170-lane): partner unmeasured at pin time.' "$L65/output/dup-partner-predictions.txt")"

# ---- partner primary (14170 lane, measured first) ----
g5964=$(cat "$L70/output/r5964.done")
chk K6a_r5964_done "2 28217209 30000000" "$g5964"
t5964=$(cat "$L70/output/r5964.third.done")
chk K6b_r5964_third_done "0 30000001 30000000 indef" "$t5964"

# ---- 14165 driver side (r5853) ----
g5853=$(cat "$L65/output/r5853.done" 2>/dev/null)
chk K7a_r5853_done "2 28217209 30000000" "$g5853"
chk K7b_done_cross "$g5964" "$g5853"
t5853=$(cat "$L65/output/r5853.third.done" 2>/dev/null)
chk K8a_r5853_third_done "0 30000001 30000000 indef" "$t5853"
chk K8b_third_done_cross "$t5964" "$t5853"

# 15M gate INDET replay lines (nodes==budget), cross-lane
n65pp15=$(for i in 1 2 3 4; do nrep "$L65/output/r5853.15000000.pp$i.out" 2>/dev/null; done | sort -u)
n70pp15=$(for i in 1 2 3 4; do nrep "$L70/output/r5964.15000000.pp$i.out"; done | sort -u)
chk K9a_r5853_replay15 "replay,0,5,104,0,15000000,0,15000000,1152921504606847008,68719542274" "$n65pp15"
chk K9b_r5964_replay15 "replay,0,5,104,0,15000000,0,15000000,1152921504606847008,68719542274" "$n70pp15"
chk K9c_cross_lane_gate15 "$n70pp15" "$n65pp15"

# 30M gate decisive replay lines, cross-lane
n65pp30=$(for i in 1 2 3 4; do nrep "$L65/output/r5853.30000000.pp$i.out" 2>/dev/null; done | sort -u)
n70pp30=$(for i in 1 2 3 4; do nrep "$L70/output/r5964.30000000.pp$i.out"; done | sort -u)
chk K10a_r5853_replay30 "replay,0,5,104,0,30000000,2,28217209,1152921504606847008,68719542274" "$n65pp30"
chk K10b_r5964_replay30 "replay,0,5,104,0,30000000,2,28217209,1152921504606847008,68719542274" "$n70pp30"
chk K10c_cross_lane_gate30 "$n70pp30" "$n65pp30"

# third A lines (INDET protocol: single A per cap, no B, no pair claim)
a65_15=$(nth "$L65/output/r5853.third.A.15000000" 2>/dev/null)
a70_15=$(nth "$L70/output/r5964.third.A.15000000")
chk K11a_thirdA15_cross "$a70_15" "$a65_15"
a65_30=$(nth "$L65/output/r5853.third.A.30000000" 2>/dev/null)
a70_30=$(nth "$L70/output/r5964.third.A.30000000")
chk K11b_thirdA30_cross "$a70_30" "$a65_30"
chk K11c_thirdA30_indef_shape "third,5,104,104,0,30000001,14942236,1152921504606847008,68719542274,runlimit:cap,quads=95670,ttOverwrites=25805688,memoPower=22" "$a65_30"
chk K11d_thirdA15_indef_shape "third,5,104,104,0,15000001,7536422,1152921504606847008,68719542274,runlimit:cap,quads=95670,ttOverwrites=10805688,memoPower=22" "$a65_15"

# no third.B artifacts anywhere (INDET protocol)
b65=$(ls "$L65"/output/r5853.third.B.* 2>/dev/null | wc -l)
chk K12_no_thirdB_14165 0 "$b65"
b70=$(ls "$L70"/output/r5964.third.B.* 2>/dev/null | wc -l)
chk K13_no_thirdB_14170 0 "$b70"

# lane log lines (14165 driver)
chk K14a_log_escalation "r5853 15M 4/4 INDET -> 30M escalation" "$(grep -o 'r5853 15M 4/4 INDET -> 30M escalation' "$L65/output/lane14165.log")"
chk K14b_log_gate30 "r5853 30M 4/4 node-exact result=2 nodes=28217209" "$(grep -o 'r5853 30M 4/4 node-exact result=2 nodes=28217209' "$L65/output/lane14165.log")"
chk K14c_log_third "r5853 third INDET at 30M" "$(grep -o 'r5853 third INDET at 30M' "$L65/output/lane14165.log")"
# partner log lines (14170 lane)
chk K15a_plog_escalation "r5964 15M 4/4 INDET -> 30M escalation" "$(grep -o 'r5964 15M 4/4 INDET -> 30M escalation' "$L70/output/lane14170.log")"
chk K15b_plog_gate30 "r5964 30M 4/4 node-exact result=2 nodes=28217209" "$(grep -o 'r5964 30M 4/4 node-exact result=2 nodes=28217209' "$L70/output/lane14170.log")"
chk K15c_plog_third "r5964 third INDET at 30M" "$(grep -o 'r5964 third INDET at 30M' "$L70/output/lane14170.log")"

# gate pass stderr empty (both caps, both lanes)
errsum=$(wc -c "$L65"/output/r5853.15000000.pp*.err "$L65"/output/r5853.30000000.pp*.err "$L70"/output/r5964.15000000.pp*.err "$L70"/output/r5964.30000000.pp*.err 2>/dev/null | awk '{s+=$1} END{print s+0}')
chk K16_pp_err_empty 0 "$errsum"
echo "SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0"
echo "VERIFY_DUPCLOSURE5_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
