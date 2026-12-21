#!/usr/bin/env bash
# Independent third-party structural cross-check: 14170 lane FULL CLASS
# rows r5912..r5969 (58 rows, closeout edition). Generic per-row checks from
# primary raws; no verdict expectations hardcoded (dup obligations carry
# their own pinned kits). PUBLISHED BEFORE r5968/r5969 completion
# (script-first policy). Re-run after lane completion for full closeout.
set -u
ROOT=/home/user/knowledge/kyouen-research
OUT=$ROOT/_n11-178th-class14170-lane/output
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: $2"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "expected [$2] got [$3]"; fi; }

for row in 5912 5913 5914 5915 5916 5917 5918 5919 5920 5921 5922 5923 5924 5925 5926 5927 5928 5929 5930 5931 5932 5933 5934 5935 5936 5937 5938 5939 5940 5941 5942 5943 5944 5945 5946 5947 5948 5949 5950 5951 5952 5953 5954 5955 5956 5957 5958 5959 5960 5961 5962 5963 5964 5965 5966 5967 5968 5969; do
  echo "-- row r$row"
  gd=$(cat "$OUT/r$row.done" 2>/dev/null || true)
  if [ -z "$gd" ]; then echo "STATE r$row PENDING (driver has not reached)"; continue; fi
  res=$(echo "$gd" | awk '{print $1}'); bud=$(echo "$gd" | awk '{print $3}')
  gdn=$(echo "$gd" | awk '{print $1" "$2" "$3}')
  gnf=$(echo "$gd" | awk '{print NF}'); gsuf=$(echo "$gd" | awk '{print $4}')
  if [ "$gnf" = "3" ]; then
    chk "T1.$row.done-format" "3" "$gnf"
  else
    chk "T1.$row.done-format-indef" "0 indef" "$res $gsuf"
  fi
  reps=$(grep -h "^replay," "$OUT"/r$row.*.pp*.out 2>/dev/null)
  maxb=$(echo "$reps" | awk -F, '{print $6}' | sort -n | tail -1)
  cmax=$(echo "$reps" | awk -F, -v b="$maxb" '$6==b' | wc -l | awk '{print $0+0}')
  nmax=$(echo "$reps" | awk -F, -v b="$maxb" '$6==b' | awk -F, '{print $4","$5","$6","$7","$8}' | sort -u | wc -l | awk '{print $0+0}')
  chk "T2.$row.gate-4pass-at-max-budget" "4" "$cmax"
  chk "T3.$row.gate-node-exact-at-max" "1" "$nmax"
  doneline=$(echo "$reps" | awk -F, -v b="$maxb" '$6==b' | head -1 | awk -F, '{print $7" "$8" "$6}')
  chk "T4.$row.done-vs-replay" "$gdn" "$doneline"
  for lb in $(echo "$reps" | awk -F, -v b="$maxb" '$6<b{print $6}' | sort -u); do
    lcount=$(echo "$reps" | awk -F, -v b="$lb" '$6==b' | wc -l | awk '{print $0+0}')
    luniq=$(echo "$reps" | awk -F, -v b="$lb" '$6==b' | awk -F, '{print $7","$8}' | sort -u | wc -l | awk '{print $0+0}')
    lval=$(echo "$reps" | awk -F, -v b="$lb" '$6==b' | head -1 | awk -F, '{print $7" "$8}')
    chk "T5.$row.esc-$lb-4pass" "4" "$lcount"
    chk "T5.$row.esc-$lb-node-exact" "1" "$luniq"
    chk "T5.$row.esc-$lb-indef" "0 $lb" "$lval"
  done
  errsum=$(wc -c "$OUT"/r$row.*.pp*.err 2>/dev/null | awk '{s+=$1} END{print s+0}')
  chk "T6.$row.pp-err-empty" "0" "$errsum"
  td=$(cat "$OUT/r$row.third.done" 2>/dev/null || true)
  if [ -z "$td" ]; then echo "STATE r$row INFLIGHT (gate done, third in flight)"; continue; fi
  maxcap=$(ls "$OUT" | grep "^r$row\.third\.[AB]\." | cut -d. -f4 | sort -n | tail -1)
  a=$(awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$OUT/r$row.third.A.$maxcap" 2>/dev/null)
  b=$(awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$OUT/r$row.third.B.$maxcap" 2>/dev/null)
  tres=$(echo "$a" | awk -F, '{print $5}'); tnod=$(echo "$a" | awk -F, '{print $6}')
  if [ -n "$b" ]; then
    chk "T7.$row.third-AB-identical@$maxcap" "$a" "$b"
  else
    chk "T7.$row.no-B-expected-indef@$maxcap" "0" "$tres"
  fi
  tpre=$(echo "$td" | awk '{print $1" "$2" "$3}')
  tsuf=$(echo "$td" | awk '{print $4}')
  chk "T8.$row.third-done-prefix" "$tres $tnod $maxcap" "$tpre"
  if [ "$tres" = "1" ] || [ "$tres" = "2" ]; then
    chk "T8.$row.third-done-suffix" "pair-identical" "$tsuf"
    chk "T9.$row.two-impl-agreement" "$tres" "$res"
    echo "STATE r$row CLOSED (gate $res == third $tres decisive; 4/4 node-exact + pair-identical)"
  else
    chk "T8.$row.third-indef-nodes" "$((maxcap+1))" "$tnod"
    chk "T9.$row.third-indef-format" "indef" "$tsuf"
    if [ "$res" = "0" ]; then
      echo "STATE r$row GATE-OPEN (full-INDET @$maxb; external 100M battery path)"
    else
      echo "STATE r$row TWO-IMPL-OPEN (gate $res decisive @$maxb, third indef @$maxcap; external battery path)"
    fi
  fi
done
echo "SUMMARY CLOSEOUT14170_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
