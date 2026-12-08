#!/bin/bash
# T=13 full-verify driver (resume-safe). Usage: fv13_driver.sh <A|B>
set -u
cd /home/user/knowledge/kyouen-research/_thin-excl3c-20261208/work
SIDE="$1"
case "$SIDE" in
  A) LIST="7 7
7 8
8 7
6 6
9 9
6 9
9 6
5 7
7 5
5 9
9 5
5 5" ;;
  B) LIST="8 8
8 9
9 8
7 9
9 7
6 7
7 6
6 8
8 6
5 8
8 5
5 6
6 5" ;;
  *) echo "bad side"; exit 2 ;;
esac
echo "START $(date -u +%FT%TZ) side=$SIDE pid=$$"
while read -r R S; do
  [ -z "$R" ] && continue
  DONE="output/fv13_sub_${R}_${S}.done"
  OUT="output/fv13_sub_${R}_${S}.json"
  if [ -f "$DONE" ]; then echo "SKIP $R $S"; continue; fi
  echo "RUN $R $S $(date -u +%T)"
  node scripts/dc_block_fullverify.js 13 "$R" "$S" > "$OUT" 2>>output/fv13_sub.err
  rc=$?
  if [ $rc -eq 0 ] && [ -s "$OUT" ] && jq -e '.matrices > 0' "$OUT" >/dev/null 2>&1; then
    echo "DONE $R $S rc=0 $(jq -c '{blocks,matrices,failByWhy,witnessCount}' "$OUT")"
    touch "$DONE"
  else
    echo "FAIL $R $S rc=$rc"
  fi
done <<< "$LIST"
echo "ALLDONE side=$SIDE $(date -u +%FT%TZ)"
