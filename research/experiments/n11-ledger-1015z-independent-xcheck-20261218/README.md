# n11 ledger 1015z independent xcheck: independent re-derivation of the 5th-refresh public verdict ledger -- 16/16 PASS, 0 FAIL (long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch.
  WIN/LOSS adjudication is chain-owner only.
- `verdict`/`third_verdict` values (1/2/0) are **per-row df-pn engine
  results at a cap**, NOT board verdicts.
- **No new measurements.** Joins/re-derivation only. check.py /
  build.py NOT run (no repo checkout; convention disclosure).
  PC unreachable (scheduled task).

## What this is

The 1300z second-deliverable independent verifier
(`n11-ledger-1300z-independent-xcheck-20261218`, itself code-non-sharing
vs `public_ledger_refresh.py`: csv.DictReader, linear range containment,
explicit per-field folds) applied to the **1015z 5th-refresh ledger**
(`n11-public-verdict-ledger-refresh-1015z-20261218`, commit 091cc6cf).
**Logic changes: 0 lines.** Target-constant substitutions only
(docstring session, 3 output paths, 3 sha256 pins, coverage-summary
path, source/manifest counts in the docstring); the full diff is
disclosed in the session log.

## Result: 16/16 PASS, 0 FAIL (3 consecutive runs byte-identical)

- X0 published-file pins 3/3: ledger `47ae3ad9...`,
  class-health `b006b196...`, per-root `3293c539...`
- X1 source sha256 vs kit MANIFEST: **69 sources, bad=[]**
  (independent X0 over the 61 staged MANIFESTs)
- X2 row set equality: pub=3,224 mine=3,224
- X3 per-row field equality (15 fields x 3,224 rows): **0 mismatches**
  (incl. the 32 indef26-closure rows and their sources tags)
- X4a verdict counts WIN 698 / LOSS 2,526 / **INDET 0**;
  X4b keys 3,015; X4c dup groups 203; X4d decisive-agree 203;
  X4e key conflicts 0; X4f two_impl 2,447; X4g hi0 650;
  X4h INDET row list: 0 rows
- X5 class-health re-derivation (789 classes x 10 fields):
  **0 mismatches**
- X6 per-root rollup (19 roots x 8 fields): **0 mismatches**

## Own-bug (disclosed, fixed before publication)

First adaptation of the verifier replaced only the ledger pin and
left the 1300z class-health pin `8f0d57d6...` in the PINS dict; the
first run correctly reported **X0 FAIL** on class-health (got
`b006b196...` = the true 1015z value). The pin was replaced and the
run re-executed 3 times byte-identically (15/16 -> 16/16). The failed
first run is recorded here as an experiment fact; the published
`output/xcheck-report.txt` is from the fixed verifier.

## Reproducibility

Same staged inputs as the 1015z refresh (69 results-gate CSVs +
61 kit MANIFESTs + 160th baseline, all sha256-verified at fetch
time). 3 consecutive runs byte-identical (diff).
