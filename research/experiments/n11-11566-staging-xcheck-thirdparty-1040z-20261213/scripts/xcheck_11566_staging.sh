#!/bin/bash
# Third-party xcheck of the 11566 (228th) lane staging claims
# (research/log/2026-12-13-n11-11566-lane-staging-1000z.md, commit 10a07d87).
# Independent re-derivation from the pinned probe-worklist.csv
# (sha256 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa)
# + ledger/raw-done-snapshot checks in the 0830z census kit inputs. stdlib only.
set -u
WL=/home/user/knowledge/kyouen-research/_n11-224th-class7791-lane/input/probe-worklist.csv
C=/home/user/knowledge/kyouen-research/_coverage-census-20261213-0830z-planalign
echo "pin_worklist_sha256 $(sha256sum "$WL" | cut -d' ' -f1)"
awk -F, 'NR>1 {print $1"\t"$3":"$4}' "$WL" > /tmp/xckeys2.tsv
echo "worklist_rows $(wc -l < /tmp/xckeys2.tsv)"
awk -F, 'NR==5622 {print "boundary_row5621_class " $6}' "$WL"
awk -F, 'NR==5681 {print "boundary_row5680_class " $6}' "$WL"
awk -F, 'NR>=5623 && NR<=5680 {print $6}' "$WL" | sort -u | awk '{print "seg_class_uniq " $1}'
awk -F, 'NR>=5623 && NR<=5680 {c++} END {print "seg_rows " c}' "$WL"
awk -F, 'NR>=5623 && NR<=5680 {print $5}' "$WL" | sort -n | awk 'NR==1{print "legal_min " $1} END{print "legal_max " $1}'
awk -F, 'NR>=5623 && NR<=5680 && $4==0 {c++} END {print "hi0_rows " c+0}' "$WL"
echo "--- full dup scan over segment rows (all partners listed)"
awk -F'\t' '$1>=5622 && $1<=5679' /tmp/xckeys2.tsv | while IFS="$(printf '\t')" read -r r k; do
  m=$(awk -F'\t' -v k="$k" '$2==k {printf "%s,",$1}' /tmp/xckeys2.tsv | sed 's/,$//')
  n=$(echo "$m" | awk -F, '{print NF}')
  [ "$n" -gt 1 ] && echo "dup r$r key=$k partners=$m"
done
echo "--- partner rows in worklist"
awk -F, 'NR>1 && ($1==189||$1==230) {print "partner r"$1" class="$6" legal="$5" key="$3":"$4}' "$WL"
echo "--- census ledger entries (verdict-inherited)"
grep -h "^189,\|^230," $C/input/ledger-measured-rows.csv.part1of2 | awk -F, '{print "ledger r"$1" verdict="$9" label="$10" source="$11}'
grep -h "^5626,\|^5627," $C/input/ledger-measured-rows.csv.part2of2 | awk -F, '{print "ledger r"$1" class="$6" verdict="$9" source="$11}'
echo "--- raw-done snapshot battery-raw search for the two keys (expect 0 hits)"
grep -c "1224979373522681888\|1224979098644774944" $C/input/raw-done-snapshot.txt | awk '{print "snapshot_hits " $1}'
echo "--- class-planner row"
grep "^11566," $C/output/class-planner.csv | awk -F, '{print "planner class="$1" rows="$2" measured_rows="$3" keys="$4" measured_keys="$5" first="$10" last="$11}'
echo "XCHECK_11566_STAGING END"
