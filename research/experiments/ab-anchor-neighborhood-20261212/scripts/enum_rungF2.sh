#!/bin/sh
# anchor-F rung-2F: free = {2,5,8,11,p}, p in the 10 legal positions of anchor-F
# RESUMABLE: a variant whose output file already exists is skipped.
cd /home/user/kyouen_27sat/scripts
BASEF="561152,2099201,-,4210690,524360,-,16404,336,-,1049344,13,-,131,139392"
LF="0 1 3 4 6 7 9 10 12 13"
for p in $LF; do
  if [ -s /home/user/kyouen_27sat/output/enumF2_p${p}.json ]; then continue; fi
  T=$(python3 -c "
base='$BASEF'.split(',')
p=$p
base[p]='-'
print(','.join(base))")
  timeout 1500 node tmpl_enum.js "$T" 23 /home/user/kyouen_27sat/output/enumF2_p${p}.json > /dev/null 2>&1
  rc=$?
  if [ $rc -eq 0 ]; then
    echo "p=$p $(jq -c '{triplesInAvail,sumFeasibleCandidates,permChecks,survivors:(.survivors|length),msTotal}' /home/user/kyouen_27sat/output/enumF2_p${p}.json)" >> /home/user/kyouen_27sat/output/enum_rungF2.log
  else
    echo "p=$p TIMEOUT-OR-ERROR rc=$rc" >> /home/user/kyouen_27sat/output/enum_rungF2.log
  fi
  if grep -q '"survivors": \[[^]]' /home/user/kyouen_27sat/output/enumF2_p${p}.json 2>/dev/null; then
    echo "SURVIVOR p=$p" >> /home/user/kyouen_27sat/output/enum_rungF2.log
    break
  fi
done
echo ENUMF2-DONE >> /home/user/kyouen_27sat/output/enum_rungF2.log
