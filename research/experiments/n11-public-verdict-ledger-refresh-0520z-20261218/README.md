# n11 public-main verdict-consolidation ledger refresh (0520z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row in the ledger is adoption-pending
  scratch. WIN/LOSS adjudication is chain-owner only.
- `result` values (1/2/0) are **per-row df-pn engine results at a cap**, NOT
  board verdicts. 1 = WIN, 2 = LOSS, 0 = INDET at cap (cap-dependent).
- No new measurements were made in this kit. **Joins only.**
- check.py / build.py were NOT run (no repo checkout in this session;
  convention disclosure per AGENTS.md).
- PC unreachable (scheduled task): no mount, no bank, no measurement runs.

## What this is

The 160th-host public ledger
(`n11-verdict-consolidation-ledger-one-hundred-sixtieth-host`, 2026-12-07,
1,143 measured rows) predates every lane-completion / harvest / segment
battery kit published since. The 1515z (12-14) mount-side audit explicitly
excluded measurements that exist only in kits and were never banked on
mount. This kit closes that gap on the public-data side: it consolidates
**every per-row verdict source published on public main** (56 assembled
`results-gate-*.csv` files, including copies republished inside
xcheck/reference kits) with the 160th baseline into ONE refreshed,
independently-checkable public ledger.

Positioning vs the 0420z third-party xcheck
(`n11-185th-harvest-farrow6-claim-xcheck-0420z-20261218`): that kit
re-derived XR 56/56 within the 185th harvest kit's own inputs. This kit is
complementary: whole-public-data consolidation + 0-conflict merge audit +
class-health refresh across all kits.

## Headline results

| metric | 160th baseline | this refresh |
|---|---|---|
| measured rows | 1,143 | **3,132** (+1,989) |
| distinct keys covered | 992 | **2,955** |
| WIN / LOSS / INDET rows | 292 / 848 / 3 | **670 / 2,436 / 26** |
| two_impl agree rows | - | 2,324 |
| classes win_hit | 44 | **67** |
| classes all_loss_full | 2 | **7** |
| classes all_loss_partial | 62 | 55 |
| classes unmeasured | 681 | 660 |

- **Merge-safety: 0 conflicts of every audited type** (row key/legal/verdict/
  node/third, baseline agreement, key-level WIN/LOSS, probe-range class
  ownership). All **171 duplicate-key groups agree decisively**.
- **X0 input integrity: 56/56 MATCH** against each source kit's
  MANIFEST-sha256 (the single NO-MANIFEST entry is the 160th kit's
  `manifest-paths-all.txt` helper listing, which no manifest covers by
  design; disclosed, not consumed as a verdict source).
- **Determinism: 3 consecutive runs byte-identical** (out-run1/2/3 diff-clean).

### Newly all_loss_full classes (5)

1016, 10237, 11779, 19299, 20417 (19299 and 20417 upgraded from
all_loss_partial; baseline already had 10968, 23482).

### Status changes (28)

- unmeasured -> win_hit (18): 5535, 5596, 5690, 6040, 6203, 7791, 8247,
  8956, 9001, 11490, 11641, 14295, 14338, 14743, 15453, 16008, 34912, 34948
- unmeasured -> all_loss_full (3): 1016, 10237, 11779
- all_loss_partial -> win_hit (5): 12857, 14102, 14168, 20423, 23966
  (notably 14102, the 185th lane target, now win_hit with 14 wins)
- all_loss_partial -> all_loss_full (2): 19299, 20417

All 26 INDET rows are listed in coverage-summary.json (`indef_rows`); they
remain cap-dependent and adjudicate nothing.

## Kit contents

- `scripts/public_ledger_refresh.py` - the consolidation script (pure joins;
  re-runnable end-to-end from the fetched inputs; deterministic).
- `output/ledger-measured-rows.csv` - 3,132-row consolidated ledger
  (probe_order, key, legal, serving_class, verdict, verdict_label,
  decisive/third caps+nodes, two_impl, sources).
- `output/class-health-refresh.csv` - 789-class health, base vs now.
- `output/per-root-refresh.csv` - per-root (0/1/2) rollup.
- `output/coverage-summary.json` - all headline numbers, status changes,
  INDET rows, dup-group and conflict tallies.
- `output/conflicts.txt` - all-zero conflict report.
- `output/dup-key-groups.tsv` - 171 duplicate-key groups, member rows and
  verdicts, all decisive-agree.
- `output/delta-vs-160th.txt` - full delta vs the 160th baseline.
- `output/x0-inputs.txt` - per-input sha256 verification vs kit manifests.
- `output/source-inventory.csv` - all 56 consumed sources with kit, relpath,
  csv class and role (primary/copy).

## Method / verification notes

- Row -> class mapping uses the 160th class-health probe-range tiling
  (probe_min/probe_max tile [1, 63758] gaplessly; verified in-script).
- Worklist pin: 63,758 rows / 59,962 keys, sha256
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`.
- Transport caveat (recorded for reproducibility): the GitHub
  file-contents transport prepends one `\n` to file bodies; true blob
  sha256 requires stripping the first byte. Verified against manifest
  hashes on 3 files before adopting; all consumed CSVs were stripped.
- Inputs were fetched at 05:07-05:10Z; commits between then and publication
  (05:22Z) were checked and contain no new per-row verdict sources, so the
  56-source set is complete for verdict CSVs on main at publication time.

## Reproduction

Fetch the 56 sources listed in `output/source-inventory.csv` (plus the 160th
baseline kit files) from main, strip the leading transport newline, place
under `in/` (with `/` -> `__` filename mapping), then:

```
python3 scripts/public_ledger_refresh.py <out-dir>
```

Outputs are byte-deterministic; compare against `output/`.
