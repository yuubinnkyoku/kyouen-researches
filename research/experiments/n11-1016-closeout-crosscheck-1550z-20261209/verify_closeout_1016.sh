#!/usr/bin/env bash
# Independent third-party structural cross-check: 1016 lane FULL CLASS
# rows r2166..r2220 (55 rows, closeout edition). Generic per-row checks from
# primary raws; NO verdict expectations hardcoded -- pinned primaries, the
# r2175 third expectation and the forward-dup map are read from the PINNED
# predictions file (itself sha256-pinned here, P5), and the 12-pair forward
# dup map is RE-DERIVED from the pinned worklist (S3) instead of trusted.
# PUBLISHED BEFORE r2175-third..r2220 completion (script-first policy,
# 9df5d2ad / ce00c8fe / d4097ba8 precedent). Re-run after lane completion
# for the full closeout; runnable mid-lane (pending rows print STATE, not
# FAIL). Pinned primaries r2173/r2175 were independently cross-verified
# against the published 1445Z census raw-done-snapshot (d2d2b3b0) at
# authoring time; the 12 pinned partner rows were cross-verified to sit
# inside their stated partner classes' row ranges in class-planner.csv.
set -u
export LC_ALL=C
ROOT=/home/user/knowledge/kyouen-research
LANE=$ROOT/_n11-172nd-class1016-lane
OUT=$LANE/output
WL=$LANE/input/probe-worklist.csv
PRED=$OUT/dup-partner-predictions-1016.txt
PRED_SHA=315ff084edd29a979c011172395c03b55728208ee2019df20cf2348ac09f4b59
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: $2"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "expected [$2] got [$3]"; fi; }
TMP="${TMPDIR:-/tmp}/verify-closeout-1016.$$"
rm -rf "$TMP" 2>/dev/null
mkdir -p "$TMP" || { echo "FAIL tmpdir :: cannot create $TMP"; exit 1; }

echo "== P-block pins"
chk "P1.host_bin" "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" "$(sha256sum "$LANE/bin/host_bin" | cut -d' ' -f1)"
chk "P2.third_impl" "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" "$(sha256sum "$LANE/third/third_impl.js" | cut -d' ' -f1)"
chk "P3.worklist" "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa" "$(sha256sum "$WL" | cut -d' ' -f1)"
chk "P4.k18-input" "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629" "$(sha256sum "$LANE/input/k18.input.csv" | cut -d' ' -f1)"
chk "P5.predictions-pin" "$PRED_SHA" "$(sha256sum "$PRED" | cut -d' ' -f1)"
chk "P6.k18cal-gate-ok" "ok" "$(cat "$OUT/k18cal.gate.ok" 2>/dev/null)"
kal=$(cat "$OUT/k18cal.third.txt" 2>/dev/null || true)
if [ -n "$kal" ]; then
  # exact value inherited from the 5746 lane's published calibration pin
  # (d4097ba8 P7, cut -d, -f1-8 there): both lanes share byte-identical
  # engine+input pins (P2/P4), so the deterministic calibration must agree.
  chk "P7.k18cal-third-exact" "third,k18cal,5,88,88,2,3206199,1825665" "$(cut -d, -f1-8 "$OUT/k18cal.third.txt")"
  K5746=$ROOT/_n11-216th-class5746-lane/output/k18cal.third.txt
  if [ -s "$K5746" ]; then
    chk "P7.k18cal-third-fleet-identical-5746" "same" "$(diff -q "$OUT/k18cal.third.txt" "$K5746" >/dev/null 2>&1 && echo same || echo differs)"
  else
    echo "STATE P7.k18cal-third 5746-lane calibration file absent; cross-lane identity check skipped"
  fi
else
  echo "STATE P7.k18cal-third absent (no calibration file on this lane; exact pin deferred to a mount session)"
fi
chk "P8.segment-55-rows-class1016" "55" "$(awk -F, '$1>=2166&&$1<=2220&&$6==1016' "$WL" | wc -l | awk '{print $0+0}')"
chk "P9.worklist-total-rows" "63758" "$(awk 'NR>1' "$WL" | wc -l | awk '{print $0+0}')"
chk "P10.worklist-unique-keys" "59962" "$(awk -F, 'NR>1{print $3":"$4}' "$WL" | sort -u | wc -l | awk '{print $0+0}')"

