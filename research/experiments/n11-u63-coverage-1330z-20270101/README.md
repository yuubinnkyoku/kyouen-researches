# n11 u63-band audit coverage census (1330z lane, 2027-01-01)

Machine-measured coverage of the frozen u63-band queue by the 21-battery
verdict census audits. This kit answers one question precisely: of the
16,029 u63-band queue kids, which fraction has any published audit
measurement, per class and per queue priority. It is a coverage
measurement only: NOT a stake, NOT a verdict consumption, NOT an
adjudication. The 11x11 empty board remains UNKNOWN.

## Inputs (both published on main, byte-verified)

- `children-u63.csv` from the n11 u63 queue re-verification 1330z kit
  (4e1f7cd9, frozen CSV sha e7ada75e): 16,029 unique kids with priority,
  s5_index, legal, serves_count, serves_classes, serves_unknown_counts,
  is_1500z_winchild_key.
- `audits/*.log` from the n11 u63 verdict census 1330z kit (a2563842,
  tidy 65b1f990): 21 batteries, 345 verdict rows (330 PASS + 15 FAIL),
  AUDIT/REMAINING summary lines excluded by anchor.

## Reproduction

`scripts/coverage_analysis.sh <children-u63.csv> <audits-dir> <out-dir>`
regenerates every output deterministically (LC_ALL=C, stable sorts,
verified byte-identical across runs). Gate A: every verdict kid is
inside the queue (0 outside).

## Results (output/coverage-summary.txt)

Kid coverage: 339 unique kids of 16,029 = 2.115% (345 rows; 6 kids
measured twice, all consistent PASS pairs, 0 verdict conflicts).
Edge coverage: 445 of 16,984 child-class edges = 2.620%.
Class coverage: 97 of 281 classes touched; 184 classes zero-coverage;
exactly 1 class fully covered: 12016 (63/63).

Top of output/coverage-by-class.tsv (covered/total):

- 12016 63/63 (COMPLETE), 31764 57/63, 12243 48/63, 23769 44/63,
  12166 38/63, 14711 24/63, 30645 14/63, 33003 8/63, 14783 7/63,
  30688 7/63, 30625 6/63, 31762 5/63, then a 1-3/56-63 tail.

Battery selection is decoupled from queue priority: covered kids have
priority min 37, median 2687, max 15977 (n=339); queue top priorities
1-36 are ALL uncovered. The census batteries selected by class
structure (s5-target 92 etc.), not by queue rank.

## 31764 remaining (output/31764-remaining.tsv)

6 uncovered kids, all single-service {31764}, priorities 10427-14673:
527608 (10427, third-party xchecked @30M this lane, 7b42a6a0),
461959 (13233), 378429 (13653), 284510 (14253), 66382 (14034),
179642 (14673). Note: 527608's xcheck is an independent third-party
reproduction of the published battery rows, not a battery audit row,
so it does not count as census coverage here.

## FAIL kids (output/fail-kids.tsv)

15 unique FAIL kids: 14 WIN-gate-row/WIN-third-row kids (144692,
524576, 542699, 556400, 556436, 556613, 561681, 634916, 760030,
897056, 903423, 903566, 916580, 943172) plus the non-verdict tripwire
944703 (33003:944703, per the census kit). All adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right.

## is_1500z_winchild_key

Exactly 1 kid in the queue carries the flag: 313364 (priority 15561,
serves {8816}), and it is UNCOVERED by the census.

## Files

- `scripts/coverage_analysis.sh` - full deterministic pipeline
- `output/coverage-by-class.tsv` - 281 classes, covered/total/pct
- `output/covered-kids.tsv` - 339 unique covered kids with verdicts
- `output/coverage-summary.txt` - headline numbers
- `output/fail-kids.tsv` - 15 FAIL kids
- `output/31764-remaining.tsv` - the 6 uncovered 31764 kids
- `MANIFEST-sha256`

Verdicts NOT consumed. 11x11 empty board UNKNOWN. WIN/LOSS
adjudication is the chain owner's exclusive right.
