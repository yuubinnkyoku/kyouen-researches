#!/bin/bash
# multiset JS extension: T=33..36 (m=35..38), per-T output files, resume-safe.
set -u
cd /home/user/knowledge/kyouen-research/_thin-excl3c-20261208/work
echo "START $(date -u +%FT%TZ) ms_ext2 pid=$$"
for T in 33 34 35 36; do
  OUT="output/msjs_dp_T${T}.json"
  DONE="output/msjs_dp_T${T}.done"
  if [ -f "$DONE" ]; then echo "SKIP T=$T"; continue; fi
  echo "RUN T=$T $(date -u +%T)"
  node scripts/dc_dp_multiset.js "$T" "$T" > "$OUT" 2>>output/msjs_dp_T33_36.err
  rc=$?
  if [ $rc -eq 0 ] && [ -s "$OUT" ] && jq -e "(.[\"$T\"].blocks != \"0\")" "$OUT" >/dev/null 2>&1; then
    echo "DONE T=$T blocks=$(jq -r ".[\"$T\"].blocks" "$OUT")"
    touch "$DONE"
    echo "JSDONE T=$T" >> output/msjs_dp_T33_36.log
  else
    echo "FAIL T=$T rc=$rc"
  fi
done
echo "JSALLDONE3336" >> output/msjs_dp_T33_36.log
echo "ALLDONE ms_ext2 $(date -u +%FT%TZ)"
