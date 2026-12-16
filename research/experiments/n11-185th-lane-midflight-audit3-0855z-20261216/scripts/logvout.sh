L=/home/user/knowledge/kyouen-research/_n11-185th-class14102-lane
O=$L/output
PASS=0; BAD=0
while read -r line; do
  t=$(echo "$line" | awk '{print $2}'); t=${t#r}
  case "$line" in
    *"15M 4/4 node-exact result="*) res=$(echo "$line" | sed 's/.*result=\([0-9]*\).*/\1/'); nodes=$(echo "$line" | sed 's/.*nodes=\([0-9]*\).*/\1/'); d=$(cat $O/r${t}.done 2>/dev/null); [ "$d" = "$res $nodes 15000000" ] && PASS=$((PASS+1)) || { BAD=$((BAD+1)); echo "BAD log15M r$t [$d] vs $res $nodes"; } ;;
    *"30M 4/4 node-exact result="*) res=$(echo "$line" | sed 's/.*result=\([0-9]*\).*/\1/'); nodes=$(echo "$line" | sed 's/.*nodes=\([0-9]*\).*/\1/'); d=$(cat $O/r${t}.done 2>/dev/null); [ "$d" = "$res $nodes 30000000" ] && PASS=$((PASS+1)) || { BAD=$((BAD+1)); echo "BAD log30M r$t [$d] vs $res $nodes"; } ;;
    *"third pair node-identical cap="*) res=$(echo "$line" | sed 's/.*result=\([0-9]*\).*/\1/'); nodes=$(echo "$line" | sed 's/.*nodes=\([0-9]*\).*/\1/'); cap=$(echo "$line" | sed 's/.*cap=\([0-9]*\).*/\1/'); d=$(cat $O/r${t}.third.done 2>/dev/null); [ "$d" = "$res $nodes $cap pair-identical" ] && PASS=$((PASS+1)) || { BAD=$((BAD+1)); echo "BAD logthird r$t [$d] vs $res $nodes $cap"; } ;;
    *"third INDET at 30M") d=$(cat $O/r${t}.third.done 2>/dev/null); echo "$d" | grep -q 'indef$' && PASS=$((PASS+1)) || { BAD=$((BAD+1)); echo "BAD logindef r$t [$d]"; } ;;
  esac
done < $O/lane14102.log
echo "LOGVOUT PASS=$PASS BAD=$BAD"
grep -E 'NOT_NODE_EXACT|PAIR_MISMATCH|GATE_PARSE_FAIL|FACTS_READ_FAIL|stale/corrupt' $O/lane14102.log && echo "ABNORMAL_MARKERS_PRESENT" || echo "NO_ABNORMAL_MARKERS"
echo "launches=$(grep -c 'LANE14102_START' $O/lane14102.log) skips=$(grep -c 'SKIP (done)' $O/lane14102.log)"
