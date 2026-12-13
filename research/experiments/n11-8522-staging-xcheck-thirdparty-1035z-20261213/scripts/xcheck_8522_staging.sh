#!/bin/bash
# Third-party xcheck of the 8522 (229th) lane staging claims
# (research/log/2026-12-13-n11-8522-lane-staging-1000z.md, commit ad9e5206).
# Independent re-derivation from the pinned probe-worklist.csv
# (sha256 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa)
# + partner raw verification on the knowledge mount. stdlib only.
set -u
WL=/home/user/knowledge/kyouen-research/_n11-224th-class7791-lane/input/probe-worklist.csv
L14295=/home/user/knowledge/kyouen-research/_n11-199th-class14295-lane/output
L8956=/home/user/knowledge/kyouen-research/_n11-165th-class8956-lane/output
echo "pin_worklist_sha256 $(sha256sum "$WL" | cut -d' ' -f1)"
awk -F, 'NR>1 {print $1"\t"$3":"$4}' "$WL" > /tmp/xckeys.tsv
echo "worklist_rows $(wc -l < /tmp/xckeys.tsv)"
# 1. segment boundaries and class contiguity
awk -F, 'NR==6318 {print "boundary_row6317_class " $6}' "$WL"
awk -F, 'NR==6377 {print "boundary_row6376_class " $6}' "$WL"
awk -F, 'NR>=6319 && NR<=6376 {print $6}' "$WL" | sort -u | awk '{print "seg_class_uniq " $1}'
awk -F, 'NR>=6319 && NR<=6376 {c++} END {print "seg_rows " c}' "$WL"
# 2. legal range + hi=0 count
awk -F, 'NR>=6319 && NR<=6376 {print $5}' "$WL" | sort -n | awk 'NR==1{print "legal_min " $1} END{print "legal_max " $1}'
awk -F, 'NR>=6319 && NR<=6376 && $4==0 {c++} END {print "hi0_rows " c+0}' "$WL"
# 3. intra-segment dups
awk -F'\t' '$1>=6318 && $1<=6375' /tmp/xckeys.tsv | cut -f2 | sort | uniq -d | wc -l | awk '{print "intra_dup_keys " $1}'
# 4. dup-key cross checks (full worklist, string keys)
for r in 6322 6327 6369 6370 6371 6375; do
  k=$(awk -F'\t' -v r=$r '$1==r {print $2}' /tmp/xckeys.tsv)
  m=$(awk -F'\t' -v k="$k" '$2==k {printf "%s,",$1}' /tmp/xckeys.tsv | sed 's/,$//')
  lg=$(awk -F, -v r=$r 'NR>1 && $1==r {print $5}' "$WL")
  echo "dup r$r key=$k legal=$lg partners=$m"
done
# 5. partner classes
for r in 1843 1315 7601 8022 7847 23874; do
  awk -F, -v r=$r 'NR>1 && $1==r {print "partner_class r" r " " $6}' "$WL"
done
# 6. partner battery raws (armed backward pins)
for spec in "1843 $L14295" "1315 $L8956"; do
  set -- $spec; r=$1; L=$2
  echo "partner_raw r$r done $(cat $L/r${r}.done 2>/dev/null)"
  echo "partner_raw r$r third.done $(cat $L/r${r}.third.done 2>/dev/null)"
  g=$(for i in 1 2 3 4; do grep -a "^replay," $L/r${r}.15000000.pp${i}.out 2>/dev/null | cut -d, -f4-8; done | sort -u | wc -l)
  echo "partner_raw r$r gate_unique_fieldsets $g (expect 1 = 4/4 node-exact)"
  cut -d, -f1-8,10- $L/r${r}.third.A.15000000 > /tmp/xca 2>/dev/null
  cut -d, -f1-8,10- $L/r${r}.third.B.15000000 > /tmp/xcb 2>/dev/null
  cmp -s /tmp/xca /tmp/xcb && echo "partner_raw r$r third_pair node-identical" || echo "partner_raw r$r third_pair MISMATCH"
done
echo "XCHECK_8522_STAGING END"
