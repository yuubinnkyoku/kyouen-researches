# n11 ledger 1200z independent xcheck: 16/16 PASS -- the 1200z public verdict ledger (3,224 rows) re-derived row-by-row by an independently coded verifier (1200z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch.
  WIN/LOSS adjudication is chain-owner only.
- **No new measurements.** Joins and re-derivation only. check.py /
  build.py NOT run (no repo checkout; convention disclosure). PC
  unreachable (scheduled task): no mount, no bank.

## What this is

An independent verification of the 1200z public verdict ledger
(`n11-public-verdict-ledger-refresh-1200z-20261218`, commits 4b7e9a86 +
4e785921), in the tradition of the 0420z third-party xcheck of the
0520z refresh inputs. `scripts/independent_ledger_xcheck.py` was
written fresh from the published row schema -- it is NOT a copy of
`public_ledger_refresh.py`: different CSV parsing (csv.DictReader vs
manual split), different serving-class resolution (linear range
containment vs bisect), different merge reduction (explicit per-field
folds with assertions vs set-pop), different headline recomputation.

Same staged inputs (67 results-gate CSVs + 59 kit MANIFESTs + the
160th baseline, "/" -> "__" naming), plus the three published 1200z
output files verified against their kit MANIFEST pins before use.

## Results: 16 PASS / 0 FAIL

- **X0** the three verified outputs (ledger-measured-rows.csv,
  class-health-refresh.csv, per-root-refresh.csv) match their
  published MANIFEST-sha256 pins (4b242a73..., 8f0d57d6...,
  3293c539...).
- **X1** all 67 source CSVs re-verified against their kit MANIFESTs
  (independent X0; 0 bad).
- **X2** row set equality: 3,224 = 3,224, no only-pub / only-mine rows.
- **X3** per-row field equality, 15 fields x 3,224 rows
  (lo/hi/legal/serving_class/verdict/verdict_label/decisive_cap/
  decisive_nodes/third_verdict/third_nodes/third_cap/third_pair/
  two_impl/measured_classes/sources): **0 mismatches**. The
  `sources` tag sets and `measured_classes` were re-derived from the
  source inventory, not copied.
- **X4a-h** headline re-derivation: WIN 685 / LOSS 2,513 / INDET 26,
  distinct keys 3,015, dup groups 203 (all decisive-agree),
  key conflicts 0, two_impl rows 2,413, hi0 keys 650, INDET row list
  (26 rows) -- all equal to the published coverage-summary.json.
- **X5** class-health re-derivation, 789 classes x 10 fields:
  0 mismatches (status_now included: win_hit 71 / all_loss_full 7 /
  all_loss_partial 54 / unmeasured 657).
- **X6** per-root rollup, 19 roots x 8 fields: 0 mismatches.

Additional observation (X3 by-product): no row has divergent
`third_pair` values among third records at the minimum third cap
(0 OBS lines), i.e. the pair-identical field is unambiguous across
all 67 sources.

## Determinism

Three full runs byte-identical (diff -r on outputs).

## Reproduction

Stage the same inputs as the 1200z refresh kit (see its
source-inventory.csv), place the three published 1200z output files
at the paths in the script header constants (or edit them), then:

```
python3 scripts/independent_ledger_xcheck.py <output_dir>
```

## Scope note

This xcheck verifies the consolidation join (schema reading, merge
rules, rollups) against the same public inputs. It does NOT
re-measure anything and does NOT adjudicate WIN/LOSS; the per-row
verdict values remain per-row df-pn engine results at a cap,
adoption-pending scratch, chain-owner adjudication only.
