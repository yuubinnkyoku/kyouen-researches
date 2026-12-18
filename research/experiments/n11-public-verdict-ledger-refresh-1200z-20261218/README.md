# n11 public verdict ledger refresh 1200z: 0800z+0900z+1000z+1100z kits consumed; measured rows 3,197 -> 3,224, class 5160 win_hit, 14165 all_loss_partial -> win_hit, 0 conflicts (1200z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All 3,224 ledger rows are
  adoption-pending scratch. WIN/LOSS adjudication is chain-owner only.
- `verdict` values (1/2/0) are **per-row df-pn engine results at a
  cap**, NOT board verdicts. `nodes` are df-pn bookkeeping, not depth
  or distance.
- **No new measurements.** Joins + consolidation only, from sources
  already published on public main. check.py / build.py NOT run (no
  repo checkout; convention disclosure). PC unreachable (scheduled
  task): no mount, no bank, no measurement runs.

## What this is

The third public-main verdict-consolidation ledger refresh (0520z:
1,143 -> 3,132; 0700z: 3,132 -> 3,197; this kit: **3,197 -> 3,224**).
It consumes the 9 results-gate CSVs published by the four assembly
kits that appeared after the 0700z refresh:

- 0800z kit: results-gate-5160.csv (1 row)
- 0900z kit: results-gate-14165.csv (5), results-gate-14170.csv (5)
- 1000z kit: results-gate-14161.csv (5), results-gate-14171.csv (4),
  results-gate-34197.csv (1)
- 1100z kit: results-gate-14171.csv (1: r2777),
  results-gate-34197.csv (1: r3058), results-gate-18683.csv (4:
  r6675/r6701/r6717/r6723)

on top of the full 0700z source set (58 CSVs, re-fetched and re-sha-
verified against the 0700z kit's x0-inputs.txt pins: 58/58 MATCH) and
the 160th-host baseline. Total **67 CSV sources + 57 kit
MANIFEST-sha256 files + baseline (class-health.csv, measured-rows.csv)
= 128 inputs**, all X0-verified (x0_bad=0, 67/67 MATCH).

## Headline results

- **measured rows: 3,197 -> 3,224 (+27)** (5160: +1, 0900z: +10,
  1000z: +10, 1100z: +6), keys 3,015, WIN 685 / LOSS 2,513 / INDET 26
- **two_impl agree: 2,413 rows**; dup-key groups 203, all 203
  decisive-agree
- **conflicts: 0 (all kinds: ROW_KEY/LEGAL/VERDICT/NODE/THIRD,
  BASELINE, KEY-level WIN/LOSS, RANGE, BASE_CLASS)**; x0_bad=0
- class-health now: win_hit 71, all_loss_full 7, all_loss_partial 54,
  unmeasured 657 (base: 44/2/62/681); status changes 32 vs 160th
  baseline
- **class 5160: unmeasured -> win_hit (1/55, 1W/0L)**
- **class 14165: all_loss_partial -> win_hit (7/58, 2W/5L)**
- 14161 7/58 (4W/3L), 14170 7/58 (2W/5L), 14171 7/56 (4W/3L), 34197
  4/56 (2W/2L), 18683 6/58 (1W/5L): all win_hit, exactly as the four
  kits projected (machine-checked projections now realized)
- INDET 26 rows unchanged (cap-dependent; cap-raise is mount-side
  work)

## Method / determinism

Same script lineage as 0520z/0700z (`public_ledger_refresh.py`, 0700z
edition with the two coverage-summary metadata lines updated for this
kit). Every consumed input re-fetched from public main and sha256-
verified twice: locally against the 0700z kit's x0-inputs.txt pins
(58/58) and inside the script against each kit's MANIFEST-sha256
(X0). **3 consecutive runs byte-identical (diff -r).** Deterministic;
no time/random inputs.

## Files

- `scripts/public_ledger_refresh.py` -- the refresh script (1200z
  edition)
- `output/ledger-measured-rows.csv` -- the refreshed ledger (3,224
  rows, sha256 4b242a733c0d202d268753a871e845bfa4f8e6ed6f15e3294b61349db44804c7)
- `output/class-health-refresh.csv` -- per-class measured/win/loss/
  indef + status_base/status_now
- `output/per-root-refresh.csv`, `output/coverage-summary.json`,
  `output/conflicts.txt` (empty = zero conflicts),
  `output/dup-key-groups.tsv` (203 groups), `output/delta-vs-160th.txt`
  (vs baseline), `output/x0-inputs.txt` (67 MATCH lines),
  `output/source-inventory.csv` (67 sources)

## Resume notes

- The closed-groups assembly lane is EXHAUSTED (1100z kit survey);
  all 158 registry rows are now consolidated: the ledger carries every
  verifiable row reachable from public main.
- Next levers: (a) mount-side key-bearing evidence (probe-worklist
  202992f5... is not public), (b) INDET 26 cap-raises, (c) remaining
  unmeasured classes (657) need new lane measurements.
- 11x11 empty board: UNKNOWN.
