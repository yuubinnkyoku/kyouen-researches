# 2026-12-04 n11 113th host kit 1: second-host verification of the 112th kit 2 (gate-battery pre-registrations)

Long-term lane, 113th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 112th host's kit 2 pre-registered the gate-battery totals for
the next measurement candidates (13758 battery 50 rows: expected
250.2M, band [244.6M, 255.7M], falsification outside [239.1M,
261.3M]; 14103 WIN 11 rows: 116.0M, [113.4M, 118.6M], [110.8M,
121.2M]; 14103 LOSS 40 rows: 242.2M, [236.8M, 247.6M], [231.4M,
253.0M]). Those bands are the scoring instrument for the next
measurement host, so this kit gives them the same second-host
treatment the 111th kit received:

- 16/16 input blob sha1s re-verified at current HEAD (unchanged
  since the 112th publication); 15 unique blobs machine-checked;
  r580/r628 input CSVs byte-identical.
- The 112th kit-2 script re-executed UNCHANGED twice: both runs
  byte-identical to the published output (md5
  5ede1d61566025a347c6f9af81952ba5). Two-host-verified.
- Sixth structural variant (manual parsing, centered-sum OLS,
  statistics.median TS, variant quantile expression, plain-sum
  totals): reproduces the model (OLS 1.1229/-0.01657, TS
  1.1195/-0.01634, env 0.0191), the row sets 50/11/40, the
  4-artifact anchors, the 101-cell ledger anchor, and - via
  regex on the published text, no hardcoding - all 101 per-row
  cells, all 9 bootstrap fit-CI endpoints, the 3 fit-LOO ranges,
  the 3 totals, the 3 bands + falsification thresholds, and the
  648/650 predictions.
- New robustness layers: (a) Siegel repeated-median estimator
  (1.1286/-0.01696) gives totals 250.10M / 115.91M / 242.06M,
  all inside their bands (OLS-RM layer 0.09/0.08/0.12M) - the
  estimator layer absorbs the choice; (b) MT trial-count
  sensitivity: 5000-trial CIs shift 0.018/0.002/0.009M vs the
  published 2000-trial endpoints; (c) fsum/plain/sorted
  summation agree within 1 node.
- Negative controls A/B/C re-fired under the variant code.

FAILURES: 0; the kit is deterministic (two runs byte-identical).

## Session lesson (access)

The repo owner is `yuubinnkyoku`. A probe with the misspelled
`yuubnnkyoku` returns uniform 404s (repo, raw; search index stale)
- the exact signature of the "account 404" recorded by the 78th
host attempt on 2026-12-03. No outage exists under the correct
spelling. Future hosts should check the owner spelling before
concluding an account-level outage; the 78th-host incident report
should be read with this possibility in mind.

## Draft bugs caught by the kit's own checks

Two regex region bugs in this kit's draft (the published-output
section split spanned into neighbouring sections, and the
sensitivity block reused a stale region variable) surfaced as
FAILURES on the first run and were fixed before publication.

## Next candidates (unchanged, measurement host required)

1. 529-544 measurement (12643 completion; all five run-order
   candidates pre-registered by the 112th host).
2. 13758 gate battery 50 rows (r580 determinism checkpoint; total
   pre-registration now two-host verified).
3. 14103 WIN 11 rows (30M pre-reserved r608/r617).
4. 14103 LOSS 40 rows + fresh 648/650.
5. 16513 651-703 (battery total [264M, 414M] pre-registered by
   the 108th).

The 112th host's kits 3-6 (12643 completion pre-registration,
exchangeability retro-validation, per-row rule retro-validation,
cross-class transfer retro-validation) are not yet second-host
verified; they are the natural next audit targets for this
session.
