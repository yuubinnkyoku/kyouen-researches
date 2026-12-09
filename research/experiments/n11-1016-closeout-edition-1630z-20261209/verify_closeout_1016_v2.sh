#!/usr/bin/env bash
# Independent third-party structural cross-check: 1016 lane FULL CLASS
# rows r2166..r2220 (55 rows). CLOSEOUT EDITION (v2) of the pinned
# second-implementation cross-check: identical logic to the mid-lane
# edition verify_closeout_1016.sh (40de04d3, git blob a91f22b1..., mid-lane
# run on real raws CLOSEOUT1016_OK=144 BAD=3 x2 byte-identical) EXCEPT for
# the two fixes pinned by the addendum 91f89cea
# (n11-1016-dup-predictions-addendum-1605z-20261209.md, sha256
# 0f95aadb46130f24d5240cebd8c866d396fe4bd525220075ca43e8cfc920ab02):
#   FINDING 1 -> S3 expects the 13th forward-dup pair r2198=r32524(1088)
#     (key 1297071877054791808:8, legal 94, shared by THREE rows
#     r2198/r32524/r44971), appended to the base 12-pair comment map.
#   FINDING 2 -> P7 fleet-identity compares WALL-EXCLUDED calibration
#     (cut -d, -f1-8,10-; field 9 is the nondeterministic wall), matching
#     the T7 pair-identity convention, instead of the whole-file diff.
# Plus a new S4 closeout-completeness block (pending/inflight rows must be
# 0 once the lane log shows LANE1016_DONE; gate-done and third-done must
# be 55). PUBLISHED SCRIPT-FIRST BEFORE LANE1016_DONE (9df5d2ad /
# ce00c8fe / d4097ba8 / 40de04d3 precedent): this script's own git blob is
# the preregistration of the 13-pair expectation. Runnable mid-lane
# (pending rows print STATE, not FAIL; S4 degrades to a STATE line when
# no LANE1016_DONE line is found). NO verdict expectations hardcoded:
# pinned primaries and the r2175 third expectation are read from the
# PINNED predictions file (itself sha256-pinned here, P5); the forward-dup
# map is RE-DERIVED from the pinned worklist (S3) instead of trusted.
set -u
export LC_ALL=C
ROOT=/home/user/knowledge/kyouen-research
LANE=$ROOT/_n11-172nd-class1016-lane
OUT=$LANE/output
WL=$LANE/input/probe-worklist.csv
PRED=$OUT/dup-partner-predictions-1016.txt
PRED_SHA=315ff084edd29a979c011172395c03b55728208ee2019df20cf2348ac09f4b59
ADD=$ROOT/research/experiments/n11-1016-dup-predictions-addendum-1605z-20261209.md
ADD_SHA=0f95aadb46130f24d5240cebd8c866d396fe4bd525220075ca43e8cfc920ab02
OK=0; BAD=0
PEND=0; INFL=0; GDONE=0; TDONE=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: $2"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "expected [$2] got [$3]"; fi; }
TMP="${TMPDIR:-/tmp}/verify-closeout-1016-v2.$$"
rm -rf "$TMP" 2>/dev/null
mkdir -p "$TMP" || { echo "FAIL tmpdir :: cannot create $TMP"; exit 1; }

echo "== P-block pins"
chk "P1.host_bin" "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" "$(sha256sum "$LANE/bin/host_bin" | cut -d' ' -f1)"
chk "P2.third_impl" "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" "$(sha256sum "$LANE/third/third_impl.js" | cut -d' ' -f1)"
chk "P3.worklist" "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa" "$(sha256sum "$WL" | cut -d' ' -f1)"
chk "P4.k18-input" "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629" "$(sha256sum "$LANE/input/k18.input.csv" | cut -d' ' -f1)"
chk "P5.predictions-pin" "$PRED_SHA" "$(sha256sum "$PRED" | cut -d' ' -f1)"
# P11: the addendum that pinned the 13th pair and this edition's P7 fix.
# Best-effort: the repo checkout on the execution host may lag main; the
# 13-pair expectation itself is hardcoded in S3 below (script-first), so
# verification does not depend on the checkout state.
if [ -f "$ADD" ]; then
  chk "P11.addendum-pin" "$ADD_SHA" "$(sha256sum "$ADD" | cut -d' ' -f1)"
else
  echo "STATE P11.addendum absent from the repo checkout (git pull main; S3 below carries the 13th-pair expectation itself)"
