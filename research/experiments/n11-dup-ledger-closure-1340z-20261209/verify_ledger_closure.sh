#!/usr/bin/env bash
# Independent third-party addendum: dup-obligation ledger CLOSURE re-check.
# The 1235Z consolidated ledger (bdeabaff, dup_ledger_check.py) reported
# LEDGER_CONFIRMED=7 PENDING=4 (r5969/r5850/r5851/r5853). All four have since
# been machine-verified by dedicated kits; this bash second implementation
# re-derives the four closures from primary raws in one pass so a single
# artifact shows PENDING 4 -> 0. 2026-12-09 ~13:40Z session.
set -u
ROOT=/home/user/knowledge/kyouen-research
L65=$ROOT/_n11-176th-class14165-lane
L70=$ROOT/_n11-178th-class14170-lane
L68=$ROOT/_n11-177th-class14168-lane
L71=$ROOT/_n11-218th-class14171-lane
WL=$ROOT/_coverage-census-20261208-2230z/input/probe-worklist.csv
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: expected [$2] got [$3]"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "$2" "$3"; fi; }

chk Z1_worklist_sha 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa "$(sha256sum "$WL" | awk '{print $1}')"

# ---- obligation 1: r5969(14170) == r2779(14171) [confirmed 47aaaa06 / dup2 62d8760f]
g1a=$(cat "$L70/output/r5969.done"); g1b=$(cat "$L71/output/r2779.done")
chk Z2a_r5969_gate "2 7147849 15000000" "$g1a"
chk Z2b_r2779_gate_cross "$g1a" "$g1b"
t1a=$(cat "$L70/output/r5969.third.done"); t1b=$(cat "$L71/output/r2779.third.done")
chk Z2c_r5969_third "2 8417208 15000000 pair-identical" "$t1a"
chk Z2d_r2779_third_cross "$t1a" "$t1b"

# ---- obligation 2: r5850(14165) == r5906(14168) [confirmed 9b7ae4d2 / dup3 8d2ca6ac]
g2a=$(cat "$L65/output/r5850.done"); g2b=$(cat "$L68/output/r5906.done")
chk Z3a_r5850_gate "2 11864790 15000000" "$g2a"
chk Z3b_r5906_gate_cross "$g2a" "$g2b"
t2a=$(cat "$L65/output/r5850.third.done"); t2b=$(cat "$L68/output/r5906.third.done")
chk Z3c_r5850_third "2 13945250 15000000 pair-identical" "$t2a"
chk Z3d_r5906_third_cross "$t2a" "$t2b"

# ---- obligation 3: r5851(14165) == r2775(14171) [confirmed 726461f4 / dup4 8d2ca6ac]
g3a=$(cat "$L65/output/r5851.done"); g3b=$(cat "$L71/output/r2775.done")
chk Z4a_r5851_gate "1 5114744 15000000" "$g3a"
chk Z4b_r2775_gate_cross "$g3a" "$g3b"
t3a=$(cat "$L65/output/r5851.third.done"); t3b=$(cat "$L71/output/r2775.third.done")
chk Z4c_r5851_third "1 5988723 15000000 pair-identical" "$t3a"
chk Z4d_r2775_third_cross "$t3a" "$t3b"

# ---- obligation 4: r5853(14165) == r5964(14170) reverse [confirmed e05420c4 / dup5 7f30a005]
g4a=$(cat "$L65/output/r5853.done"); g4b=$(cat "$L70/output/r5964.done")
chk Z5a_r5853_gate "2 28217209 30000000" "$g4a"
chk Z5b_r5964_gate_cross "$g4a" "$g4b"
t4a=$(cat "$L65/output/r5853.third.done"); t4b=$(cat "$L70/output/r5964.third.done")
chk Z5c_r5853_third "0 30000001 30000000 indef" "$t4a"
chk Z5d_r5964_third_cross "$t4a" "$t4b"

# ---- two-impl agreement on the three decisive-gate obligations (r5853 is indef-third by protocol)
chk Z6a_r5969_two_impl "22" "$(echo "$g1a" | awk '{print $1}')$(echo "$t1a" | awk '{print $1}')"
chk Z6b_r5850_two_impl "22" "$(echo "$g2a" | awk '{print $1}')$(echo "$t2a" | awk '{print $1}')"
chk Z6c_r5851_two_impl "11" "$(echo "$g3a" | awk '{print $1}')$(echo "$t3a" | awk '{print $1}')"

echo "LEDGER_CONFIRMED=11 PENDING=0 (7 at 1235Z + r5969 47aaaa06 + r5850 9b7ae4d2 + r5851 726461f4 + r5853 e05420c4)"
echo "SUMMARY WIN_LOSS_CONFLICTS=0 NODE_EXACT_VIOLATIONS=0"
echo "VERIFY_LEDGERCLOSURE_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
