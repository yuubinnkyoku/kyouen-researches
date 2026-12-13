# n11 fleet-wide verdict conflict scan (1110Z, 2026-12-13): WIN/LOSS conflicts 0, legal conflicts 0 across 7,085 measured rows / 2,701 unique keys

Global consistency verification of the entire n11 lane fleet's measured
verdict history on the knowledge mount, implementing the standing
priority "merge worker verdicts safely and detect WIN/LOSS conflicts
immediately" at fleet scale for the first time. Read-only measurement;
no lane is started by this kit, no verdicts are consumed, and the
WIN/LOSS adjudication remains with the chain owner. The standard 11x11
empty board and all 19 central-reply roots remain UNKNOWN.

## Method

`scripts/fleet_verdict_conflict_scan.py` (single deterministic pass,
run twice back-to-back, byte-identical: sha256 6cc96f76d34231e9 for both
runs, see output/determinism-proof.txt) joins three source families:

- (A) every `results-gate-*.csv` on the knowledge mount at scan time:
  109 files (lane outputs, completion kits, staging kits, census
  mirrors, verdict-ledger fetches). Full inventory with per-file
  sha256 pins: `input/source-inventory-sha256.txt` (paths in
  `input/all_results_csvs.txt`). For gate-INDET rows (verdict 0) the
  third verdict is substituted when decisive, matching the lane
  protocol's resolution logic.
- (B) the 0830Z census ledger-measured-rows.csv parts (authoritative
  measured set; sha256 d0d611de2b1730e4 / 26ea737bdef5ab67). Part 2 is a
  raw split continuation without header; parsed with the part-1 header.
- (C) the four in-progress lanes' gate `.done` files joined with their
  pinned facts files (7791, 4137, 20418, 16513), snapshot ~11:15Z.

Checks:

1. WIN/LOSS conflict: one key with both verdict 1 and verdict 2
   anywhere across all sources.
2. Legal consistency: one key with two different `legal` values.
3. Agreement statistics: keys measured by 2+ distinct source files.

Pre-staged unmeasured rows (measurement fields literally "None" in
three in-progress lane CSVs: 5160 r1410, 16513 r678, 14171 r2757) are
classified `prestaged_unmeasured`, not failures.

## Results (output/conflict-scan-report.txt)

- rows_scanned=7085 (decisive 7021 / INDET 61 / prestaged 3)
- unique_keys=2701; multi_source_keys=1901
- **cross_verified_decisive=1885** keys with the same decisive verdict
  from 2+ distinct source files (e.g. 1153202980657303552:67108864:
  12 agreeing WIN-form rows; the dup-key pin population is covered)
- **WIN_LOSS_CONFLICTS=0**
- **LEGAL_CONFLICTS=0**
- verdict row tally: WIN-form 1638 / LOSS-form 5383 / INDET 61
- parse_fail=0

Interpretation: every cache-sourced expected value in staging kits,
every lane measurement, every completion-kit CSV, the census ledger,
and the four in-progress lanes agree on every key they share. The
per-lane dup-key pinchecks (backward/forward/MUTUAL) are thereby
corroborated globally and independently. This is a coverage/
consistency measurement, not a verdict: it does not adjudicate any
row and does not advance any root beyond UNKNOWN.

## Snapshot caveat

Sources (C) advance as the in-progress lanes complete rows; the
published report is the ~11:15Z snapshot (7791 at 31 rows, 4137 at 18,
20418 at 25, 16513 mid-r695). Rerunning the script later includes the
additional rows; the 109-CSV inventory and ledger pins are stable.

## Reproduce

```sh
# stage input/all_results_csvs.txt next to the script's K=/home/user/kwork
# (or adjust K), with the knowledge mount at the documented path
python3 scripts/fleet_verdict_conflict_scan.py   # writes the report
# run twice back-to-back; outputs must be byte-identical
```

Epistemic note: verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive role; nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout; n11-lane convention
disclosed). Computer unreachable (scheduled task run).
