# n11 public verdict ledger refresh 1015z: 5th refresh -- the 0935z INDET-26 closure CSV consumed as the 69th source; INDET 26 -> 0, two_impl 2,415 -> 2,447, all conflicts 0, X0 69/69 MATCH (long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch.
  WIN/LOSS adjudication is chain-owner only.
- `verdict`/`third_verdict` values (1/2/0) are **per-row df-pn engine
  results at a cap**, NOT board verdicts.
- **No new measurements.** Joins only. check.py / build.py NOT run
  (no repo checkout; convention disclosure). PC unreachable
  (scheduled task): no mount, no bank.

## What this is

The 4th refresh (1300z, commit 7690c34d, ledger sha256 `d763020d...`,
3,224 rows) still carried 26 INDET rows. The 0935z session
(`n11-indef26-assembly-0935z-20261218`) re-derived all 26 decisions
(plus 6 bonus third-only upgrades) from published raws into the
standard results-gate schema (`output/results-gate-indef26.csv`,
sha256 `6be5f37e...`) and left a machine-checked projection for the
next refresh. This kit IS that next refresh: it consumes the CSV as
the **69th source** and publishes the resulting ledger as the new
authoritative public-main verdict ledger.

## Method

- Inputs fetched fresh from main via the GitHub contents API
  (byte-exact; leading "\n" wrapper stripped): 69 results-gate CSVs +
  61 kit MANIFEST-sha256 files + the 160th-host baseline
  (class-health.csv + measured-rows.csv) = 132 files, all fetched
  with 0 failures. Pre-verification: the 68 old CSVs match the 1300z
  kit's x0 pins 68/68; the indef26 CSV matches its kit MANIFEST pin.
- Script: `scripts/public_ledger_refresh.py` (1300z edition with the
  docstring and the two coverage-summary metadata lines updated; all
  diff lines disclosed in the session log; logic unchanged).
- **Repro check (pre-publication)**: with the indef26 CSV excluded
  (68 sources), the run reproduces the 1300z publication
  byte-identically: ledger `d763020d...`, class-health
  `8f0d57d6...`, per-root `3293c539...`, dup-key `0bc8b654...`,
  delta `a1e45600...` (5/5 pins MATCH).
- **Determinism**: 3 consecutive runs byte-identical (diff -r).
- **Completeness audit (GitHub code search, `results-gate in:path
  extension:csv`, 100/page, incomplete=false)**: 70 hits = the 69
  consumed sources + the 185th midflight-audit2 dryrun (excluded, as
  in the 1200z/1300z audits). No new results-gate CSV has been
  published since 0935z; the source set is complete as of the
  publication-time HEAD check.

## Results

- rows = 3,224 (unchanged); keys = 3,015; hi0 keys = 650
- **WIN 685 -> 698 (+13), LOSS 2,513 -> 2,526 (+13), INDET 26 -> 0**
- **two_impl 2,415 -> 2,447** (+26 closures, +6 bonus third upgrades)
- dup groups 203, all decisive-agree; key_conflicts = 0;
  ROW_KEY/ROW_LEGAL/ROW_VERDICT/ROW_NODE/ROW_THIRD/BASELINE/
  KEY/RANGE/BASE_CLASS all 0; x0_bad = 0; **X0 69/69 MATCH**
- class health (unchanged counts, stronger rows): win_hit 71,
  all_loss_full 7, all_loss_partial 54, unmeasured 657;
  classes 4137 (56/56 decisive, 19 WIN / 37 LOSS), 5535, 5690, 6040,
  11641, 12857, 14102, 15453, 16901, 22637, 25835, 31600 all reach
  **indef = 0** (the ledger now has zero INDET rows anywhere)
- delta vs the 1300z ledger: exactly the 32 rows of the 0935z
  projection (26 INDET closures + 6 third-only upgrades)

## Relation to the 0935z projection (disclosure)

`output/ledger-measured-rows.csv` sha256 is `47ae3ad9...`
(546,982 bytes), NOT the projection pin `57cdace9...`
(546,918 bytes). Machine-verified explanation: the 0935z projection
staged the closure CSV under its working kit name
`n11-indef26-assembly-kit-20261218`, so the 32 changed rows carry
the sources tag `indef26-assembly-kit-20261218:...`; this refresh
consumes the CSV at its PUBLISHED path
`n11-indef26-assembly-0935z-20261218`, giving the tag
`indef26-assembly-0935z-20261218:...` (2 bytes longer per row x 32
rows = exactly the 64-byte size difference). Field-by-field audit of
all 32 rows x 16 columns: every difference is confined to the
sources column with exactly this one tag substitution; verdicts,
caps, nodes, third columns, two_impl and measured_classes are
identical. `class-health-refresh.csv` matches the projection pin
`b006b196...` byte-identically. The published-kit-name tag is the
correct one for an authoritative ledger.

## Outputs

- `output/ledger-measured-rows.csv` (546,982 B, `47ae3ad9...`) --
  the authoritative ledger after this refresh
- `output/class-health-refresh.csv` (37,326 B, `b006b196...`)
- `output/per-root-refresh.csv` (`3293c539...` -- unchanged vs 1300z)
- `output/dup-key-groups.tsv` (`0bc8b654...` -- unchanged vs 1300z)
- `output/coverage-summary.json`, `output/conflicts.txt`,
  `output/delta-vs-160th.txt` (`a1e45600...` -- unchanged vs 1300z),
  `output/source-inventory.csv`, `output/x0-inputs.txt`

## Sources (public main only)

68 sources identical to the 1300z refresh inventory + the 69th:
`research/experiments/n11-indef26-assembly-0935z-20261218/output/results-gate-indef26.csv`.
Baseline: 160th-host public ledger (2026-12-07 snapshot).
