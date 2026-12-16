#!/bin/bash
# check_r3087_pin.sh -- r3087 backward-pin discharge checker for the 223rd class-10237 lane.
# PIN (169th class-14743 lane, row r1515, live raws):
#   key 1224979098653163520:33554434, legal 78, gate 15M result=2 @6,064,545 (4 passes),
#   third pair result=2 @6,931,559 pair-identical (internal counters
#   quads=95670, ttOverwrites=2740073, memoPower=22, memo hits 4,057,728).
# The lane re-measures r3087 fresh (gate+third). DISCHARGE requires:
#   (1) r3087 gate resolves at 15M with result=2 nodes=6,064,545 (node-exact vs pin);
#   (2) r3087 third pair is node-identical, agrees with the gate verdict
#       (two-impl rule), and matches the pin third line field-for-field
#       (row id and wallS excluded);
#   (3) facts key/legal match the 169th reference row.
# Any deviation is a WIN/LOSS or node CONFLICT and must be flagged immediately.
# PENDING = r3087 not yet measured. Lane completed 14:37:21Z (LANE10237_DONE).
K=/home/user/knowledge/kyouen-research
L=$K/_n11-223rd-class10237-lane
O=$L/output
R169=$K/_n11-169th-class14743-lane
PASS=0; BAD=0
ok(){ PASS=$((PASS+1)); echo "OK: $1"; }
bad(){ BAD=$((BAD+1)); echo "BAD: $1"; }

# --- reference self-check (169th lane r1515 raws) ---
rd=$(cat $R169/output/r1515.done 2>/dev/null)
[ "$rd" = "2 6064545 15000000" ] && ok "169th ref r1515 gate done exact [$rd]" || bad "169th ref r1515 gate done mismatch [$rd]"
rtd=$(cat $R169/output/r1515.third.done 2>/dev/null)
[ "$rtd" = "2 6931559 15000000 pair-identical" ] && ok "169th ref r1515 third done exact [$rtd]" || bad "169th ref r1515 third done mismatch [$rtd]"
rf=$(awk -F, '$1==1515 {print $2","$3}' $R169/input/*facts*.txt)
[ "$rf" = "1224979098653163520:33554434,78" ] && ok "169th ref r1515 facts key/legal exact" || bad "169th ref r1515 facts mismatch [$rf]"

# --- facts check ---
f=$(awk -F, '$1==3087 {print $2","$3}' $L/input/rows3060-3115-facts.txt)
[ "$f" = "1224979098653163520:33554434,78" ] && ok "r3087 facts key/legal match pin" || bad "r3087 facts mismatch [$f]"

# --- gate discharge ---
if [ ! -s "$O/r3087.done" ]; then
  echo "PENDING: r3087.done not present yet (lane in flight); rerun after lane completion"
  echo "PIN_CHECK PASS=$PASS BAD=$BAD (gate+third checks not yet applicable)"
  exit 0
fi
d=$(cat $O/r3087.done)
if [ "$d" = "2 6064545 15000000" ]; then
  ok "r3087 gate node-exact vs pin: [$d]"
else
  bad "r3087 PIN CONFLICT: done=[$d] expected [2 6064545 15000000] -- WIN/LOSS or node conflict, flag immediately"
fi
# gate 4/4 node-exactness at the resolving cap
for i in 1 2 3 4; do
  grep -q '# replay_done' $O/r3087.15000000.pp${i}.out || bad "r3087 pp$i@15M no replay_done"
done
f1=$(grep '^replay,' $O/r3087.15000000.pp1.out | cut -d, -f4-8)
f2=$(grep '^replay,' $O/r3087.15000000.pp2.out | cut -d, -f4-8)
f3=$(grep '^replay,' $O/r3087.15000000.pp3.out | cut -d, -f4-8)
f4=$(grep '^replay,' $O/r3087.15000000.pp4.out | cut -d, -f4-8)
[ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ] && ok "r3087 gate 4/4 node-exact [$f1]" || bad "r3087 gate NOT node-exact"

# --- third pair (fresh measurement, must agree with gate verdict 2) ---
if [ ! -s "$O/r3087.third.done" ]; then
  echo "PENDING: r3087.third.done not present yet; rerun after lane completion"
  echo "PIN_CHECK PASS=$PASS BAD=$BAD"
  exit 0
fi
td=$(cat $O/r3087.third.done)
if echo "$td" | grep -q 'indef$'; then
  bad "r3087 third INDEF at lane caps [$td] -- two-impl coverage incomplete for the pin row (escalation is chain-owner's call, b41 precedent)"
else
  cap=$(echo "$td" | awk '{print $3}'); tres=$(echo "$td" | awk '{print $1}')
  A=$(cut -d, -f1,3-8,10- $O/r3087.third.A.${cap}); B=$(cut -d, -f1,3-8,10- $O/r3087.third.B.${cap})
  [ "$A" = "$B" ] && ok "r3087 third pair node-identical at cap=$cap" || bad "r3087 third PAIR_MISMATCH"
  [ "$tres" = "2" ] && ok "r3087 third verdict=$tres agrees with gate verdict 2 (two-impl)" || bad "r3087 third verdict=$tres DISAGREES with gate verdict 2"
  tkey=$(cut -d, -f10,11 $O/r3087.third.A.${cap} | tr ',' ':')
  [ "$tkey" = "1224979098653163520:33554434" ] && ok "r3087 third key matches" || bad "r3087 third key mismatch [$tkey]"
  # cross-lane full-line identity vs the 169th pin third raw (row id, wallS excluded)
  RA=$(cut -d, -f1,3-8,10- $R169/output/r1515.third.A.15000000)
  if [ "$A" = "$RA" ]; then
    ok "r3087 third line field-for-field identical to 169th r1515 pin (fields 1,3-8,10-, incl. quads/ttOW/memoPower)"
  else
    bad "r3087 third line differs from 169th r1515 pin beyond row/wallS"
  fi
fi
echo "PIN_CHECK PASS=$PASS BAD=$BAD"
exit $((BAD > 0))
