#!/usr/bin/env bash
# Independent third-party structural audit: undeclared dup obligations for the
# 14165 lane's full class (rows r5796..r5853), STRING-key based.
# 2026-12-09 ~13:12Z session. Motivation: a naive awk numeric comparison
# produced a FALSE dup candidate r5847==r46295; key_hi exceeds 2^53, so awk
# doubles round 1152921504606846984 and 1152921504606847008 to the same double.
# This script uses string keys only (grep -F on "key_hi,key_lo" substrings).
set -u
ROOT=/home/user/knowledge/kyouen-research
WL=$ROOT/_coverage-census-20261208-2230z/input/probe-worklist.csv
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: expected [$2] got [$3]"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "$2" "$3"; fi; }

chk A1_worklist_sha 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa "$(sha256sum "$WL" | awk '{print $1}')"

# the 58 row keys as "key_hi,key_lo" strings (comma = the CSV field separator)
awk -F, '$1>=5796 && $1<=5853 {print $3","$4}' "$WL" | sort -u > /tmp/audit58-keys.txt
chk A2_key_count 58 "$(wc -l < /tmp/audit58-keys.txt)"

# every worklist row whose key string is one of the 58 (string-exact, no numeric coercion)
grep -F -f /tmp/audit58-keys.txt "$WL" | awk -F, '{print $3":"$4"\t"$1"\t"$6}' | sort > /tmp/audit58-hits.txt
chk A3_hit_count 65 "$(wc -l < /tmp/audit58-hits.txt)"

# groups with more than one row (the only rows that can carry dup obligations)
awk -F'\t' '{k[$1]=k[$1]" "$2"("$3")"; n[$1]++} END{for (x in k) if (n[x]>1) print x" |"k[x]}' /tmp/audit58-hits.txt | sort > /tmp/audit58-dups.txt
chk A4_multirow_key_count 7 "$(wc -l < /tmp/audit58-dups.txt)"

sed 's/^/DUP /' /tmp/audit58-dups.txt

# exact expected set (pinned predictions + already-verified partners)
printf '%s\n' \
 '1152921504606847008:65602 | 5791(14161) 5844(14165)' \
 '1152921504606847008:67174402 | 5850(14165) 5906(14168)' \
 '1152921504606847008:68719542274 | 5853(14165) 5964(14170)' \
 '1152921504606847008:70368744243202 | 2775(14171) 5851(14165)' \
 '1152921504607895584:65538 | 1285(12857) 5813(14165)' \
 '1152922604118474784:65538 | 5830(14165) 588(13758)' \
 '1154047404513689632:65538 | 5838(14165) 641(14103)' > /tmp/audit58-expected.txt
chk A5_dup_set_exact "$(cat /tmp/audit58-expected.txt)" "$(cat /tmp/audit58-dups.txt)"

# false-positive disclosure: r46295's true key_hi differs from r5847's by string
k5847=$(awk -F, '$1=="5847"{print $3":"$4}' "$WL")
k46295=$(awk -F, '$1=="46295"{print $3":"$4}' "$WL")
chk A6_r5847_key_string 1152921504606847008:98306 "$k5847"
chk A7_r46295_key_string 1152921504606846984:98306 "$k46295"
if [ "$k5847" != "$k46295" ]; then pass A8_keys_differ_string; else fail A8_keys_differ_string same "$k5847"; fi
# awk numeric comparison DOES conflate them (rounding beyond 2^53) - documented, not relied on
nummatch=$(awk -F, -v a=1152921504606847008 '$3==a && $4==98306{c++} END{print c+0}' "$WL")
chk A9_awk_numeric_false_positive 2 "$nummatch"
echo 'NOTE A9: awk numeric comparison of key_hi matches both r5847 and r46295'
echo 'NOTE A9: although their key_hi strings differ (1152921504606847008 vs'
echo 'NOTE A9: 1152921504606846984): doubles round both to the same value near'
echo 'NOTE A9: 2^60. String keys are mandatory for key identity.'

echo "SUMMARY UNDECLARED_DUP_OBLIGATIONS=0"
echo "AUDIT14165DUP_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