echo "== T-block generic per-row (r2166..r2220)"
for row in $(seq 2166 2220); do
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

echo "== S-block pinned expectations (read from the pinned predictions file)"
# S1: pinned primaries with gate + third -- must match lane raws byte-exact
while read -r row g1 g2 g3 t1 t2 t3 tsuf; do
  chk "S1.$row.gate-done" "$g1 $g2 $g3" "$(cat "$OUT/r$row.done" 2>/dev/null)"
  chk "S1.$row.third-done" "$t1 $t2 $t3 $tsuf" "$(cat "$OUT/r$row.third.done" 2>/dev/null)"
done < <(sed -n 's/^r\([0-9]\+\): gate \([0-9]\+ [0-9]\+ [0-9]\+\) + third \([0-9]\+ [0-9]\+ [0-9]\+ pair-identical\)$/\1 \2 \3/p' "$PRED")
# S2: pinned gate-only primary (r2175) with a pinned third expectation
while read -r row g1 g2 g3 texp; do
  chk "S2.$row.gate-done" "$g1 $g2 $g3" "$(cat "$OUT/r$row.done" 2>/dev/null)"
  td=$(cat "$OUT/r$row.third.done" 2>/dev/null || true)
  if [ -z "$td" ]; then
    echo "STATE r$row third PENDING (pin expects $texp pair-identical)"
  else
    vexp=$(echo "$texp" | sed 's/WIN(1)/1/; s/LOSS(2)/2/')
    tres=$(echo "$td" | awk '{print $1}')
    chk "S2.$row.third-verdict-vs-pin" "$vexp" "$tres"
    chk "S2.$row.third-suffix" "pair-identical" "$(echo "$td" | awk '{print $4}')"
    echo "STATE r$row pinned-third verdict=$tres (pin expected $texp)"
  fi
done < <(sed -n 's/^r\([0-9]\+\): gate \([0-9]\+ [0-9]\+ [0-9]\+\) (third pending; expect \(WIN(1)\|LOSS(2)\) pair-identical.*$/\1 \2 \3/p' "$PRED")
# S3: forward-dup map re-derivation from the pinned worklist (never trust the
# comment: recompute every same-key partner of rows 2166..2220 and compare)
grep '^#' "$PRED" | grep -oE 'r[0-9]+=r[0-9]+\([0-9]+\)' | sed 's/^r//; s/=r/ /; s/(/ /; s/)//' | sort -n > "$TMP/pinned-map.txt"
chk "S3.pinned-map-count" "12" "$(wc -l < "$TMP/pinned-map.txt" | awk '{print $0+0}')"
awk -F, 'NR>1{
  k=$3":"$4; key[$1]=k; cls[$1]=$6; mem[k]=mem[k]" "$1;
  if($1>=2166&&$1<=2220) seg[$1]=1
} END{
  for(r in seg){
    m=split(mem[key[r]],a," ");
    for(i=1;i<=m;i++){ p=a[i]; if(p!=r){ d=(p<2166)?"B":((p<=2220)?"I":"F"); print r, p, cls[p], d } }
  }
}' "$WL" | sort -n > "$TMP/derived-map.txt"
chk "S3.forward-pairs" "12" "$(awk '$4=="F"' "$TMP/derived-map.txt" | wc -l | awk '{print $0+0}')"
chk "S3.backward-pairs" "0" "$(awk '$4=="B"' "$TMP/derived-map.txt" | wc -l | awk '{print $0+0}')"
chk "S3.intra-pairs" "0" "$(awk '$4=="I"' "$TMP/derived-map.txt" | wc -l | awk '{print $0+0}')"
awk '$4=="F"{print $1, $2, $3}' "$TMP/derived-map.txt" | sort -n > "$TMP/derived-F.txt"
awk '{print $1, $2, $3}' "$TMP/pinned-map.txt" | sort -n > "$TMP/pinned-F.txt"
if diff -q "$TMP/derived-F.txt" "$TMP/pinned-F.txt" >/dev/null 2>&1; then
  pass "S3.map-exact-vs-pin"
else
  fail "S3.map-exact-vs-pin" "derived forward map differs from pinned comment map"
  diff "$TMP/pinned-F.txt" "$TMP/derived-F.txt" | head -20
fi
rm -rf "$TMP"

echo "SUMMARY CLOSEOUT1016_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
