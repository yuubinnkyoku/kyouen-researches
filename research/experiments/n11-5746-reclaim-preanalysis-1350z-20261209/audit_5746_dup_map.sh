#!/usr/bin/env bash
# Independent third-party pre-analysis for the STALLED class-5746 lane reclaim:
# string-key dup-obligation map for rows r5390..r5447 (58 rows), plus pinned
# primary values of the already-measured dup rows. 2026-12-09 ~13:45Z session.
# The 5746 lane stalled 2026-12-08 ~22:53Z mid-r5414-third (gate done, third
# missing); 33 rows r5415-r5447 unmeasured; deadline expired. The resuming
# owner session should pin these obligations BEFORE measuring the partner side.
# String keys only (grep -F on "key_hi,key_lo"); awk numeric key_hi comparison
# is unsound beyond 2^53 (see f477d058).
set -u
ROOT=/home/user/knowledge/kyouen-research
WL=$ROOT/_coverage-census-20261208-2230z/input/probe-worklist.csv
L46=$ROOT/_n11-216th-class5746-lane
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: expected [$2] got [$3]"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "$2" "$3"; fi; }

chk M1_worklist_sha 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa "$(sha256sum "$WL" | awk '{print $1}')"

awk -F, '$1>=5390 && $1<=5447 {print $3","$4}' "$WL" | sort -u > /tmp/m5746-keys.txt
chk M2_key_count 58 "$(wc -l < /tmp/m5746-keys.txt)"
grep -F -f /tmp/m5746-keys.txt "$WL" | awk -F, '{print $3":"$4"\t"$1"\t"$6}' | sort > /tmp/m5746-hits.txt
chk M3_hit_count 64 "$(wc -l < /tmp/m5746-hits.txt)"
awk -F'\t' '{k[$1]=k[$1]" "$2"("$3")"; n[$1]++} END{for (x in k) if (n[x]>1) print x" |"k[x]}' /tmp/m5746-hits.txt | sort > /tmp/m5746-dups.txt
chk M4_multirow_key_count 6 "$(wc -l < /tmp/m5746-dups.txt)"
sed 's/^/DUP /' /tmp/m5746-dups.txt
printf '%s\n' \
 '10448914085452972032:128 | 178(2634) 5391(5746)' \
 '1189513251579232256:129 | 491(5687) 5443(5746)' \
 '3531385057811890176:128 | 384(5830) 5445(5746)' \
 '4035225266124029984:0 | 487(5687) 5442(5746)' \
 '4035225266258247680:0 | 140(2634) 5390(5746)' \
 '4035788216077451264:0 | 360(5830) 5412(5746)' > /tmp/m5746-expected.txt
chk M5_dup_set_exact "$(cat /tmp/m5746-expected.txt)" "$(cat /tmp/m5746-dups.txt)"

# all six partner rows are UNMEASURED (no .done marker anywhere on the mount)
for pr in 140 178 360 384 487 491; do
  n=0
  for d in "$ROOT"/_n11-*lane* "$ROOT"/_n11-*battery*; do
    [ -e "$d/output/r$pr.done" ] && n=$((n+1))
  done
  chk "M6_partner_r$pr"_unmeasured 0 "$n"
done

# pinned primary values of the already-measured 5746-side dup rows
chk M7a_r5390_gate "2 2237400 15000000" "$(cat "$L46/output/r5390.done")"
chk M7b_r5390_third "2 2535639 15000000 pair-identical" "$(cat "$L46/output/r5390.third.done")"
chk M7c_r5391_gate "1 8120312 15000000" "$(cat "$L46/output/r5391.done")"
chk M7d_r5391_third "1 9415663 15000000 pair-identical" "$(cat "$L46/output/r5391.third.done")"
chk M7e_r5412_gate "1 4696491 15000000" "$(cat "$L46/output/r5412.done")"
chk M7f_r5412_third "1 5381814 15000000 pair-identical" "$(cat "$L46/output/r5412.third.done")"

# lane stall state: r5414 gate done, third missing; queue tail intact
chk M8_r5414_gate_done "2 11325014 15000000" "$(cat "$L46/output/r5414.done")"
nthird=$(ls "$L46"/output/r5414.third.* 2>/dev/null | wc -l)
chk M9_r5414_third_missing 0 "$nthird"
chk M10_queue_rows 58 "$(wc -l < "$L46/queue.txt")"
chk M11_last_log_line "22:53:01 r5414 15M 4/4 node-exact result=2 nodes=11325014" "$(tail -1 "$L46/output/lane5746.log")"

echo "SUMMARY UNDISCHARGED_DUP_OBLIGATIONS_NOW=0 VIOLATIONS=0"
echo "FUTURE_OBLIGATIONS: r140==r5390 r178==r5391 r360==r5412 (5746 side measured);"
echo "FUTURE_OBLIGATIONS: r487==r5442 r491==r5443 r384==r5445 (neither side measured)"
echo "AUDIT5746DUP_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
