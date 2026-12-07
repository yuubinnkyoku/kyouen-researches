#!/bin/bash
# Resumable driver for the 2-D case split |S n T| = j x |S n U| = j'
# (j, j' = 0..9) of n10_ge20_cuts.cnf. All-UNSAT over the 100 sub-CNFs
# proves the base instance UNSAT => K_10 <= 19 (conditional on the
# published X1/X2 complete enumerations). Same record discipline as the
# 1-D driver: n10_split2d_records.jsonl, one line per finished run;
# SAT/UNSAT keys skipped on resume, INDET at the same CAP skipped.
# kissat is exec'd from /tmp (knowledge mount is FUSE, no exec).
set -u
cd "$(dirname "$0")"
KIT="$(dirname "$0")"
KS=/tmp/kissat-n10-split2d
cp "$KIT/kissat-4.0.4-linux-amd64" "$KS" || { echo "kissat copy failed"; exit 1; }
chmod +x "$KS" || { echo "kissat chmod failed"; exit 1; }
want_md5="3a5eba830aa6008a604fcc9bbe99a325"
got_md5=$(md5sum "$KS" | awk '{print $1}')
[ "$got_md5" = "$want_md5" ] || { echo "kissat md5 mismatch: $got_md5"; exit 1; }
"$KS" --version > /dev/null 2>&1 || { echo "kissat not executable rc=$?"; exit 1; }
CAP=${CAP:-1800}
REC=n10_split2d_records.jsonl
python3 split2d_ge20cuts.py > split2d_gen_stdout.log 2>&1 || { echo "2d split generation failed"; exit 1; }
for j in $(seq 0 9); do
for jp in $(seq 0 9); do
  key="tj${j}u${jp}"
  rec=$(grep -s "\"key\":\"$key\"," "$REC")
  if [ -n "$rec" ]; then
    echo "$rec" | grep -s -q '"result":"\(SAT\|UNSAT\)"' && continue
    echo "$rec" | grep -s -q "\"cap\":$CAP," && continue
  fi
  cnf="n10_ge20_cuts_${key}.cnf"; log="n10_ge20_cuts_${key}.txt"
  md5=$(md5sum "$cnf" | awk '{print $1}')
  t0=$(date +%s.%N)
  timeout "$CAP" "$KS" "$cnf" > "$log" 2>&1
  rc=$?
  [ "$rc" = "126" ] || [ "$rc" = "127" ] && { echo "EXEC_FAILURE $key rc=$rc"; exit 1; }
  t1=$(date +%s.%N)
  sec=$(echo "$t1 $t0" | awk '{printf "%.1f", $1-$2}')
  conf=$(grep -a -E "^c conflicts" "$log" | tail -1 | awk '{print $3}')
  res=INDET; [ "$rc" = "10" ] && res=SAT; [ "$rc" = "20" ] && res=UNSAT
  echo "{\"key\":\"$key\",\"cnf_md5\":\"$md5\",\"cap\":$CAP,\"kissat\":{\"result\":\"$res\",\"rc\":$rc,\"conflicts\":${conf:-null},\"sec\":$sec},\"date\":\"$(date -u +%FT%TZ)\"}" >> "$REC"
  [ "$res" = "SAT" ] && echo "SAT_FOUND $key $(date -u +%FT%TZ)"
done
done
echo "N10_SPLIT2D_DONE cap=$CAP $(date -u +%FT%TZ)"
