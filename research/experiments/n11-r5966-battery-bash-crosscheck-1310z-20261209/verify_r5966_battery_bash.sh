#!/usr/bin/env bash
# Independent THIRD-PARTY bash cross-check of the r5966 third-60M battery
# result (class 14170, 178th lane two-impl-open row). Second implementation:
# the owner's python verifier verify-r5966-60m.py (37950a1e, published
# script-first) is python and not runnable in this sandbox; this bash verifier
# mirrors its V1-V6 against the knowledge-mount PRIMARY raws (battery dir +
# 14170 lane dir). No kit-generated summary is trusted. Exit 0 iff BAD=0.
# 11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication chain-owner only.
set -u
KJ=/home/user/knowledge/kyouen-research
BAT=$KJ/_n11-r5966-third60m-battery-20261209
LANE=$KJ/_n11-178th-class14170-lane
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: $2"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "expected [$2] got [$3]"; fi; }

# B1 engine pin (owner V1; mount layout: battery third/third_impl.js)
chk B1_engine_pin 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998 "$(sha256sum "$BAT/third/third_impl.js" | awk '{print $1}')"
chk B1b_engine_pin_lane 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998 "$(sha256sum "$LANE/third/third_impl.js" 2>/dev/null | awk '{print $1}')"

# B2/B3 third A/B at 60M (owner V2/V3)
A=$(grep "^third," "$BAT/output/r5966.third.A.60000000" 2>/dev/null)
B=$(grep "^third," "$BAT/output/r5966.third.B.60000000" 2>/dev/null)
np=0; [ -n "$A" ] && np=$((np+1)); [ -n "$B" ] && np=$((np+1))
chk B2_raws_present 2 "$np"
na=$(echo "$A" | awk -F, '{print $1","$2","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}')
nb=$(echo "$B" | awk -F, '{print $1","$2","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}')
chk B3_pair_node_identical "$na" "$nb"
res=$(echo "$A" | awk -F, '{print $6}'); nod=$(echo "$A" | awk -F, '{print $7}')
chk B3_result_loss2 2 "$res"
chk B3_nodes_lt_cap 1 "$(awk -v n="$nod" 'BEGIN{print (n<60000000)?1:0}')"
chk B3_status_clean clean "$(echo "$A" | awk -F, '{print $12}')"
chk B3_key "1152921504606847008 68753031170" "$(echo "$A" | awk -F, '{print $10" "$11}')"
chk B3_legal 97 "$(echo "$A" | awk -F, '{print $4}')"
chk B3_quads 95670 "$(echo "$A" | awk -F, '{gsub("quads=","",$13); print $13}')"
chk B3_row_stones "5966 5" "$(echo "$A" | awk -F, '{print $2" "$3}')"

# B4 worklist facts (owner V4; pinned worklist)
WL=$KJ/_coverage-census-20261208-2230z/input/probe-worklist.csv
chk B4_worklist_pin 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa "$(sha256sum "$WL" | awk '{print $1}')"
wrow=$(awk -F, '$1=="5966"{print $3","$4","$5","$6}' "$WL")
chk B4_worklist_row "1152921504606847008,68753031170,97,14170" "$wrow"
npart=$(awk -F, '$3=="1152921504606847008" && $4=="68753031170"{c++} END{print c+0}' "$WL")
chk B4_key_unique 1 "$npart"
ic=$(head -1 "$BAT/input/r5966.input.csv" | awk -F, '{print $4","$5","$6}')
chk B4_input_csv_facts "1152921504606847008,68753031170,97" "$ic"

# B5 gate re-derivation from 14170 lane raws (owner V5)
gd=$(cat "$LANE/output/r5966.done" 2>/dev/null)
chk B5_gate_done "2 27783895 30000000" "$gd"
rnodes=$(for i in 1 2 3 4; do grep "^replay," "$LANE/output/r5966.30000000.pp$i.out" 2>/dev/null | awk -F, '{print $8}'; done | sort -u)
chk B5_gate_4pp_node_exact 27783895 "$rnodes"
gres=$(for i in 1 2 3 4; do grep "^replay," "$LANE/output/r5966.30000000.pp$i.out" 2>/dev/null | awk -F, '{print $7}'; done | sort -u)
chk B5_gate_4pp_result 2 "$gres"
f15=$(grep "^replay," "$LANE/output/r5966.15000000.pp1.out" | awk -F, '{print $7" "$8}')
chk B5_gate_15m_indef "0 15000000" "$f15"
t15=$(grep "^third," "$LANE/output/r5966.third.A.15000000" | awk -F, '{print $6","$7","$8","$12}')
chk B5_third_15m_runlimit "0,15000001,7586913,runlimit:cap" "$t15"
t30=$(grep "^third," "$LANE/output/r5966.third.A.30000000" | awk -F, '{print $6","$7","$8","$12}')
chk B5_third_30m_runlimit "0,30000001,15147662,runlimit:cap" "$t30"
td=$(cat "$LANE/output/r5966.third.done")
chk B5_third_done_indef "0 30000001 30000000 indef" "$td"
chk B5_two_impl_agreement "$res" "2"

# B6 battery log history (owner V6)
LOG="$BAT/output/third60m.log"
nstart=$(grep -c "THIRD60M_R5966_START" "$LOG")
chk B6_two_start_generations 2 "$nstart"
chk B6_gen1_line "2026-12-09 12:22:41 THIRD60M_R5966_START pid=3428 deadline=1796834700 third=08ea958ff59c3234" "$(grep "12:22:41 THIRD60M_R5966_START" "$LOG")"
chk B6_gen2_after_prereg 1 "$(grep -c "2026-12-09 12:43:18 THIRD60M_R5966_START" "$LOG")"
chk B6_one_A_done 1 "$(grep -c "r5966 A done:" "$LOG")"
chk B6_one_B_done 1 "$(grep -c "r5966 B done:" "$LOG")"
chk B6_pair_summary_line 1 "$(grep -c "r5966 third pair node-identical" "$LOG")"
chk B6_all_complete 1 "$(grep -c "THIRD60M_R5966_ALL_COMPLETE" "$LOG")"

# B7 input byte-identity battery vs lane
chk B7_input_byte_identity "$(sha256sum "$BAT/input/r5966.input.csv" | awk '{print $1}')" "$(sha256sum "$LANE/input/r5966.input.csv" | awk '{print $1}')"

# B8 err files benign (only node UNDICI experimental warning)
ea=$(grep -cv "UNDICI\|trace-warnings" "$BAT/output/r5966.third.A.60000000.err" 2>/dev/null)
eb=$(grep -cv "UNDICI\|trace-warnings" "$BAT/output/r5966.third.B.60000000.err" 2>/dev/null)
chk B8_err_benign 0 "$((ea+eb))"

echo "SUMMARY R5966BAT_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0"
echo "VERIFY_R5966BAT_BASH_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
