# n11-exc-kcurve-1115z-20261215 (EXC-KCURVE, K2397)

Long lane 1115z, 2026-12-15.  Closes the K2396 follow-up:
the exception-count dimension K that the K2396 L4B
single-operating-point verdict did not measure.  Reuses
the K2396 kit (exc_rule.py) parts A..L verbatim (all
published pins reproduce: L1 savings census, L2 feature
decomposition, L3 rule curves, L4 position-split CV) and
adds part M.

## Contents

- `scripts/exc_rule.py` (318,096 B): parts A..L verbatim +
  part M.  stdlib only, no floats, no randomness beyond
  the disclosed fixed-seed LCG of the census positions.
- `output/exckcurve-log.json`: full log including
  `part_m`.
- `output/run{1,2,3}.{log,err}`: three verification runs.
- `MANIFEST-sha256`: sha256 of every kit file.

## Verification

- `EXCRULE_OK checks=15336140 failures=0` (parts A..L,
  identical to the published K2396 kit) and
  `EXCKCURVE_OK checks=15428169 failures=0` in all three
  runs.
- Three runs byte-identical: run log sha256
  `bea10a5858312003ba0996418cd6d2fc7c6dacf44ce39fa75a1fa1d212b71ad7`
  (all three), JSON sha256
  `fa4fc5c6c6f7aa2d15c22dc73b308a5b8fbca04bd1b0e74142761d3909b3b0b6`
  (per-run snapshots compared), stderr empty.  ~7.5 min/run.

Part M re-runs the part-L census loop (same walks, same
229 positions, same order) and pins its aggregates
against part J / part L (route counts, both oracles).
Per config it pins the K=0 cost and the positive-only
hindsight cost against the part-L L4 fold costs of the
same run, and checks every grid point against the
per-fold test re-fit lower bound.  The per-pair
soundness checks are not repeated (disclosed; identical
computations already verified by part J on the same
pairs).

## Design

The K2396 L4B verdict "re-fit + exceptions always hurt"
was measured at one operating point: override ALL
train-positive-saving dcls groups.  Part M measures the
missing count dimension:

- **M1 K-SWEEP CURVES**: per split (mod2/mod5), base
  family (db/dbg), base kind (fold-back/re-fit): rank
  train dcls groups by measured train saving
  (descending, ties by repr), override the top K only,
  K over a fixed 12-point grid (0, 4, 8, 16, 32, 64,
  128, 256, 512, 1024, 1500, 2143; the last point is
  beyond every group count and measures the
  full-override endpoint).  Costs are out-of-sample on
  the held-out positions.
- **M2 NESTED TRAIN-SIDE K SELECTION**: the only non-
  deployable element of M1 is the post-hoc K.  M2 picks
  K per fold by an inner position-split CV on the train
  side only (inner modulus 2m, empty inner folds
  skipped; the naive same-modulus inner CV degenerates
  at mod2 because each inner fold has an empty train or
  an empty test side), then applies the chosen K to the
  held-out positions.  Fixed global K=64 / K=128 are
  recorded for reference.
- **M3 PINS**: census aggregates (route counts, tight
  oracle, eb oracle) plus per-config K=0 and
  positive-only-hindsight costs against part-L L4 of
  the same run; every grid point >= the per-fold test
  re-fit lower bound (machine-checked).

## Headline results

- The K sweep REFUTES the single-point reading of K2396
  L4B on the db family: the re-fit db curve has an
  interior out-of-sample minimum (mod5 argmin K=64:
  1,533,160 vs base 1,556,224; mod2 argmin K=32:
  1,539,249 vs base 1,561,083), and the fully
  train-side nested rule reaches 1,533,190 (mod5) /
  1,541,720 (mod2), in both splits BELOW the best
  same-split table estimate known before (mod5 dbg
  re-fit base 1,542,444 by 9,254 = 0.60%; mod2 dbg
  re-fit base 1,549,476 by 7,756).  db re-fit +
  count-limited exceptions is the new best deployable
  table family on this census.
- On the dbg family the re-fit curve is monotone from
  K=0 (mod2 and mod5 global curves) and the nested rule
  selects K=0 or tiny K and loses (+94 mod2 / +295
  mod5): the K2396 L4B conclusion stands for dbg,
  strengthened from one operating point to every count.
- Fold-back bases gain far more from exceptions (mod5
  fb/db nested 1,580,281 vs base 1,678,024; mod2
  1,592,214 vs 1,693,420) but remain above the re-fit
  bases.
- Per-fold oracles dip slightly below the global-K
  curve minima (e.g. mod5 refit/dbg oracle 1,541,991 vs
  monotone global curve base 1,542,444), but the
  nested rule cannot capture those dips train-side.

All measurements are proof-accounting on the disclosed
synthetic census (229 positions, 568,836 pairs, 126,518
level-1-UNRESOLVED).  Nothing here consumes verdicts or
decides any position's outcome.  The 11x11 empty board
remains UNKNOWN.
