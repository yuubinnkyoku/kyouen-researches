#!/bin/bash
# multiset JS extension: T=29..32 (m=31..34), per-T output files, resume-safe.
set -u
cd /home/user/knowledge/kyouen-research/_thin-excl3c-20261208/work
echo "START $(date -u +%FT%TZ) ms_ext pid=$$"
for T in 29 30 31 32; do
  OUT="output/msjs_dp_T${T}.json"
  DONE="output/msjs_dp_T${T}.done"
  if [ -f "$DONE" ]; then echo "SKIP T=$T"; continue; fi
  echo "RUN T=$T $(date -u +%T)"
  node scripts/dc_dp_multiset.js "$T" "$T" > "$OUT" 2>>output/msjs_dp_T29_32.err
  rc=$?
  if [ $rc -eq 0 ] && [ -s "$OUT" ] && jq -e "(.[\"$T\"].blocks | tonumber) > 0" "$OUT" >/dev/null 2>&1; then
    echo "DONE T=$T blocks=$(jq -r ".[\"$T\"].blocks" "$OUT")"
    touch "$DONE"
  else
    echo "FAIL T=$T rc=$rc"
  fi
done
echo "ALLDONE ms_ext $(date -u +%FT%TZ)"
