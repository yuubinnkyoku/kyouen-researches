# n11 measurement-order validation analysis (0900z, 2026-12-22): priority
ordering validated against 5 alternatives -- legal-based reordering is
measurably worse for STOP_AT_WIN early-WIN discovery (82 classes, published
data only, zero new computation)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All inputs are adoption-pending scratch
  rows published by the battery kits; WIN/LOSS adjudication is the chain
  owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Motivation

The published-winchild registry (0900z kit febeb298) made two facts visible
at once:

1. A strong MARGINAL correlation between low legal counts and WIN verdicts
   in the 1,927 published verdict rows: WIN keys have legal mean 90.05
   (sd 7.14) vs LOSS 97.95 (sd 6.59); WIN rate by legal bucket rises from
   ~1% at legal 100+ to 18.8% at legal 80-84 (output/marginal-win-rate-by-legal.csv).
2. STOP_AT_WIN batteries measure keys in the published priority order, so
   an ordering that reaches WIN keys sooner would cut per-class cost.

This kit answers the natural question: would reordering by legal count
(structure: hi>0 vs hi=0) find the WIN child earlier?

## Method

- Inputs (copied verbatim, sha-pinned in MANIFEST): the registry's
  published-winchild-registry.csv (86 WIN rows) and published-verdict-rows.csv
  (1,927 rows), and the bandscan kit's children-u60/u61/u62.csv (full
  per-class key lists with priority, s5_index, legal, key).
- For each of the 82 classes (74 u60 + 4 u61 + 4 u62) with at least one
  published WIN child among its keys, compute the position of the FIRST
  known WIN key under 6 candidate orderings of the class's full key list:
  priority (baseline), legal ascending, legal descending, hi>0-first then
  priority, hi>0-first then legal, legal ascending with hi>0 tiebreak.
- Carried classes are attributed to their earliest band only (dedup; the
  u61/u62 sets {8825, 7486, 9435, 26782} and {12253, 26779, 29201, 31765}
  match the registry's citation-closable sets exactly).
- The position-based comparison is unbiased: it uses full published key
  lists, not the measured subset. The marginal WIN-rate table is NOT
  unbiased (LOSS rows are a pre-stop sample; batteries that stop early
  contribute few LOSS rows) and is published only as motivation, with
  that caveat stated.

## Result (output/order-totals.csv, output/order-comparison.csv)

| ordering                        | total keys-to-first-WIN (82 classes) | vs priority |
|---------------------------------|--------------------------------------|-------------|
| priority (baseline)             | 737                                  | --          |
| legal ascending                 | 788                                  | +6.9%       |
| legal asc, hi>0 tiebreak        | 796                                  | +8.0%       |
| hi>0 first, then priority       | 990                                  | +34.3%      |
| hi>0 first, then legal asc      | 1061                                 | +44.0%      |
| legal descending                | 3685                                 | +400.0%     |

The published priority order is the best of the six. Per-class positions
show why the marginal correlation misleads: 8825's WIN child 309954 sits at
legal position 1 (legal 90, the class minimum) but priority position 6,
while 5343's WIN child sits at priority position 1 but legal position 40;
on aggregate the coordinator's priority model dominates the legal signal.

## Conclusion

Keep the published priority order for future STOP_AT_WIN batteries.
Legal-based reordering is measurably worse (+6.9% to +400% keys to first
WIN). The marginal WIN/legal correlation is real but already dominated by
the priority model; it may still be useful as a secondary signal in future
coordinator revisions (e.g. tiebreaks), which is the chain owner's call.

## Reproducibility

- scripts/analyze_measure_order.py regenerates all three outputs from
  input/ deterministically (double-run byte-identical, verified at
  staging; md5s in the session log).
- No engine runs, no new measurements: this is a pure re-analysis of
  published rows.
