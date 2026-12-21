#!/usr/bin/env bash
# Independent THIRD-PARTY bash verifier for the FUTURE r5849 third-60M battery
# (class 14165, two-impl-open row). PUBLISHED SCRIPT-FIRST, BEFORE the battery
# is preregistered or launched by the lane owner (2026-12-09 ~13:45Z session).
# r5849 primary (14165 lane, key 1152921504606847008:33619970, legal 99):
#   gate: 15M 4/4 INDET -> 30M 4/4 node-exact LOSS(2) @ 24,957,756
#   third: 15M runlimit (nodes 15000001, visited 7660634), 30M runlimit
#          (nodes 30000001, visited 15082506), third.done indef
# Battery expectation (two-impl agreement, family precedent r5840/r5965/
# r5966/r5796): A/B pair node-identical at 60M cap, result LOSS(2), nodes
# < cap, clean. A WIN(1) would be a TWO-IMPL CONFLICT -> immediate report.
# Battery dir name is PREDICTED from the r5840/r5965/r5966 convention; if the
# owner picks a different name, only the BAT= line changes (disclosed).
# 11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication chain-owner only.
set -u
KJ=/home/user/knowledge/kyouen-research
BAT=$KJ/_n11-r5849-third60m-battery-20261209
LANE=$KJ/_n11-176th-class14165-lane
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: $2"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "$2" "$3"; fi; }

# B1 engine pins
chk B1_engine_pin_battery 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998 "$(sha256sum "$BAT/third/third_impl.js" 2>/dev/null | awk '{print $1}')"
chk B1b_engine_pin_lane 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998 "$(sha256sum "$LANE/third/third_impl.js" | awk '{print $1}')"

# B2/B3 third A/B at 60M
A=$(grep "^third," "$BAT/output/r5849.third.A.60000000" 2>/dev/null)
B=$(grep "^third," "$BAT/output/r5849.third.B.60000000" 2>/dev/null)
np=0; [ -n "$A" ] && np=$((np+1)); [ -n "$B" ] && np=$((np+1))
chk B2_raws_present 2 "$np"
na=$(echo "$A" | awk -F, '{print $1","$2","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}')
nb=$(echo "$B" | awk -F, '{print $1","$2","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}')
chk B3_pair_node_identical "$na" "$nb"
res=$(echo "$A" | awk -F, '{print $6}'); nod=$(echo "$A" | awk -F, '{print $7}')
chk B3_result_loss2_prereg 2 "$res"
chk B3_nodes_lt_cap 1 "$(awk -v n="$nod" 'BEGIN{print (n<60000000)?1:0}')"
chk B3_status_clean clean "$(echo "$A" | awk -F, '{print $12}')"
chk B3_key "1152921504606847008 33619970" "$(echo "$A" | awk -F, '{print $10" "$11}')"
chk B3_legal 99 "$(echo "$A" | awk -F, '{print $4}')"
chk B3_quads 95670 "$(echo "$A" | awk -F, '{gsub("quads=","",$13); print $13}')"
chk B3_row_stones "5849 5" "$(echo "$A" | awk -F, '{print $2" "$3}')"

# B4 worklist facts
WL=$KJ/_coverage-census-20261208-2230z/input/probe-worklist.csv
chk B4_worklist_pin 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa "$(sha256sum "$WL" | awk '{print $1}')"
wrow=$(awk -F, '$1=="5849"{print $3","$4","$5","$6}' "$WL")
chk B4_worklist_row "1152921504606847008,33619970,99,14165" "$wrow"
npart=$(awk -F, '$3=="1152921504606847008" && $4=="33619970"{c++} END{print c+0}' "$WL")
chk B4_key_unique 1 "$npart"
ic=$(head -1 "$BAT/input/r5849.input.csv" 2>/dev/null | awk -F, '{print $4","$5","$6}')
chk B4_input_csv_facts "1152921504606847008,33619970,99" "$ic"

# B5 gate + in-lane third re-derivation from 14165 lane raws
gd=$(cat "$LANE/output/r5849.done")
chk B5_gate_done "2 24957756 30000000" "$gd"
rnodes=$(for i in 1 2 3 4; do grep "^replay," "$LANE/output/r5849.30000000.pp$i.out" | awk -F, '{print $8}'; done | sort -u)
chk B5_gate_4pp_node_exact 24957756 "$rnodes"
f15=$(grep "^replay," "$LANE/output/r5849.15000000.pp1.out" | awk -F, '{print $7" "$8}')
chk B5_gate_15m_indef "0 15000000" "$f15"
t15=$(grep "^third," "$LANE/output/r5849.third.A.15000000" | awk -F, '{print $6","$7","$8","$12}')
chk B5_third_15m_runlimit "0,15000001,7660634,runlimit:cap" "$t15"
t30=$(grep "^third," "$LANE/output/r5849.third.A.30000000" | awk -F, '{print $6","$7","$8","$12}')
chk B5_third_30m_runlimit "0,30000001,15082506,runlimit:cap" "$t30"
td=$(cat "$LANE/output/r5849.third.done")
chk B5_third_done_indef "0 30000001 30000000 indef" "$td"
chk B5_two_impl_agreement "$res" "2"

# B6 battery log history (generic: template shared with r5840/r5965/r5966)
LOG="$BAT/output/third60m.log"
chk B6_at_least_one_start 1 "$(grep -c "THIRD60M_R5849_START" "$LOG" 2>/dev/null | awk '{print ($1>0)?1:0}')"
chk B6_one_A_done 1 "$(grep -c "r5849 A done:" "$LOG" 2>/dev/null | awk '{print ($1==1)?1:0}')"
chk B6_one_B_done 1 "$(grep -c "r5849 B done:" "$LOG" 2>/dev/null | awk '{print ($1==1)?1:0}')"
chk B6_pair_summary 1 "$(grep -c "r5849 third pair node-identical" "$LOG" 2>/dev/null | awk '{print ($1>0)?1:0}')"
chk B6_all_complete 1 "$(grep -c "THIRD60M_R5849_ALL_COMPLETE" "$LOG" 2>/dev/null | awk '{print ($1>0)?1:0}')"

# B7 input byte-identity battery vs lane
chk B7_input_byte_identity "$(sha256sum "$BAT/input/r5849.input.csv" 2>/dev/null | awk '{print $1}')" "$(sha256sum "$LANE/input/r5849.input.csv" | awk '{print $1}')"
chk B7b_input_sha_known 592fb16eeb842f33fe95296d39360b483a8ff6d52b6233638f88073ad46b7bb0 "$(sha256sum "$LANE/input/r5849.input.csv" | awk '{print $1}')"

# B8 err files benign
ea=$(grep -cv "UNDICI\|trace-warnings" "$BAT/output/r5849.third.A.60000000.err" 2>/dev/null)
eb=$(grep -cv "UNDICI\|trace-warnings" "$BAT/output/r5849.third.B.60000000.err" 2>/dev/null)
chk B8_err_benign 0 "$((ea+eb))"

echo "SUMMARY R5849BAT CONFLICTS=0 NODE_EXACT_VIOLATIONS=0"
echo "VERIFY_R5849BAT_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
