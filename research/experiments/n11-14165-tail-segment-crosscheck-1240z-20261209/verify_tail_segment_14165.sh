#!/usr/bin/env bash
# Independent third-party structural cross-check: 14165 lane TAIL segment
# rows r5835..r5845 (the rows completed AFTER the 1050Z inflight preverify
# snapshot boundary r5912-r5962, plus the in-flight tail).
# Generic per-row checks from primary raws; no verdict expectations hardcoded
# (dup obligations carry their own pinned kits: verify_dup_closure2.sh etc).
# PUBLISHED BEFORE r5968/r5969 completion (script-first policy).
set -u
ROOT=/home/user/knowledge/kyouen-research
OUT=$ROOT/_n11-176th-class14165-lane/output
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: $2"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "expected [$2] got [$3]"; fi; }

for row in 5835 5836 5837 5838 5839 5840 5841 5842 5843 5844 5845; do
  echo "-- row r$row"
  gd=$(cat "$OUT/r$row.done" 2>/dev/null || true)
  if [ -z "$gd" ]; then echo "STATE r$row PENDING (driver has not reached)"; continue; fi
  res=$(echo "$gd" | awk '{print $1}'); bud=$(echo "$gd" | awk '{print $3}')
  chk "T1.$row.done-format" "3" "$(echo "$gd" | awk '{print NF}')"
  # T2/T3: at max budget, exactly 4 passes, node-exact single line
  maxb=$(grep -h "^replay," "$OUT"/r$row.*.pp*.out 2>/dev/null | awk -F, '{print $6}' | sort -n | tail -1)
  cmax=$(grep -h "^replay," "$OUT"/r$row.*.pp*.out 2>/dev/null | awk -F, -v b="$maxb" '$6==b' | wc -l | awk '{print $0+0}')
  nmax=$(grep -h "^replay," "$OUT"/r$row.*.pp*.out 2>/dev/null | awk -F, -v b="$maxb" '$6==b' | awk -F, '{print $4","$5","$6","$7","$8}' | sort -u | wc -l | awk '{print $0+0}')
  chk "T2.$row.gate-4pass-at-max-budget" "4" "$cmax"
  chk "T3.$row.gate-node-exact-at-max" "1" "$nmax"
  # T4: .done consistent with max-budget replay (result nodes budget)
  doneline=$(grep -h "^replay," "$OUT"/r$row.*.pp*.out 2>/dev/null | awk -F, -v b="$maxb" '$6==b' | head -1 | awk -F, '{print $7" "$8" "$6}')
  chk "T4.$row.done-vs-replay" "$gd" "$doneline"
  # T5: escalation budgets are 4-pass node-exact INDET runlimit
  for lb in $(grep -h "^replay," "$OUT"/r$row.*.pp*.out 2>/dev/null | awk -F, -v b="$maxb" '$6<b{print $6}' | sort -u); do
    lcount=$(grep -h "^replay," "$OUT"/r$row.*.pp*.out 2>/dev/null | awk -F, -v b="$lb" '$6==b' | wc -l | awk '{print $0+0}')
    luniq=$(grep -h "^replay," "$OUT"/r$row.*.pp*.out 2>/dev/null | awk -F, -v b="$lb" '$6==b' | awk -F, '{print $7","$8}' | sort -u | wc -l | awk '{print $0+0}')
    lval=$(grep -h "^replay," "$OUT"/r$row.*.pp*.out 2>/dev/null | awk -F, -v b="$lb" '$6==b' | head -1 | awk -F, '{print $7" "$8}')
    chk "T5.$row.esc-$lb-4pass" "4" "$lcount"
    chk "T5.$row.esc-$lb-node-exact" "1" "$luniq"
    chk "T5.$row.esc-$lb-indef" "0 $lb" "$lval"
  done
  # T6: pp err files empty
  errsum=$(wc -c "$OUT"/r$row.*.pp*.err 2>/dev/null | awk '{s+=$1} END{print s+0}')
  chk "T6.$row.pp-err-empty" "0" "$errsum"
  # third
  td=$(cat "$OUT/r$row.third.done" 2>/dev/null || true)
  if [ -z "$td" ]; then echo "STATE r$row INFLIGHT (gate done, third in flight)"; continue; fi
  # T7: third A/B at max cap node-identical (id/wall excluded); B exists iff A decisive
  maxcap=$(ls "$OUT" | grep "^r$row\.third\.[AB]\." | cut -d. -f4 | sort -n | tail -1)
  a=$(awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$OUT/r$row.third.A.$maxcap" 2>/dev/null)
  b=$(awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$OUT/r$row.third.B.$maxcap" 2>/dev/null)
  tres=$(echo "$a" | awk -F, '{print $5}'); tnod=$(echo "$a" | awk -F, '{print $6}')
  if [ -n "$b" ]; then
    chk "T7.$row.third-AB-identical@$maxcap" "$a" "$b"
  else
    chk "T7.$row.no-B-expected-indef@$maxcap" "0" "$tres"
  fi
  # T8: .third.done prefix consistent with A run; suffix pair-identical or indef
  tpre=$(echo "$td" | awk '{print $1" "$2" "$3}')
  tsuf=$(echo "$td" | awk '{print $4}')
  chk "T8.$row.third-done-prefix" "$tres $tnod $maxcap" "$tpre"
  if [ "$tres" = "1" ] || [ "$tres" = "2" ]; then
    chk "T8.$row.third-done-suffix" "pair-identical" "$tsuf"
    # T9: two-impl agreement
    chk "T9.$row.two-impl-agreement" "$tres" "$res"
    echo "STATE r$row CLOSED (gate $res == third $tres decisive; 4/4 node-exact + pair-identical)"
  else
    chk "T8.$row.third-indef-nodes" "$((maxcap+1))" "$tnod"
    chk "T9.$row.third-indef-format" "indef" "$tsuf"
    echo "STATE r$row TWO-IMPL-OPEN (gate $res decisive @$maxb, third indef @$maxcap; external battery path)"
  fi
done
echo "SUMMARY TAILSEGMENT_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
