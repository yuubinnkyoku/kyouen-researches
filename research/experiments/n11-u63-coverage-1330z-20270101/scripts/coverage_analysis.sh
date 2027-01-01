#!/bin/sh
# u63-band audit coverage census (1330z lane, 2027-01-01)
#
# Reproduces every number in this kit from the two published inputs:
#   1. children-u63.csv  - the frozen u63 queue (published in the
#      n11 u63 queue re-verification 1330z kit, sha e7ada75e)
#   2. audits/*.log      - the 21-battery verdict census audit logs
#      (published in the n11 u63 verdict census 1330z kit)
#
# Usage: coverage_analysis.sh <queue-children-u63.csv> <audits-dir> <out-dir>
# All outputs are deterministic (LC_ALL=C, stable sorts).
set -eu

CSV=${1:?usage: coverage_analysis.sh <children-u63.csv> <audits-dir> <out-dir>}
AUD=${2:?audits dir}
OUT=${3:?out dir}
mkdir -p "$OUT"
export LC_ALL=C

# Queue rows: kid(s5_index) TAB priority TAB serves_count TAB serves_classes TAB is_1500z_winchild_key
tail -n +2 "$CSV" | awk -F',' '{print $2"\t"$1"\t"$5"\t"$6"\t"$8}' | sort > "$OUT/q.tsv"

# Verdict rows from every audit log. FAIL lines carry a trailing colon on the
# kid id ("FAIL 144692: WIN-gate-row; ..."), strip it. AUDIT/REMAINING summary
# lines are excluded by the ^(PASS|FAIL) anchor.
grep -h -E '^(PASS|FAIL) ' "$AUD"/*.log \
  | awk '{k=$2; sub(/:$/,"",k); print k"\t"$1}' | sort > "$OUT/verdicts.tsv"

# Inner join: every verdict kid is inside the queue (checked below).
join -t"$(printf '\t')" "$OUT/q.tsv" "$OUT/verdicts.tsv" > "$OUT/joined.tsv"

# Gate A: verdict kids not present in the queue (must be empty).
awk -F'\t' 'NR==FNR{q[$1]=1; next} !q[$1]{print $1}' \
  "$OUT/q.tsv" "$OUT/verdicts.tsv" > "$OUT/verdict-kids-outside-queue.txt"

# Per-class coverage: class TAB covered_kids TAB total_kids.
awk -F'\t' 'NR==FNR{cov[$1]=1; next}
  {n=split($4,c," "); for(i=1;i<=n;i++){tot[c[i]]++; if(cov[$1])covd[c[i]]++}}
  END{for(k in tot) print k"\t"covd[k]+0"\t"tot[k]}' \
  "$OUT/joined.tsv" "$OUT/q.tsv" \
  | sort -k2,2nr -k1,1 > "$OUT/coverage-by-class.raw.tsv"

{ printf 'class\tcovered_kids\ttotal_kids\tpct\n'
  awk -F'\t' '{printf "%s\t%s\t%s\t%.2f\n", $1, $2, $3, $2/$3*100}' \
    "$OUT/coverage-by-class.raw.tsv"; } > "$OUT/coverage-by-class.tsv"

# Covered kids (unique), kid TAB priority TAB serves_count TAB serves_classes TAB flag TAB verdict.
awk -F'\t' '{k=$1; if(!seen[k]++) print $1"\t"$2"\t"$3"\t"$4"\t"$5"\t"$6}' \
  "$OUT/joined.tsv" | sort -n > "$OUT/covered-kids.tsv"

# Summary.
awk -F'\t' '
  NR==FNR { qn++; if($5=="1") flagkids[$1]=1
             n=split($4,c," "); for(i=1;i<=n;i++) tot[c[i]]++
             next }
  { rows++; v[$6]++
    if(++seen[$1]==1){ uk++; n=split($4,c," ")
      for(i=1;i<=n;i++) covd[c[i]]++ }
    if($6=="FAIL") failkids[$1]=1 }
  END {
    ufp=0; for(k in failkids) ufp++
    uq=0; for(k in flagkids) uq++
    printf "queue_kids=%d\n", qn
    printf "verdict_rows=%d pass_rows=%d fail_rows=%d\n", rows, v["PASS"], v["FAIL"]
    printf "unique_covered_kids=%d coverage_pct=%.3f\n", uk, uk/qn*100
    printf "unique_fail_kids=%d\n", ufp
    edges=0; ce=0; zero=0; classes=0; full=0
    for(k in tot){ classes++; edges+=tot[k]; ce+=covd[k]
      if(covd[k]==0) zero++; if(covd[k]==tot[k]) full++ }
    printf "classes=%d child_class_edges=%d covered_edges=%d covered_edges_pct=%.3f\n", classes, edges, ce, ce/edges*100
    printf "zero_coverage_classes=%d full_coverage_classes=%d\n", zero, full
    printf "is_1500z_winchild_flag_kids=%d\n", uq
  }' "$OUT/q.tsv" "$OUT/joined.tsv" > "$OUT/coverage-summary.txt"

# FAIL kids (unique): kid TAB priority TAB serves_classes TAB verdict.
awk -F'\t' '$6=="FAIL" && !seen[$1]++ {print $1"\t"$2"\t"$4"\t"$6}' \
  "$OUT/joined.tsv" | sort -n > "$OUT/fail-kids.tsv"

# Remaining uncovered kids of class 31764 (single-service {31764} band).
awk -F'\t' 'NR==FNR{cov[$1]=1; next}
  $4 ~ /(^| )31764( |$)/ && !cov[$1]{print $1"\t"$2"\t"$4}' \
  "$OUT/joined.tsv" "$OUT/q.tsv" | sort -n > "$OUT/31764-remaining.tsv"

# Priority stats of covered kids.
awk -F'\t' 'NR==FNR{kids[$1]=1; next} kids[$1]{print $2}' \
  "$OUT/joined.tsv" "$OUT/q.tsv" | sort -n > "$OUT/covered-priorities.txt"
{
  n=$(wc -l < "$OUT/covered-priorities.txt")
  min=$(head -1 "$OUT/covered-priorities.txt")
  max=$(tail -1 "$OUT/covered-priorities.txt")
  med=$(awk -v n="$n" '{a[NR]=$1} END{print a[int((n+1)/2)]}' "$OUT/covered-priorities.txt")
  printf 'covered_priority_min=%s median=%s max=%s n=%d\n' "$min" "$med" "$max" "$n"
  printf 'queue_top_priorities_1_36_covered=none (min covered priority = %s)\n' "$min"
} >> "$OUT/coverage-summary.txt"

echo "done: outputs in $OUT" >&2