fi
chk "P6.k18cal-gate-ok" "ok" "$(cat "$OUT/k18cal.gate.ok" 2>/dev/null)"
kal=$(cat "$OUT/k18cal.third.txt" 2>/dev/null || true)
if [ -n "$kal" ]; then
  # exact value inherited from the 5746 lane's published calibration pin
  # (d4097ba8 P7): both lanes share byte-identical engine+input pins
  # (P2/P4), so the deterministic calibration must agree.
  chk "P7.k18cal-third-exact" "third,k18cal,5,88,88,2,3206199,1825665" "$(cut -d, -f1-8 "$OUT/k18cal.third.txt")"
  K5746=$ROOT/_n11-216th-class5746-lane/output/k18cal.third.txt
  if [ -s "$K5746" ]; then
    # CLOSEOUT-EDITION FIX (addendum FINDING 2): field 9 is the
    # nondeterministic wall (23.71 on the 1016 lane vs 36.52 on 5746 at the
    # mid-lane run); compare wall-excluded, fields 1-8,10-, like T7.
    if diff -q <(cut -d, -f1-8,10- "$OUT/k18cal.third.txt") <(cut -d, -f1-8,10- "$K5746") >/dev/null 2>&1; then
      pass "P7.k18cal-third-fleet-identical-5746-wall-excluded"
    else
      fail "P7.k18cal-third-fleet-identical-5746-wall-excluded" "deterministic fields (1-8,10-) differ from the 5746 lane calibration"
    fi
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
  if [ -z "$gd" ]; then echo "STATE r$row PENDING (driver has not reached)"; PEND=$((PEND+1)); continue; fi
  GDONE=$((GDONE+1))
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
  if [ -z "$td" ]; then echo "STATE r$row INFLIGHT (gate done, third in flight)"; INFL=$((INFL+1)); continue; fi
  TDONE=$((TDONE+1))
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
# NOTE (recorded for the closeout kit, not a FAIL, per the reclaim claim
# b22b3613): r2175's actual third came in at LOSS(2) @2,936,119 @15M
# pair-identical (third/gate ratio 1.139), below the pin's node-range
# clause (~3.0-3.1M, family ratio 1.18-1.21). The predictions file pins
# verdict + pair-identity only, so S2 above is the operative check.
echo "NOTE S2.r2175 third node-range clause (~3.0-3.1M @15M) recorded as MISSED by the actual third per the reclaim claim b22b3613; verdict-level pin unaffected (see kit README)"
# S3: forward-dup map re-derivation from the pinned worklist (never trust
# the comment: recompute every same-key partner of rows 2166..2220 and
# compare). CLOSEOUT EDITION: the base 12-pair comment map is SUPPLEMENTED
# by the addendum's 13th pair r2198=r32524(1088) (pinned BEFORE r2198 was
# measured, 91f89cea); the merged 13-pair map is the pinned expectation.
grep '^#' "$PRED" | grep -oE 'r[0-9]+=r[0-9]+\([0-9]+\)' | sed 's/^r//; s/=r/ /; s/(/ /; s/)//' | sort -n > "$TMP/pinned-map.txt"
chk "S3.pinned-map-count-base" "12" "$(wc -l < "$TMP/pinned-map.txt" | awk '{print $0+0}')"
echo "2198 32524 1088" >> "$TMP/pinned-map.txt"
sort -n "$TMP/pinned-map.txt" -o "$TMP/pinned-map.txt"
chk "S3.merged-map-count" "13" "$(wc -l < "$TMP/pinned-map.txt" | awk '{print $0+0}')"
awk -F, 'NR>1{
  k=$3":"$4; key[$1]=k; cls[$1]=$6; mem[k]=mem[k]" "$1;
  if($1>=2166&&$1<=2220) seg[$1]=1
} END{
  for(r in seg){
    m=split(mem[key[r]],a," ");
    for(i=1;i<=m;i++){ p=a[i]; if(p!=r){ d=(p<2166)?"B":((p<=2220)?"I":"F"); print r, p, cls[p], d } }
  }
}' "$WL" | sort -n > "$TMP/derived-map.txt"
chk "S3.forward-pairs" "13" "$(awk '$4=="F"' "$TMP/derived-map.txt" | wc -l | awk '{print $0+0}')"
chk "S3.backward-pairs" "0" "$(awk '$4=="B"' "$TMP/derived-map.txt" | wc -l | awk '{print $0+0}')"
chk "S3.intra-pairs" "0" "$(awk '$4=="I"' "$TMP/derived-map.txt" | wc -l | awk '{print $0+0}')"
# triple-key structure (addendum FINDING 1): r2198's key is shared by
# exactly two forward partners, r32524 (class 1088) and r44971 (class 1054)
n2198=$(awk '$1==2198{printf "%s(%s) ", $2, $3}' "$TMP/derived-map.txt")
chk "S3.triple-key-r2198-partners" "32524(1088) 44971(1054) " "$n2198"
awk '$4=="F"{print $1, $2, $3}' "$TMP/derived-map.txt" | sort -n > "$TMP/derived-F.txt"
awk '{print $1, $2, $3}' "$TMP/pinned-map.txt" | sort -n > "$TMP/pinned-F.txt"
if diff -q "$TMP/derived-F.txt" "$TMP/pinned-F.txt" >/dev/null 2>&1; then
  pass "S3.map-exact-vs-pin"
else
  fail "S3.map-exact-vs-pin" "derived forward map differs from the merged pinned map (base 12 + addendum 13th)"
  diff "$TMP/pinned-F.txt" "$TMP/derived-F.txt" | head -20
fi
# S4: closeout completeness -- operative once the lane log shows
# LANE1016_DONE (best-effort log discovery; degrades to STATE mid-lane)
LOG=""
for cand in "$OUT/lane1016.log" "$LANE/lane1016.log"; do
  if [ -s "$cand" ]; then LOG="$cand"; break; fi
done
if [ -n "$LOG" ] && grep -q "LANE1016_DONE" "$LOG"; then
  chk "S4.closeout-pending-zero" "0" "$PEND"
  chk "S4.closeout-inflight-zero" "0" "$INFL"
  chk "S4.closeout-gate-done-55" "55" "$GDONE"
  chk "S4.closeout-third-done-55" "55" "$TDONE"
  echo "STATE S4 LANE1016_DONE found in $LOG; completeness enforced"
else
  echo "STATE S4.closeout-completeness LANE1016_DONE line not found (mid-lane run or lane log absent); PENDING=$PEND INFLIGHT=$INFL gate-done=$GDONE third-done=$TDONE recorded"
fi
rm -rf "$TMP"

echo "SUMMARY CLOSEOUT1016V2_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
