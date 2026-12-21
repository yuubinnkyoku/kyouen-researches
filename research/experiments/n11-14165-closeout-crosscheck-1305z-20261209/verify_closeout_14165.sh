#!/usr/bin/env bash
# Independent third-party structural cross-check: 14165 lane FULL CLASS
# rows r5796..r5853 (58 rows, closeout edition). Generic per-row checks from
# primary raws; no verdict expectations hardcoded (dup obligations carry
# their own pinned kits). PUBLISHED BEFORE r5846..r5853 completion
# (script-first policy). Re-run after lane completion for full closeout.
set -u
ROOT=/home/user/knowledge/kyouen-research
OUT=$ROOT/_n11-176th-class14165-lane/output
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: $2"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "expected [$2] got [$3]"; fi; }

for row in 5796 5797 5798 5799 5800 5801 5802 5803 5804 5805 5806 5807 5808 5809 5810 5811 5812 5813 5814 5815 5816 5817 5818 5819 5820 5821 5822 5823 5824 5825 5826 5827 5828 5829 5830 5831 5832 5833 5834 5835 5836 5837 5838 5839 5840 5841 5842 5843 5844 5845 5846 5847 5848 5849 5850 5851 5852 5853; do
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
echo "SUMMARY CLOSEOUT14165_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
