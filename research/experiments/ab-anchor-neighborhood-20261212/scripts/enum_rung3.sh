#!/bin/sh
# rung-3 enumeration: free = {1,10,12,p,q}, p<q from the 11 legal positions.
# RESUMABLE: a variant whose output file already exists is skipped, so a
# later session continues the sweep instead of repeating it.
cd "$(dirname "$0")"
OUT="$(cd ../output 2>/dev/null && pwd)"; [ -n "$OUT" ] || OUT=/home/user/kyouen_27sat/output
BASE="2320,-,1048705,4194818,1179664,97,2621952,688128,529,49160,-,7,-,66624"
L="0 2 3 4 5 6 7 8 9 11 13"
for p in $L; do
  for q in $L; do
    if [ "$p" -ge "$q" ]; then continue; fi
    if [ -s "$OUT/enum3_${p}_${q}.json" ]; then continue; fi
    T=$(python3 -c "
base='$BASE'.split(',')
p=$p; q=$q
base[p]='-'; base[q]='-'
print(','.join(base))")
    timeout 1500 node tmpl_enum.js "$T" 23 "$OUT/enum3_${p}_${q}.json" > /dev/null 2>&1
    rc=$?
    if [ $rc -eq 0 ]; then
      echo "p=$p,q=$q $(jq -c '{triplesInAvail,sumFeasibleCandidates,permChecks,survivors:(.survivors|length),msTotal}' "$OUT/enum3_${p}_${q}.json")" >> "$OUT/enum_rung3.log"
    else
      echo "p=$p,q=$q TIMEOUT-OR-ERROR rc=$rc" >> "$OUT/enum_rung3.log"
    fi
    if grep -q '"survivors": \[[^]]' "$OUT/enum3_${p}_${q}.json" 2>/dev/null; then
      echo "SURVIVOR p=$p,q=$q" >> "$OUT/enum_rung3.log"
      break
    fi
  done
  grep -q SURVIVOR "$OUT/enum_rung3.log" 2>/dev/null && break
done
echo ENUM3-DONE >> "$OUT/enum_rung3.log"
