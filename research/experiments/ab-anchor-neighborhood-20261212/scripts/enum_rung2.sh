#!/bin/sh
# independent enumeration of all rung-2 variants
cd /home/user/kyouen_27sat/scripts
BASE="2320,-,1048705,4194818,1179664,97,2621952,688128,529,49160,-,7,-,66624"
for p in 2 3 4 5 6 7 8 9 11 13; do
  T=$(python3 -c "
base='$BASE'.split(',')
p=$p
base[p]='-'
print(','.join(base))")
  timeout 1100 node tmpl_enum.js "$T" 23 /home/user/kyouen_27sat/output/enum_p${p}.json > /dev/null 2>&1
  rc=$?
  if [ $rc -eq 0 ]; then
    echo "p=$p $(jq -c '{triplesInAvail,sumFeasibleCandidates,permChecks,survivors,msTotal}' /home/user/kyouen_27sat/output/enum_p${p}.json)" >> /home/user/kyouen_27sat/output/enum_rung2.log
  else
    echo "p=$p TIMEOUT-OR-ERROR rc=$rc" >> /home/user/kyouen_27sat/output/enum_rung2.log
  fi
  grep -q '"survivors": \[[^]]' /home/user/kyouen_27sat/output/enum_p${p}.json 2>/dev/null && { echo "SURVIVOR p=$p" >> /home/user/kyouen_27sat/output/enum_rung2.log; break; }
done
echo ENUM2-DONE >> /home/user/kyouen_27sat/output/enum_rung2.log
