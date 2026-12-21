#!/bin/bash
# Py multiset extension: T=29..32 (N(31)..N(34)) independent cross-check, resume-safe.
set -u
cd /home/user/knowledge/kyouen-research/_thin-excl3c-20261208/work
echo "START $(date -u +%FT%TZ) py_ms_ext pid=$$"
for T in 29 30 31 32; do
  OUT="output/py_ms_T${T}.json"
  DONE="output/py_ms_T${T}.done"
  if [ -f "$DONE" ]; then echo "SKIP T=$T"; continue; fi
  echo "RUN T=$T $(date -u +%T)"
  python3 scripts/dc_dp_multiset.py "$T" "$T" > "$OUT" 2>>output/py_ms_T29_32.err
  rc=$?
  if [ $rc -eq 0 ] && [ -s "$OUT" ] && jq -e "(.[\"$T\"].blocks > 0)" "$OUT" >/dev/null 2>&1; then
    echo "PYDONE T=$T blocks=$(jq -r ".[\"$T\"].blocks" "$OUT")"
    touch "$DONE"
    echo "PYDONE T=$T" >> output/py_ms_T29_32.log
  else
    echo "FAIL T=$T rc=$rc"
  fi
done
echo "PYALLDONE2932" >> output/py_ms_T29_32.log
echo "ALLDONE py_ms_ext $(date -u +%FT%TZ)"
