# n11 public verdict ledger refresh 0700z: results-gate-11426 + results-gate-8583 consumed; measured rows 3,132 -> 3,197, class 11426 and 8583 win_hit, 0 conflicts (0700z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All 3,197 rows are adoption-pending
  scratch. WIN/LOSS adjudication is chain-owner only.
- `verdict` values (1/2/0) are **per-row df-pn engine results at a cap**,
  NOT board verdicts. 1 = WIN, 2 = LOSS, 0 = INDET at cap.
- **No new measurements.** Joins only. check.py / build.py NOT run (no
  repo checkout; convention disclosure). PC unreachable (scheduled
  task): no mount, no bank.

## What this is

Second full cross-source consolidation of every per-row verdict source
published on public main, successor to the 0520z refresh (commit
14427011). Same script (public_ledger_refresh.py), same 160th-host
baseline, same methodology; the only differences vs the 0520z
publication are (a) two NEW sources consumed and (b) the
coverage-summary metadata lines (kit name / snapshot time) updated
for this kit -- disclosed in full below.

New sources since the 0520z refresh:

1. `n11-11426-gather-extract-0550z-20261218/output/results-gate-11426.csv`
   (59 rows, assembled by the 0550z session from the byte-exact gather
   blob of the completed 11426 lane).
2. `n11-8583-duprows-assembly-0650z-20261218/output/results-gate-8583.csv`
   (6 dup-key rows, assembled this session from published preverify
   transcripts + census snapshot + pins + partner ledger rows).

Total: 58 results-gate CSV sources across 55 kits, every source
sha256-verified against its kit MANIFEST (X0: 58/58 MATCH, 0
MISMATCH, 0 NO-MANIFEST -- cleaner than the 0520z run, whose single
NO-MANIFEST was the 160th helper file, not staged this time).

## Headline results

- measured rows: **3,132 -> 3,197 (+65)** (59 + 6, exactly the two new
  sources; 0 rows changed, 0 rows removed -- the 0520z ledger is a
  strict prefix of this one at row level)
- distinct keys: 2,955 -> **3,009** (+54; all 6 of 8583's rows are
  duplicate keys already measured, 0 new keys from 8583)
- verdicts: WIN 670 -> **676** (+6: 11426's 4 + 8583's 2), LOSS 2,436
  -> **2,495** (+59), INDET **26** (unchanged)
- two_impl agreement rows: 2,324 -> **2,388** (+64)
- dup-key groups: 171 -> **182** (+11), all decisive-consistent
- **conflicts 0 in every category** (row key/legal/verdict/node/third,
  baseline, key-level WIN/LOSS, probe-range class ownership)
- class-health: win_hit 67 -> **69**, all_loss_full 7, all_loss_partial
  55, unmeasured 660 -> **658**
- **status changes vs the 160th baseline: 30** (0520z: 28). The two new
  ones vs 0520z: **class 11426: unmeasured -> win_hit (59/59, W4 L55)**,
  **class 8583: unmeasured -> win_hit (6/58, W2 L4)**.

## Determinism

Three full runs byte-identical (diff -r on all outputs). The script is
the 0520z publication with exactly these diffs (no logic change):

- docstring session line (0520z -> 0700z, with a note)
- `IN` staging path constant
- coverage-summary `kit` and `snapshot_utc` metadata strings

## Kit contents

- `scripts/public_ledger_refresh.py` -- the consolidation script
  (stdlib only, deterministic).
- `output/ledger-measured-rows.csv` -- 3,197 rows, the refreshed
  public ledger (canonical join of all 58 sources + 160th baseline).
- `output/class-health-refresh.csv` -- per-class health (789 classes).
- `output/per-root-refresh.csv` -- per-root (19 roots) rollup.
- `output/coverage-summary.json` -- machine-readable headline numbers.
- `output/conflicts.txt` -- all conflict lists (empty: 0 everywhere).
- `output/dup-key-groups.tsv` -- 182 duplicate-key groups.
- `output/delta-vs-160th.txt` -- delta vs the 160th baseline.
- `output/source-inventory.csv` -- the 58 consumed sources.
- `output/x0-inputs.txt` -- X0 sha256 verification transcript (58/58
  MATCH).

## Reproduction

Stage the 58 source CSVs + 55 kit MANIFESTs + the 160th baseline
(class-health.csv, measured-rows.csv) with "/" -> "__" naming (see
source-inventory.csv for the list), then:

```
python3 scripts/public_ledger_refresh.py <input_dir> <output_dir>
```

## Notes

- The INDET 26 rows are unchanged (cap-dependent; the r7784 third-cap
  raise remains a mount-recovery candidate).
- Class 8583's remaining 52 rows are measured (lane-complete 58/58)
  but not assemblable from public main: their worklist-unique keys
  exist only in the mount-side probe-worklist. A rows-facts publication
  (rows 6376-6433) closes them; see the 0650z kit README.
- This refreshed class-health is the coordinator input for
  certificate-candidate selection (win_hit classes are re-selection
  currency).
