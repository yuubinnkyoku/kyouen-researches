#!/bin/bash
# Third-party re-audit of dupkey/pin prose for all staged-not-launched n11 lanes
# (classes 4725, 6239, 8247, 8816, 10237, 14102, 7948), applying the 8522-staging
# lesson (ledger alone misses battery-measured partners; the raw-done snapshot
# must be checked too). Sources: pinned probe-worklist.csv
# (202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa), 0830z
# census kit ledger parts + raw-done snapshot, partner lane raws on the mount.
set -u
WL=/home/user/knowledge/kyouen-research/_n11-224th-class7791-lane/input/probe-worklist.csv
C=/home/user/knowledge/kyouen-research/_coverage-census-20261213-0830z-planalign
L5160=/home/user/knowledge/kyouen-research/_n11-167th-class5160-lane/output
L14743=/home/user/knowledge/kyouen-research/_n11-169th-class14743-lane/output
G14103=/home/user/knowledge/kyouen-research/_n11-143rd-gate-lane/asm/results-gate-14103.csv
echo "pin_worklist_sha256 $(sha256sum "$WL" | cut -d' ' -f1)"
awk -F, 'NR>1 {print $1"\t"$3":"$4}' "$WL" > /tmp/rk.tsv
for c in 4725 6239 8247 8816 10237 14102 7948; do
  read a b <<< $(awk -F, -v c=$c 'NR>1 && $6==c {if(mn==""||$1<mn)mn=$1; if($1>mx)mx=$1} END{print mn, mx}' "$WL")
  echo "=== class $c rows $a-$b"
  awk -F, -v c=$c -v a=$((a+1)) -v b=$((b+1)) 'NR>=a && NR<=b {if($5<mn||mn=="")mn=$5; if($5>mx)mx=$5; if($4==0)h++} END{print "  legal " mn "-" mx " hi0=" h+0}' "$WL"
  awk -F'\t' -v a=$a -v b=$b '$1>=a && $1<=b' /tmp/rk.tsv | while IFS="$(printf '\t')" read -r r k; do
    m=$(awk -F'\t' -v k="$k" '$2==k {printf "%s,",$1}' /tmp/rk.tsv | sed 's/,$//')
    n=$(echo "$m" | awk -F, '{print NF}')
    [ "$n" -gt 1 ] && echo "  dup r$r key=$k partners=$m"
  done
done
echo "=== partner status: raw-done snapshot (battery raws) + census ledger"
for r in 363 128 246 2377 2653 4535 1430 1415 1515 634 3338; do
  gd=$(grep -A1 "==> r${r}.done <==" $C/input/raw-done-snapshot.txt | sed -n 2p)
  tc=$(grep -c "==> r${r}.third.done <==" $C/input/raw-done-snapshot.txt)
  lg=$(grep -h "^$r," $C/input/ledger-measured-rows.csv.part1of2 $C/input/ledger-measured-rows.csv.part2of2 | awk -F, '{print "verdict="$9" src="$11}')
  echo "  r$r snapshot_gate=[$gd] third_done_count=$tc ledger=[$lg]"
done
echo "=== armed-pin partner raws on mount (byte-level)"
echo "  r1430 5160-lane: $(cat $L5160/r1430.done) | $(cat $L5160/r1430.third.done)"
echo "  r1415 5160-lane: $(cat $L5160/r1415.done) | $(cat $L5160/r1415.third.done)"
echo "  r1515 14743-lane: $(cat $L14743/r1515.done) | $(cat $L14743/r1515.third.done)"
echo "  r634 14103-asm-csv: $(grep '^634,' $G14103)"
echo "REAUDIT_STAGED_DUPKEYS END"
