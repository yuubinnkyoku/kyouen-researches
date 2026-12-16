#!/bin/bash
# check_r3338_pin.sh -- r3338 backward-pin discharge checker for the 185th class-14102 lane.
# PIN (143rd class-14103 gate lane, asm/results-gate-14103.csv row 634):
#   key 1190357676509364256:0, legal 94, gate 15M result=2 @7,230,832, 4 passes, clean.
# The lane re-measures r3338 fresh (gate+third). DISCHARGE requires:
#   (1) r3338 gate resolves at 15M with result=2 nodes=7,230,832 (node-exact vs pin);
#   (2) r3338 third pair (FIRST third measurement of this key) is node-identical
#       and agrees with the gate verdict (two-impl rule);
#   (3) facts key/legal match the 143rd reference row.
# Any deviation is a WIN/LOSS or node CONFLICT and must be flagged immediately
# (lane README assembly obligation). PENDING = r3338 not yet measured.
K=/home/user/knowledge/kyouen-research
L=$K/_n11-185th-class14102-lane
O=$L/output
REF=$K/_n11-143rd-gate-lane/asm/results-gate-14103.csv
PASS=0; BAD=0
ok(){ PASS=$((PASS+1)); echo "OK: $1"; }
bad(){ BAD=$((BAD+1)); echo "BAD: $1"; }

# --- reference self-check ---
[ -s "$REF" ] || { echo "FATAL: reference file missing: $REF"; exit 2; }
ref=$(awk -F, '$1==634 {print}' $REF)
[ "$ref" = "634,1190357676509364256:0,94,15000000,2,7230832,4,C" ] && ok "143rd ref row 634 exact [$ref]" || bad "143rd ref row 634 mismatch [$ref]"

# --- facts check ---
f=$(awk -F, '$1==3338 {print $2","$3}' $L/input/rows3284-3339-facts.txt)
[ "$f" = "1190357676509364256:0,94" ] && ok "r3338 facts key/legal match pin" || bad "r3338 facts mismatch [$f]"

# --- gate discharge ---
if [ ! -s "$O/r3338.done" ]; then
  echo "PENDING: r3338.done not present yet (lane in flight); rerun after lane completion"
  echo "PIN_CHECK PASS=$PASS BAD=$BAD (gate+third checks not yet applicable)"
  exit 0
fi
d=$(cat $O/r3338.done)
if [ "$d" = "2 7230832 15000000" ]; then
  ok "r3338 gate node-exact vs pin: [$d]"
else
  bad "r3338 PIN CONFLICT: done=[$d] expected [2 7230832 15000000] -- WIN/LOSS or node conflict, flag immediately"
fi
# gate 4/4 node-exactness at the resolving cap
for i in 1 2 3 4; do
  grep -q '# replay_done' $O/r3338.15000000.pp${i}.out || bad "r3338 pp$i@15M no replay_done"
done
f1=$(grep '^replay,' $O/r3338.15000000.pp1.out | cut -d, -f4-8)
f2=$(grep '^replay,' $O/r3338.15000000.pp2.out | cut -d, -f4-8)
f3=$(grep '^replay,' $O/r3338.15000000.pp3.out | cut -d, -f4-8)
f4=$(grep '^replay,' $O/r3338.15000000.pp4.out | cut -d, -f4-8)
[ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ] && ok "r3338 gate 4/4 node-exact [$f1]" || bad "r3338 gate NOT node-exact"

# --- third pair (fresh measurement, must agree with gate verdict 2) ---
if [ ! -s "$O/r3338.third.done" ]; then
  echo "PENDING: r3338.third.done not present yet; rerun after lane completion"
  echo "PIN_CHECK PASS=$PASS BAD=$BAD"
  exit 0
fi
td=$(cat $O/r3338.third.done)
if echo "$td" | grep -q 'indef$'; then
  bad "r3338 third INDEF at lane caps [$td] -- two-impl coverage incomplete for the pin row (escalation is chain-owner's call, b41 precedent)"
else
  cap=$(echo "$td" | awk '{print $3}'); tres=$(echo "$td" | awk '{print $1}')
  A=$(cut -d, -f1-8,10- $O/r3338.third.A.${cap}); B=$(cut -d, -f1-8,10- $O/r3338.third.B.${cap})
  [ "$A" = "$B" ] && ok "r3338 third pair node-identical at cap=$cap" || bad "r3338 third PAIR_MISMATCH"
  [ "$tres" = "2" ] && ok "r3338 third verdict=$tres agrees with gate verdict 2 (two-impl)" || bad "r3338 third verdict=$tres DISAGREES with gate verdict 2"
  tkey=$(cut -d, -f10,11 $O/r3338.third.A.${cap} | tr ',' ':')
  [ "$tkey" = "1190357676509364256:0" ] && ok "r3338 third key matches" || bad "r3338 third key mismatch [$tkey]"
fi
echo "PIN_CHECK PASS=$PASS BAD=$BAD"
exit $((BAD > 0))
