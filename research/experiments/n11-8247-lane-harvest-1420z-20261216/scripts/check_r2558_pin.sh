#!/bin/bash
# check_r2558_pin.sh -- r2558 backward-pin discharge checker for the 222nd class-8247 lane.
# PIN (167th class-5160 lane, row r1415, live raws):
#   key 1153485897669279744:0, legal 86, gate 15M result=1 @4,318,696 (4 passes),
#   third pair result=1 @5,010,375 pair-identical (internal counters
#   quads=95670, ttOverwrites=938372, memoPower=22, memo hits 2,788,918).
# The lane re-measures r2558 fresh (gate+third). DISCHARGE requires:
#   (1) r2558 gate resolves at 15M with result=1 nodes=4,318,696 (node-exact vs pin);
#   (2) r2558 third pair is node-identical, agrees with the gate verdict
#       (two-impl rule), and matches the pin third line field-for-field
#       (row id and wallS excluded);
#   (3) facts key/legal match the 167th reference row.
# Any deviation is a WIN/LOSS or node CONFLICT and must be flagged immediately.
# PENDING = r2558 not yet measured. Lane completed 14:01:59Z (LANE8247_DONE).
K=/home/user/knowledge/kyouen-research
L=$K/_n11-222nd-class8247-lane
O=$L/output
R167=$K/_n11-167th-class5160-lane
PASS=0; BAD=0
ok(){ PASS=$((PASS+1)); echo "OK: $1"; }
bad(){ BAD=$((BAD+1)); echo "BAD: $1"; }

# --- reference self-check (167th lane r1415 raws) ---
rd=$(cat $R167/output/r1415.done 2>/dev/null)
[ "$rd" = "1 4318696 15000000" ] && ok "167th ref r1415 gate done exact [$rd]" || bad "167th ref r1415 gate done mismatch [$rd]"
rtd=$(cat $R167/output/r1415.third.done 2>/dev/null)
[ "$rtd" = "1 5010375 15000000 pair-identical" ] && ok "167th ref r1415 third done exact [$rtd]" || bad "167th ref r1415 third done mismatch [$rtd]"
rf=$(awk -F, '$1==1415 {print $2","$3}' $R167/input/*facts*.txt)
[ "$rf" = "1153485897669279744:0,86" ] && ok "167th ref r1415 facts key/legal exact" || bad "167th ref r1415 facts mismatch [$rf]"

# --- facts check ---
f=$(awk -F, '$1==2558 {print $2","$3}' $L/input/rows2556-2611-facts.txt)
[ "$f" = "1153485897669279744:0,86" ] && ok "r2558 facts key/legal match pin" || bad "r2558 facts mismatch [$f]"

# --- gate discharge ---
if [ ! -s "$O/r2558.done" ]; then
  echo "PENDING: r2558.done not present yet (lane in flight); rerun after lane completion"
  echo "PIN_CHECK PASS=$PASS BAD=$BAD (gate+third checks not yet applicable)"
  exit 0
fi
d=$(cat $O/r2558.done)
if [ "$d" = "1 4318696 15000000" ]; then
  ok "r2558 gate node-exact vs pin: [$d]"
else
  bad "r2558 PIN CONFLICT: done=[$d] expected [1 4318696 15000000] -- WIN/LOSS or node conflict, flag immediately"
fi
# gate 4/4 node-exactness at the resolving cap
for i in 1 2 3 4; do
  grep -q '# replay_done' $O/r2558.15000000.pp${i}.out || bad "r2558 pp$i@15M no replay_done"
done
f1=$(grep '^replay,' $O/r2558.15000000.pp1.out | cut -d, -f4-8)
f2=$(grep '^replay,' $O/r2558.15000000.pp2.out | cut -d, -f4-8)
f3=$(grep '^replay,' $O/r2558.15000000.pp3.out | cut -d, -f4-8)
f4=$(grep '^replay,' $O/r2558.15000000.pp4.out | cut -d, -f4-8)
[ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ] && ok "r2558 gate 4/4 node-exact [$f1]" || bad "r2558 gate NOT node-exact"

# --- third pair (fresh measurement, must agree with gate verdict 1) ---
if [ ! -s "$O/r2558.third.done" ]; then
  echo "PENDING: r2558.third.done not present yet; rerun after lane completion"
  echo "PIN_CHECK PASS=$PASS BAD=$BAD"
  exit 0
fi
td=$(cat $O/r2558.third.done)
if echo "$td" | grep -q 'indef$'; then
  bad "r2558 third INDEF at lane caps [$td] -- two-impl coverage incomplete for the pin row (escalation is chain-owner's call, b41 precedent)"
else
  cap=$(echo "$td" | awk '{print $3}'); tres=$(echo "$td" | awk '{print $1}')
  A=$(cut -d, -f1,3-8,10- $O/r2558.third.A.${cap}); B=$(cut -d, -f1,3-8,10- $O/r2558.third.B.${cap})
  [ "$A" = "$B" ] && ok "r2558 third pair node-identical at cap=$cap" || bad "r2558 third PAIR_MISMATCH"
  [ "$tres" = "1" ] && ok "r2558 third verdict=$tres agrees with gate verdict 1 (two-impl)" || bad "r2558 third verdict=$tres DISAGREES with gate verdict 1"
  tkey=$(cut -d, -f10,11 $O/r2558.third.A.${cap} | tr ',' ':')
  [ "$tkey" = "1153485897669279744:0" ] && ok "r2558 third key matches" || bad "r2558 third key mismatch [$tkey]"
  # cross-lane full-line identity vs the 167th pin third raw (row id, wallS excluded)
  RA=$(cut -d, -f1,3-8,10- $R167/output/r1415.third.A.15000000)
  if [ "$A" = "$RA" ]; then
    ok "r2558 third line field-for-field identical to 167th r1415 pin (fields 1,3-8,10-, incl. quads/ttOW/memoPower)"
  else
    bad "r2558 third line differs from 167th r1415 pin beyond row/wallS"
  fi
fi
echo "PIN_CHECK PASS=$PASS BAD=$BAD"
exit $((BAD > 0))
