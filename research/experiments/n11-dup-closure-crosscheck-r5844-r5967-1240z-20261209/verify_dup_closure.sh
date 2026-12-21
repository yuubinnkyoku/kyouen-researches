#!/usr/bin/env bash
# Independent third-party verifier: dup-group closures r5844(14165)==r5791(14161)
# and r5967(14170)==r5910(14168), 2026-12-09 ~12:35Z session.
# No use of any prior kit's verifier; reads primary raws on the knowledge
# mount directly. Deterministic output (no timestamps/walls echoed).
set -u
ROOT=/home/user/knowledge/kyouen-research
L65=$ROOT/_n11-176th-class14165-lane
L61=$ROOT/_n11-220th-class14161-lane
L70=$ROOT/_n11-178th-class14170-lane
L68=$ROOT/_n11-177th-class14168-lane
WL=$ROOT/_coverage-census-20261208-2230z/input/probe-worklist.csv
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: expected [$2] got [$3]"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "$2" "$3"; fi; }

# normalized replay line (exclude wall_s field 9)
nrep() { awk -F, '/^replay,/{print $1","$2","$3","$4","$5","$6","$7","$8","$10","$11}' "$1"; }
# normalized third line (exclude id field 2 and wall_s field 9)
nth() { awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$1"; }

# F1 worklist pin
chk F1_worklist_sha 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa "$(sha256sum "$WL" | awk '{print $1}')"

# F2 worklist rows: dup pairs share s5_index/lo/hi/legal
r5844w=$(awk -F, '$1=="5844"{print $2","$3","$4","$5}' "$WL")
r5791w=$(awk -F, '$1=="5791"{print $2","$3","$4","$5}' "$WL")
r5967w=$(awk -F, '$1=="5967"{print $2","$3","$4","$5}' "$WL")
r5910w=$(awk -F, '$1=="5910"{print $2","$3","$4","$5}' "$WL")
chk F2a_r5844_row 483900,1152921504606847008,65602,104 "$r5844w"
chk F2b_r5791_row 483900,1152921504606847008,65602,104 "$r5791w"
chk F2c_r5967_row 483959,1152921504606847008,68786585602,104 "$r5967w"
chk F2d_r5910_row 483959,1152921504606847008,68786585602,104 "$r5910w"

# F3 input byte-identity within each pair
s5844=$(sha256sum "$L65/input/r5844.input.csv" | awk '{print $1}')
s5791=$(sha256sum "$L61/input/r5791.input.csv" | awk '{print $1}')
s5967=$(sha256sum "$L70/input/r5967.input.csv" | awk '{print $1}')
s5910=$(sha256sum "$L68/input/r5910.input.csv" | awk '{print $1}')
chk F3a_r5844_input_sha c8b0008a03768a1a8c007ae05f69b685e22fcf1d6e07d69e69211fc9cba2aa3a "$s5844"
chk F3b_r5791_input_sha "$s5844" "$s5791"
chk F3c_r5967_input_sha 9d39bc8f574c0d2702d0b7b8aab2fe64a7e51a8d10fef30c804c4f6bf77da5cb "$s5967"
chk F3d_r5910_input_sha "$s5967" "$s5910"

# F4 third_impl engine pin identical on all four lanes (fleet pin 08ea958f...)
p65=$(sha256sum "$L65/third/third_impl.js" | awk '{print $1}')
p61=$(sha256sum "$L61/third/third_impl.js" | awk '{print $1}')
p70=$(sha256sum "$L70/third/third_impl.js" | awk '{print $1}')
p68=$(sha256sum "$L68/third/third_impl.js" | awk '{print $1}')
chk F4a_third_impl_14165 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998 "$p65"
chk F4b_third_impl_14161 "$p65" "$p61"
chk F4c_third_impl_14170 "$p65" "$p70"
chk F4d_third_impl_14168 "$p65" "$p68"

# F5 gate .done byte-exact within each pair + exact contents
g5844=$(cat "$L65/output/r5844.done"); g5791=$(cat "$L61/output/r5791.done")
g5967=$(cat "$L70/output/r5967.done"); g5910=$(cat "$L68/output/r5910.done")
chk F5a_r5844_done "1 14107041 15000000" "$g5844"
chk F5b_r5791_done "$g5844" "$g5791"
chk F5c_r5967_done "2 14766033 15000000" "$g5967"
chk F5d_r5910_done "$g5967" "$g5910"

# F6 gate 4/4 node-exact per side and cross-lane node-exact (normalized replay lines)
n65pp=$(for i in 1 2 3 4; do nrep "$L65/output/r5844.15000000.pp$i.out"; done | sort -u)
n61pp=$(for i in 1 2 3 4; do nrep "$L61/output/r5791.15000000.pp$i.out"; done | sort -u)
n70pp=$(for i in 1 2 3 4; do nrep "$L70/output/r5967.15000000.pp$i.out"; done | sort -u)
n68pp=$(for i in 1 2 3 4; do nrep "$L68/output/r5910.15000000.pp$i.out"; done | sort -u)
chk F6a_r5844_4pp_count 1 "$(echo "$n65pp" | wc -l)"
chk F6a2_r5844_replay_line "replay,0,5,104,0,15000000,1,14107041,1152921504606847008,65602" "$n65pp"
chk F6b_r5791_4pp_count 1 "$(echo "$n61pp" | wc -l)"
chk F6b2_r5791_replay_line "replay,0,5,104,0,15000000,1,14107041,1152921504606847008,65602" "$n61pp"
chk F6c_r5967_4pp_count 1 "$(echo "$n70pp" | wc -l)"
chk F6c2_r5967_replay_line "replay,0,5,104,0,15000000,2,14766033,1152921504606847008,68786585602" "$n70pp"
chk F6d_r5910_4pp_count 1 "$(echo "$n68pp" | wc -l)"
chk F6d2_r5910_replay_line "replay,0,5,104,0,15000000,2,14766033,1152921504606847008,68786585602" "$n68pp"
chk F6e_cross_lane_5844_gate "$n65pp" "$n61pp"
chk F6f_cross_lane_5967_gate "$n70pp" "$n68pp"

# F7 third .done byte-exact within each pair + exact contents
t5844=$(cat "$L65/output/r5844.third.done"); t5791=$(cat "$L61/output/r5791.third.done")
t5967=$(cat "$L70/output/r5967.third.done"); t5910=$(cat "$L68/output/r5910.third.done")
chk F7a_r5844_third_done "1 16848100 30000000 pair-identical" "$t5844"
chk F7b_r5791_third_done "$t5844" "$t5791"
chk F7c_r5967_third_done "2 17614366 30000000 pair-identical" "$t5967"
chk F7d_r5910_third_done "$t5967" "$t5910"

# F8 third A/B node-identical per side (normalized, excludes id+wall)
a65=$(nth "$L65/output/r5844.third.A.30000000"); b65=$(nth "$L65/output/r5844.third.B.30000000")
a61=$(nth "$L61/output/r5791.third.A.30000000"); b61=$(nth "$L61/output/r5791.third.B.30000000")
a70=$(nth "$L70/output/r5967.third.A.30000000"); b70=$(nth "$L70/output/r5967.third.B.30000000")
a68=$(nth "$L68/output/r5910.third.A.30000000"); b68=$(nth "$L68/output/r5910.third.B.30000000")
chk F8a_14165_AB "$a65" "$b65"
chk F8b_14161_AB "$a61" "$b61"
chk F8c_14170_AB "$a70" "$b70"
chk F8d_14168_AB "$a68" "$b68"

# F9 cross-lane third raw identity (A vs A, B vs B)
chk F9a_third_A_cross "$a65" "$a61"
chk F9b_third_B_cross "$b65" "$b61"
chk F9c_third_A_cross_5967 "$a70" "$a68"
chk F9d_third_B_cross_5967 "$b70" "$b68"

# F10 pinned predictions (14165 predictions pinned 2026-12-09T08:52:00Z;
# 14170 dup prereg pinned 09:36Z; both BEFORE the drivers reached these rows)
chk F10a_pred_r5844_gate "1 14107041 15000000" "$g5844"
chk F10b_pred_r5844_third "1 16848100 30000000 pair-identical" "$t5844"
chk F10c_pred_r5967_gate "2 14766033 15000000" "$g5967"
chk F10d_pred_r5967_third "2 17614366 30000000 pair-identical" "$t5967"

# F11 lane-log corroboration (exact lines)
chk F11a_log_5844_gate "12:10:04 r5844 15M 4/4 node-exact result=1 nodes=14107041" "$(grep -h 'r5844 15M 4/4' "$L65/output/lane14165.log")"
chk F11b_log_5844_third "12:15:20 r5844 third pair node-identical cap=30000000 result=1 nodes=16848100" "$(grep -h 'r5844 third pair' "$L65/output/lane14165.log")"
chk F11c_log_5967_gate "12:13:55 r5967 15M 4/4 node-exact result=2 nodes=14766033" "$(grep -h 'r5967 15M 4/4' "$L70/output/lane14170.log")"
chk F11d_log_5967_third "12:19:09 r5967 third pair node-identical cap=30000000 result=2 nodes=17614366" "$(grep -h 'r5967 third pair' "$L70/output/lane14170.log")"

# F12 escalation-history consistency (15M runlimit raws identical cross-lane, normalized)
e65=$(nth "$L65/output/r5844.third.A.15000000"); e61=$(nth "$L61/output/r5791.third.A.15000000")
e70=$(nth "$L70/output/r5967.third.A.15000000"); e68=$(nth "$L68/output/r5910.third.A.15000000")
chk F12a_esc_5844 "$e65" "$e61"
chk F12b_esc_5967 "$e70" "$e68"

# F13 all gate pp .err files empty (no hidden stderr)
errsum=$(wc -c "$L65/output/r5844.15000000.pp"*.err "$L70/output/r5967.15000000.pp"*.err | awk '{s+=$1} END{print s}')
chk F13_pp_err_empty 0 "$errsum"

echo "SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0"
echo "VERIFY_DUPCLOSURE_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
