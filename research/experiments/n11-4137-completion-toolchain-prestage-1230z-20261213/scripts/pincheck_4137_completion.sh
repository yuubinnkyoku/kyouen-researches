#!/bin/bash
# pincheck_4137_completion.sh -- run AFTER LANE4137_DONE (queue complete:
# 56 .done + 56 .third.done). 4137-specific obligations (lane README + 1050z
# staged-lanes re-audit kit 9c4d605a):
#   BACKWARD cache-sourced pin: r2317 = r350 (class 5830). Ledger says
#     WIN(1) via r544end.cache (s5verdict,4035788216077389824,0,5,1,9505485;
#     cache third pair 11,092,888/11,092,888 identical). The lane's fresh
#     gate+third is the FIRST full battery measurement of this key:
#     result=1 -> CORROBORATED; result=2 -> WIN/LOSS CONFLICT (immediate
#     flag, merge-conflict rule); indef -> 60M escalation candidate.
#   FORWARD dup: r2328 = r7026 (partner unmeasured at staging). When r2328
#     is measured here the pin ARMs: r7026 must later reproduce these
#     node-exact values at the same caps (r1717 precedent).
#   WIN-form rows get the node-ratio band check (~1.185, 20423 r6921
#     precedent; 4137 in-band precedents r2285 1.1812 / r2287 1.1930).
#   Residue enumeration (rows unresolved at the lane's 30M protocol cap):
#     r2281 gate-indef-30m -- RESOLVED side 60M by the 0822z-0900z kit
#       (gate 4/4 result=1 @30,929,258 + third A/B result=1 @36,424,190
#       pair-identical; n11-4137-r2281-winform-60m-escalation-0900z kit);
#     r2288 gate-indef-30m -- PENDING 60M escalation (r2281 precedent);
#     r2289 LOSS-form third-indef-30m -- PENDING third-60M battery;
#     r2292 WIN-form third-indef-30m -- PENDING third-60M battery
#       (1100z reclaim #3 re-dispatch 12:10Z, determinism re-check kit
#       to follow; 30M raws on mount intact per 1230z fleetwipe xcheck).
# AMENDMENT (1230z, 2026-12-13, pre-completion): (a) WIN/LOSS conflict on
#   r2317 now exits 2 so complete_4137.sh aborts before kit staging;
#   (b) residue enumeration is a DYNAMIC scan (any row with an indef
#   marker) so new INDET rows from the post-pre-stage run cannot be
#   missed; (c) r2280 added to known annotations (0840z kit resolved).
set -u
L=/home/user/knowledge/kyouen-research/_n11-174th-class4137-lane
O=$L/output
echo "=== pincheck 4137 completion $(date -u +%F' '%T)"
n=$(ls $O | grep -cE "^r[0-9]+\.done$"); t=$(ls $O | grep -cE "^r[0-9]+\.third\.done$")
echo "done_rows=$n third_done_rows=$t (expect 56/56)"
if [ "$n" != "56" ] || [ "$t" != "56" ]; then
  echo "NOT COMPLETE -- pincheck aborted (run again after LANE4137_DONE)"
  exit 1
fi
echo "=== backward cache-agreement pin r2317==r350 (class 5830)"
g=$(cat $O/r2317.done); th=$(cat $O/r2317.third.done)
echo "r2317: gate=[$g] third=[$th]"
case "$(echo $g | cut -d' ' -f1)" in
  1) echo "  -> CORROBORATED: fresh battery agrees with ledger WIN(1) (r544end.cache; cache gate @9,505,485, third pair 11,092,888)";;
  2) echo "  -> *** WIN/LOSS CONFLICT: ledger says WIN(1), lane measured LOSS(2) -- FLAG IMMEDIATELY (merge-conflict rule) ***"
     echo "PINCHECK_4137 CONFLICT_EXIT=2"; exit 2;;
  0) echo "  -> gate INDEF at lane cap: 60M escalation candidate before adjudication";;
  *) echo "  -> UNEXPECTED gate marker: $g";;
esac
echo "=== forward dup r2328==r7026"
g=$(cat $O/r2328.done); th=$(cat $O/r2328.third.done)
echo "r2328: gate=[$g] third=[$th]"
echo "  -> ARMED pin for r7026: partner must reproduce these node-exact values at the same caps (r1717 precedent)"
echo "=== WIN-form node-ratio check"
for f in $(ls $O | grep -E "^r[0-9]+\.done$"); do
  r=${f#r}; r=${r%.done}
  [ "$(cut -d' ' -f1 $O/$f)" = "1" ] || continue
  gn=$(awk '{print $2}' $O/$f)
  if [ -s $O/r${r}.third.done ] && [ "$(cut -d' ' -f1 $O/r${r}.third.done)" != "0" ]; then
    tn=$(awk '{print $2}' $O/r${r}.third.done)
    ratio=$(awk -v a=$tn -v b=$gn 'BEGIN{printf "%.4f", a/b}')
    echo "  WIN row r$r: gate=$gn third=$tn ratio=$ratio (band ~1.185; 60M-side rows compare against their battery kit values)"
  else
    echo "  WIN row r$r: gate=$gn third=INDEF-at-cap (60M third battery candidate: r2280/r2281/r2289/r2292 residue set)"
  fi
done
echo "=== residue enumeration (dynamic scan: every row with an indef marker at lane 30M cap)"
nres=0
for f in $(ls $O | grep -E "^r[0-9]+\.done$" | sort); do
  r=${f#r}; r=${r%.done}
  g=$(cut -d' ' -f1 $O/$f)
  tm=$(cat $O/r$r.third.done 2>/dev/null || echo NA)
  t=$(echo "$tm" | cut -d' ' -f1)
  if [ "$g" = "0" ] || [ "$t" = "0" ]; then
    echo "  r$r: gate=[$(cat $O/$f)] third=[$tm]"
    nres=$((nres+1))
  fi
done
echo "  dynamic scan found $nres residue row(s)"
echo "  known annotations: r2280 RESOLVED side-60M third battery (0840z kit n11-4137-r2280-winform-60m-third-battery; lane gate WIN(1) @25,791,918)"
echo "  r2281 RESOLVED side-60M (0900z kit: gate result=1 @30,929,258, third pair @36,424,190)"
echo "  r2288 PENDING gate-60M escalation (r2281 precedent: gate-indef-30m -> 60M, 2/2 resolved WIN)"
echo "  r2289 PENDING third-60M battery (LOSS-form, third runlimit:cap @30M)"
echo "  r2292 PENDING third-60M battery (WIN-form gate @26,006,514; 1100z re-dispatch kit to follow)"
echo "  rows NOT in the known list (e.g. new INDET rows from the post-pre-stage run) need their own 60M battery kits"
echo "PINCHECK_4137 END"
