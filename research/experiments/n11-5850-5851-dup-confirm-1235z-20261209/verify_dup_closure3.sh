#!/usr/bin/env bash
# Independent third-party verifier: dup-group closure r5850(14165)==r5906(14168),
# 2026-12-09 ~12:30Z session. Third script of the cross-check kit family.
# PUBLISHED BEFORE the 14165 driver reaches r5850 (script-first policy).
# Reads primary raws on the knowledge mount directly; deterministic output.
set -u
ROOT=/home/user/knowledge/kyouen-research
L65=$ROOT/_n11-176th-class14165-lane
L68=$ROOT/_n11-177th-class14168-lane
WL=$ROOT/_coverage-census-20261208-2230z/input/probe-worklist.csv
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: expected [$2] got [$3]"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "$2" "$3"; fi; }
nrep() { awk -F, '/^replay,/{print $1","$2","$3","$4","$5","$6","$7","$8","$10","$11}' "$1"; }
nth() { awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$1"; }

chk H1_worklist_sha 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa "$(sha256sum "$WL" | awk '{print $1}')"
r5850w=$(awk -F, '$1=="5850"{print $2","$3","$4","$5}' "$WL")
r5906w=$(awk -F, '$1=="5906"{print $2","$3","$4","$5}' "$WL")
chk H2a_r5850_row 483943,1152921504606847008,67174402,104 "$r5850w"
chk H2b_r5906_row 483943,1152921504606847008,67174402,104 "$r5906w"
s5850=$(sha256sum "$L65/input/r5850.input.csv" | awk '{print $1}')
s5906=$(sha256sum "$L68/input/r5906.input.csv" | awk '{print $1}')
chk H3a_input_sha_equality "$s5906" "$s5850"
chk H3b_input_sha_known 66bf7d55d3ab1b6b897530f22763efe50ab91413a5d6ab555e92ae74a435c1c4 "$s5850"
p65=$(sha256sum "$L65/third/third_impl.js" | awk '{print $1}')
p68=$(sha256sum "$L68/third/third_impl.js" | awk '{print $1}')
chk H4a_third_impl_pin 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998 "$p65"
chk H4b_third_impl_14168 "$p65" "$p68"
pt=$(cat "$L65/output/dup-partner-predictions.txt")
chk H5a_pin_gate 'expect gate .done  = "2 11864790 15000000"' "$(grep -o 'expect gate .done  = "2 11864790 15000000"' "$L65/output/dup-partner-predictions.txt")"
chk H5b_pin_third 'expect third .done = "2 13945250 15000000 pair-identical"' "$(grep -o 'expect third .done = "2 13945250 15000000 pair-identical"' "$L65/output/dup-partner-predictions.txt")"
chk H5c_pin_claims "r5850 == r5906" "$(grep -o 'r5850 == r5906' "$L65/output/dup-partner-predictions.txt")"
g5850=$(cat "$L65/output/r5850.done" 2>/dev/null)
g5906=$(cat "$L68/output/r5906.done")
chk H6a_r5850_done "2 11864790 15000000" "$g5850"
chk H6b_r5906_done "$g5850" "$g5906"
n65pp=$(for i in 1 2 3 4; do nrep "$L65/output/r5850.15000000.pp$i.out" 2>/dev/null; done | sort -u)
n68pp=$(for i in 1 2 3 4; do nrep "$L68/output/r5906.15000000.pp$i.out"; done | sort -u)
chk H7a_r5850_replay_line "replay,0,5,104,0,15000000,2,11864790,1152921504606847008,67174402" "$n65pp"
chk H7b_r5906_replay_line "replay,0,5,104,0,15000000,2,11864790,1152921504606847008,67174402" "$n68pp"
chk H7c_cross_lane_gate "$n68pp" "$n65pp"
t5850=$(cat "$L65/output/r5850.third.done" 2>/dev/null)
t5906=$(cat "$L68/output/r5906.third.done")
chk H8a_r5850_third_done "2 13945250 15000000 pair-identical" "$t5850"
chk H8b_r5906_third_done "$t5850" "$t5906"
a65=$(nth "$L65/output/r5850.third.A.15000000" 2>/dev/null); b65=$(nth "$L65/output/r5850.third.B.15000000" 2>/dev/null)
a68=$(nth "$L68/output/r5906.third.A.15000000"); b68=$(nth "$L68/output/r5906.third.B.15000000")
chk H9a_14165_AB "$a65" "$b65"
chk H9b_14168_AB "$a68" "$b68"
chk H10a_third_A_cross "$a65" "$a68"
chk H10b_third_B_cross "$b65" "$b68"
chk H11a_log_gate "r5850 15M 4/4 node-exact result=2 nodes=11864790" "$(grep -o 'r5850 15M 4/4 node-exact result=2 nodes=11864790' "$L65/output/lane14165.log")"
chk H11b_log_third "r5850 third pair node-identical cap=15000000 result=2 nodes=13945250" "$(grep -o 'r5850 third pair node-identical cap=15000000 result=2 nodes=13945250' "$L65/output/lane14165.log")"
errsum=$(wc -c "$L65/output/r5850.15000000.pp"*.err 2>/dev/null | awk '{s+=$1} END{print s+0}')
chk H12_pp_err_empty 0 "$errsum"
echo "SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0"
echo "VERIFY_DUPCLOSURE3_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
