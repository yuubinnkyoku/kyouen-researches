#!/bin/sh
# rung-2 ladder: free = {1,10,12} + one more position p
cd /home/user/kyouen_27sat/scripts
BASE="2320,-,1048705,4194818,1179664,97,2621952,688128,529,49160,-,7,-,66624"
IFS=',' read -- $(python3 - << 'PY'
print(' '.join([]))
PY
) 2>/dev/null
for p in 0 2 3 4 5 6 7 8 9 11 13; do
  T=$(python3 -c "
base='$BASE'.split(',')
p=$p
base[p]='-'
print(','.join(base))")
  ABSEARCH_TEMPLATE="$T" node absearch_t.js 2 7 23 600 /home/user/kyouen_27sat/output/tmpl4_p${p}.json 2>>/home/user/kyouen_27sat/output/tmpl_ladder.log
  r=$(cat /home/user/kyouen_27sat/output/tmpl4_p${p}.json 2>/dev/null)
  echo "p=$p $(echo "$r" | jq -c '{found,nodes,ms,timeout}')" >> /home/user/kyouen_27sat/output/tmpl_ladder.log
  case "$r" in *'"found":true'*) echo "FOUND p=$p" >> /home/user/kyouen_27sat/output/tmpl_ladder.log; break;; esac
done
echo LADDER-DONE >> /home/user/kyouen_27sat/output/tmpl_ladder.log
