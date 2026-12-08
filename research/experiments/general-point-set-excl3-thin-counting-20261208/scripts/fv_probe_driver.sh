#!/bin/bash
# Generic full-verify probe driver: fv_probe_driver.sh <T> <tag> "<R S> <R S> ..."
# Resume-safe via done markers output/fv<T>_<tag>_<R>_<S>.done
set -u
cd /home/user/knowledge/kyouen-research/_thin-excl3c-20261208/work
T="$1"; TAG="$2"; shift 2
echo "START $(date -u +%FT%TZ) T=$T tag=$TAG pid=$$"
for pair in "$@"; do
  R=${pair% *}; S=${pair#* }
  DONE="output/fv${T}_${TAG}_${R}_${S}.done"
  OUT="output/fv${T}_${TAG}_${R}_${S}.json"
  if [ -f "$DONE" ]; then echo "SKIP $R $S"; continue; fi
  echo "RUN $R $S $(date -u +%T)"
  node scripts/dc_block_fullverify.js "$T" "$R" "$S" > "$OUT" 2>>output/fv${T}_${TAG}.err
  rc=$?
  if [ $rc -eq 0 ] && [ -s "$OUT" ] && jq -e '.matrices >= 0' "$OUT" >/dev/null 2>&1; then
    echo "DONE $R $S $(jq -c '{blocks,matrices,failByWhy,witnessCount}' "$OUT")"
    touch "$DONE"
  else
    echo "FAIL $R $S rc=$rc"
  fi
done
echo "ALLDONE T=$T tag=$TAG $(date -u +%FT%TZ)"
