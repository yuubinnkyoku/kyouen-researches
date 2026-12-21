# n11 public verdict ledger refresh 1300z: the 16513 third-assembly CSV consumed as the 68th source; measured rows 3,224 (unchanged), two_impl 2,413 -> 2,415, 0 conflicts (1300z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All 3,224 rows are adoption-pending
  scratch. WIN/LOSS adjudication is chain-owner only.
- `verdict` values (1/2/0) are **per-row df-pn engine results at a cap**,
  NOT board verdicts. 1 = WIN, 2 = LOSS, 0 = INDET at cap.
- **No new measurements.** Joins only. check.py / build.py NOT run (no
  repo checkout; convention disclosure). PC unreachable (scheduled
  task): no mount, no bank.

## What this is

Fourth full cross-source consolidation of every per-row verdict source
published on public main, successor to the 1200z refresh (commits
4b7e9a86 + 4e785921). Same script (`public_ledger_refresh.py`), same
160th-host baseline, same methodology; the only differences vs the
1200z publication are (a) ONE new source consumed, (b) the staging
path constant, and (c) the coverage-summary metadata lines -- all
disclosed in full below.

New source since the 1200z refresh (published by the same 1200z
session as its 4th installment, commit a78c8cc8):

1. `n11-16513-third-assembly-1200z-20261218/output/results-gate-16513.csv`
   (2 rows: r660, r695 -- third-impl evidence only. The kit's own
   README documents that its `verdict`/`nodes` columns restate the
   16513 lane-gate primary node-exact, so the only NEW information is
   in the `third_*` columns: third_verdict=1, third_nodes
   32,196,566 / 33,618,952, third_cap=60,000,000, third_pair=
   identical.)

Total: **68 results-gate CSV sources across 60 kits**, every source
sha256-verified against its kit MANIFEST (X0: 68/68 MATCH, 0 MISMATCH,
0 NO-MANIFEST -- all 67 carried-over sources re-fetched and re-verified
this session, not reused from the 1200z run).

## Headline results

- measured rows: **3,224 (unchanged)** -- both rows of the new source
  are duplicate keys already measured, exactly as preverified in the
  16513 third-assembly kit (`output/preverify.txt`, LEDGER_OK line)
- distinct keys: **3,015** (unchanged), WIN **685** / LOSS **2,513** /
  INDET **26** (all unchanged)
- two_impl agreement rows: 2,413 -> **2,415 (+2)** -- exactly the
  published preverify projection; rows 660/695 of class 16513 gain
  decisive third-impl agreement at cap 60M
- dup-key groups: **203** (unchanged), all decisive-consistent
- **conflicts 0 in every category** (row key/legal/verdict/node/third,
  baseline, key-level WIN/LOSS, probe-range class ownership)
- class-health unchanged: win_hit **71**, all_loss_full **7**,
  all_loss_partial **54**, unmeasured **657** (status changes vs the
  160th baseline: 32, same set as the 1200z refresh)

## Ledger delta vs the published 1200z ledger (machine-verified)

The published 1200z ledger CSV (sha256 4b242a73..., fetch-verified
against the 1200z kit MANIFEST) was diffed against this kit's ledger:

- exactly **2 changed lines: rows 660 and 695** (class 16513)
- changed fields only: `third_verdict` (empty -> 1), `third_nodes`
  (empty -> 32,196,566 / 33,618,952), `third_cap` (empty -> 60000000),
  `third_pair` (empty -> identical), `two_impl` (0 -> 1), and the
  `sources` list (gains `16513-third-assembly-1200z-20261218:
  results-gate-16513.csv`)
- the other 3,222 rows are byte-identical
- `class-health-refresh.csv`, `per-root-refresh.csv`,
  `dup-key-groups.tsv`, `delta-vs-160th.txt` are **byte-identical** to
  the 1200z publication; `coverage-summary.json` differs only in the
  four expected lines (kit name, snapshot_utc, two_impl 2413 -> 2415,
  sources_consumed 67 -> 68)

## Source-set completeness audit (this session)

GitHub code search `results-gate in:path extension:csv` over the repo:
**69 files = the 68 consumed here + 1 dryrun**
(`n11-185th-lane-midflight-audit2-0735z-20261216/output/
results-gate-14102-dryrun.csv`, 43 rows, a strict subset of the 185th
harvest 14102 rows -- excluded, same judgment as the 1200z audit).
The parallel 0900z session (`failure-q012-gap`, commits
f8da6d98..0120d70f) published failure-census JSON outputs and K
items only, no verdict CSVs. Public unconsumed verdict evidence
remains exhausted; the next ledger gains need mount-side rows-facts
publication (probe-worklist keys) or new lane measurements.

## Determinism

Three full runs byte-identical (diff -r on all outputs). The script is
the 1200z publication with exactly these diffs (no logic change):

- docstring session line (1200z -> 1300z, with a note)
- `IN` staging path constant (in3 -> in4)
- coverage-summary `kit` and `snapshot_utc` metadata strings

## Kit contents

- `scripts/public_ledger_refresh.py` -- the consolidation script
  (stdlib only, deterministic).
- `output/ledger-measured-rows.csv` -- 3,224 rows, the refreshed
  public ledger (canonical join of all 68 sources + 160th baseline).
- `output/class-health-refresh.csv` -- per-class health (789 classes).
- `output/per-root-refresh.csv` -- per-root (19 roots) rollup.
- `output/coverage-summary.json` -- machine-readable headline numbers.
- `output/conflicts.txt` -- all conflict lists (empty: 0 everywhere).
- `output/dup-key-groups.tsv` -- 203 duplicate-key groups.
- `output/delta-vs-160th.txt` -- delta vs the 160th baseline.
- `output/source-inventory.csv` -- the 68 consumed sources.
- `output/x0-inputs.txt` -- X0 sha256 verification transcript (68/68
  MATCH).

## Reproduction

Stage the 68 source CSVs + 60 kit MANIFESTs + the 160th baseline
(class-health.csv, measured-rows.csv) with "/" -> "__" naming (see
source-inventory.csv for the list), then:

```
python3 scripts/public_ledger_refresh.py <output_dir>
```

## Notes

- The INDET 26 rows are unchanged (cap-dependent; the r7784 third-cap
  raise and the remaining unmeasured lane rows remain
  mount-recovery candidates).
- This refreshed class-health (71 win_hit / 7 all_loss_full /
  54 all_loss_partial / 657 unmeasured) is unchanged from the 1200z
  refresh and remains the coordinator input for certificate-candidate
  selection (win_hit classes are re-selection currency).
- own-bug (disclosed, no effect on any output): the locally saved copy
  of the 1200z script initially retained the transport wrapper line
  ("successfully downloaded text file (SHA: ...)") as its first line;
  the first run failed with an immediate Python syntax error, the
  wrapper was stripped, and the clean copy was verified byte-exact
  against the 1200z kit MANIFEST pin (sha256 f9edee55...) before the
  three recorded runs.
