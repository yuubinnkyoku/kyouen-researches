# n11 ledger 1300z independent xcheck: independent re-derivation of the 1300z public verdict ledger, 16/16 PASS (1300z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All 3,224 rows are adoption-pending
  scratch. WIN/LOSS adjudication is chain-owner only.
- **No new measurements.** Joins and re-derivation only.
- check.py / build.py NOT run (no repo checkout; convention
  disclosure). PC unreachable (scheduled task).

## What this is

Independent implementation cross-check of the 1300z public verdict
ledger refresh (kit `n11-public-verdict-ledger-refresh-1300z-
20261218`, commits cbe9f2bc + 7690c34d), following the 0420z
third-party-xcheck convention established for the 1200z ledger
(kit `n11-ledger-1200z-independent-xcheck-20261218`, commit 497d58e8).

The verifier is the published 1200z independent xcheck script
(sha256-verified on fetch against that kit's MANIFEST) adapted ONLY in
its target constants -- docstring session line, staging path (in3 ->
in4), the three output paths (kit1200z -> kit1300z), the ledger pin
(4b242a73... -> d763020d...), and the coverage-summary path. Zero
logic changes; full diff disclosed in the session log. The code remains
non-shared with `public_ledger_refresh.py`: different parsing
(csv.DictReader), different serving-class resolution (range dict +
linear containment), different merge reduction (explicit per-field
folds with assertions), different output layout.

Inputs: the same staged 130-file set as the 1300z refresh (68
results-gate CSVs + 60 kit MANIFESTs + the 160th baseline), fetched
fresh from public main this session and X0-verified there.

## Result: 16/16 PASS, 0 FAIL

- X0 published-file pins: 3/3 (ledger d763020d..., class-health
  8f0d57d6..., per-root 3293c539... -- byte-identical to the 1300z
  kit MANIFEST)
- X1 independent source verification: **68/68** source CSVs sha256
  match their kit MANIFESTs (0 bad, 0 NO-MANIFEST)
- X2 row set equality: 3,224 = 3,224
- X3 per-row field equality: **15 fields x 3,224 rows, 0 mismatches**
  (lo/hi, legal, serving_class, verdict, verdict_label, decisive_cap,
  decisive_nodes, third_verdict/nodes/cap/pair, two_impl,
  measured_classes, sources -- including the two changed rows 660/695
  and their new third evidence)
- X4a-h headline re-derivation: WIN 685 / LOSS 2,513 / INDET 26,
  keys 3,015, dup groups 203 (all decisive-agree), key conflicts 0,
  two_impl 2,415, hi0 650, INDET row list (26) -- all equal to the
  published coverage-summary
- X5 class-health re-derivation: 789 classes x 10 fields, 0
  mismatches (win_hit 71 / all_loss_full 7 / all_loss_partial 54 /
  unmeasured 657)
- X6 per-root rollup: 19 roots x 8 fields, 0 mismatches

Side observation (same as the 1200z run): rows where third_pair would
diverge at the minimum third cap: 0.

## Determinism

Two runs byte-identical (cmp on xcheck-report.txt).

## Kit contents

- `scripts/independent_ledger_xcheck.py` -- the verifier (stdlib only).
- `output/xcheck-report.txt` -- the full PASS/FAIL transcript.

## Reproduction

Stage the 130 inputs with "/" -> "__" naming (see the 1300z refresh
kit's source-inventory.csv), place the three 1300z outputs at the
paths in the script constants (or edit the constants), then:

```
python3 scripts/independent_ledger_xcheck.py <output_dir>
```
