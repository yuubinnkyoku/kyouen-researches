# n11 coverage census DELTA 1815z: second-host re-execution (1935z)

Second-host re-execution of the published census delta kit
`research/experiments/n11-coverage-census-delta-5746-1016-1815z-20261209/`
(commit c8876500, files at pinned commit 4f941636), performed by the
Vibe long-lane session on 2026-12-09 ~19:30-19:35Z in an upgraded
execution environment (python3). No mount access; every input was
fetched from the repo via the GitHub connector.

## Result

The published `scripts/delta_census.py` was re-executed twice from
the 16 pinned external inputs alone:

- both runs exit 0 with `SUMMARY DELTA_CENSUS_OK=104 BAD=0`
  (stderr empty);
- **all three published outputs are reproduced byte-exactly**
  (`output/delta-census-report.txt`, `output/delta-summary.csv`,
  `output/closeout-queue-delta.csv`);
- **the published run log is reproduced byte-exactly**
  (`verify/run1.log`; my two runs are also byte-identical to each
  other; sha256 `eb2ac47c...` on all three);
- the 22 sha256 pins of the 1815Z MANIFEST (16 external inputs +
  the script + the 5 published files) verify 22/22 on the second
  host after fetch (see verify/input-pins-shv.txt).

The census baseline that the next census gather and
`drain_check.py` will be checked against -- raw gate 2,202 / raw
third 2,069 / ledger-only 674 / measured rows 2,876 / measured keys
2,681 / row-secured 51 / key-secured 51 / closed dup groups 49 --
is therefore confirmed **by independent re-execution**, not only by
cross-reading the published report.

## Input assembly (reproduction)

The 16 inputs were fetched at pinned commit 4f941636 from their
publishing kits and staged under `input/` with the names the script
expects (mapping per the 1815Z README Provenance):

- `raw-done-snapshot.txt.part1of5..part5of5` <- 1445Z census kit
  `input/`
- `ledger-measured-rows.csv.part1of2/2of2` <- 20261207 ledger kit
  (`n11-dupkey-ledger-v2-class-planner-20261207`) `input/`
- `results-gate-5746.csv`, `preverify-5746-output.txt` (from
  `preverify-output.txt`), `assemble-verify-report-5746.txt`,
  `lane5746-closeout-log.txt` <- 5746 closeout kit
  (`n11-5746-closeout-preverify-1550z-20261209`) `output/`
- `real-midlane-16of55-preverify-run1.txt`,
  `real-midlane-16of55-v2-run1.txt` <- 1016 closeout-edition kit
  (`n11-1016-closeout-edition-1630z-20261209`) `output/`
- `baseline-class-planner.csv`, `baseline-closeout-queue.csv`,
  `baseline-key-secured-gain.txt` <- 1445Z census kit `output/`
  (renamed from class-planner.csv / closeout-queue.csv /
  key-secured-gain.txt)

Then:

```sh
python3 scripts/delta_census.py > verify/run1.log   # exit 0
python3 scripts/delta_census.py > verify/run2.log   # exit 0
cmp output/delta-census-report.txt <published>/output/delta-census-report.txt
cmp output/delta-summary.csv        <published>/output/delta-summary.csv
cmp output/closeout-queue-delta.csv <published>/output/closeout-queue-delta.csv
cmp verify/run1.log                <published>/verify/run1.log
```

All comparisons: identical (verify/shv-reexec-checks.txt).

## Implementation lesson (CRLF, complements 6d46d2f4)

The Vibe sandbox `file_system.write_file` normalizes CRLF to LF
when creating new files. Two of the 16 inputs -- the 1445Z
`class-planner.csv` (36,521 B) and `closeout-queue.csv` (19,026 B)
-- are CRLF in the repo, so a naive fetch->write roundtrip corrupts
them (detected as strLen vs bytes_written mismatch: 36,521 chars ->
35,731 bytes, i.e. exactly the 790/740 line endings). Restoration
(`\n` -> `\r\n`, verified by line count == byte delta) makes the
sha256 pins verify 22/22. The 20 other inputs are LF and pass
as-is. Corollary of the 6d46d2f4 lesson: **normalize on push AND
restore on fetch; always verify pins after any byte transport.**

## Files

- `verify/input-pins-shv.txt` -- the 22-pin sha256 verification
  (PASS 22 / FAIL 0)
- `verify/shv-reexec-checks.txt` -- the re-execution and
  byte-comparison record
- `verify/shv-run1.log`, `verify/shv-run2.log` -- the two
  re-execution logs (byte-identical to each other and to the
  published `verify/run1.log`; sha256 `eb2ac47c...`)
- `MANIFEST-sha256` -- hashes of the four files above, computed on
  the exact pushed content (LF-only)

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping. This kit changes
no census numbers; it strengthens the evidence chain for the
already-published delta values. check.py / build.py not run (no
repo checkout; standing convention disclosure). User's computer
unreachable (scheduled task run).
