# n11 public verdict ledger refresh 1200z: 9 new results-gate sources consumed; measured rows 3,197 -> 3,224, class 5160 and 14165 win_hit, 0 conflicts (1200z long-lane, 2026-12-18)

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

Third full cross-source consolidation of every per-row verdict source
published on public main, successor to the 0700z refresh (commits
285c0772 + 739e8f54). Same script (public_ledger_refresh.py), same
160th-host baseline, same methodology; the only differences vs the
0700z publication are (a) nine NEW sources consumed and (b) the
coverage-summary metadata lines (kit name / snapshot time) updated for
this kit -- disclosed in full below.

New sources since the 0700z refresh (all dup-rows / stragglers
assemblies published by the 0800z, 0900z, 1000z and 1100z long-lane
sessions):

1. `n11-5160-duprows-assembly-0800z-20261218/output/results-gate-5160.csv`
   (1 row, r1415)
2. `n11-14165-14170-duprows-assembly-0900z-20261218/output/results-gate-14165.csv`
   (5 rows)
3. `n11-14165-14170-duprows-assembly-0900z-20261218/output/results-gate-14170.csv`
   (5 rows)
4. `n11-14161-14171-34197-duprows-assembly-1000z-20261218/output/results-gate-14161.csv`
   (5 rows)
5. `n11-14161-14171-34197-duprows-assembly-1000z-20261218/output/results-gate-14171.csv`
   (4 rows)
6. `n11-14161-14171-34197-duprows-assembly-1000z-20261218/output/results-gate-34197.csv`
   (1 row)
7. `n11-closedgroups-stragglers-assembly-1100z-20261218/output/results-gate-14171.csv`
   (1 row, r2777)
8. `n11-closedgroups-stragglers-assembly-1100z-20261218/output/results-gate-34197.csv`
   (1 row, r3058)
9. `n11-closedgroups-stragglers-assembly-1100z-20261218/output/results-gate-18683.csv`
   (4 rows)

Total: 67 results-gate CSV sources across 59 kits, every source
sha256-verified against its kit MANIFEST (X0: 67/67 MATCH, 0 MISMATCH,
0 NO-MANIFEST -- all 58 sources carried over from the 0700z run
re-verified byte-exact against the 0700z x0 pins before staging).

## Headline results

- measured rows: **3,197 -> 3,224 (+27)** (exactly the nine new
  sources; 0 rows changed, 0 rows removed -- the 0700z ledger is a
  strict row-level prefix of this one)
- distinct keys: 3,009 -> **3,015** (+6; 21 of the 27 new rows are
  duplicate keys already measured, consistent with the dup-rows
  assembly design of all nine sources)
- verdicts: WIN 676 -> **685** (+9), LOSS 2,495 -> **2,513** (+18),
  INDET **26** (unchanged)
- two_impl agreement rows: 2,388 -> **2,413** (+25)
- dup-key groups: 182 -> **203** (+21), all decisive-consistent
- **conflicts 0 in every category** (row key/legal/verdict/node/third,
  baseline, key-level WIN/LOSS, probe-range class ownership)
- class-health: win_hit 69 -> **71**, all_loss_full 7, all_loss_partial
  55 -> **54**, unmeasured 658 -> **657**
- **status changes vs the 160th baseline: 32** (0700z: 30). The two new
  ones vs 0700z: **class 5160: unmeasured -> win_hit (1/55, W1 L0)**,
  **class 14165: all_loss_partial -> win_hit (7/58, W2 L5)**.
- per-class row gains (classes already win_hit at 0700z, rows only):
  14165 2 -> 7/58, 14170 2 -> 7/58, 14161 2 -> 7/58, 14171 2 -> 7/56,
  34197 2 -> 4/56, 18683 2 -> 6/58 -- each exactly matching the
  projection published in the corresponding assembly kit.

## Determinism

Three full runs byte-identical (diff -r on all outputs). The script is
the 0700z publication with exactly these diffs (no logic change):

- docstring session line (0700z -> 1200z, with a note)
- `IN` staging path constant
- coverage-summary `kit` and `snapshot_utc` metadata strings

## Kit contents

- `scripts/public_ledger_refresh.py` -- the consolidation script
  (stdlib only, deterministic).
- `output/ledger-measured-rows.csv` -- 3,224 rows, the refreshed
  public ledger (canonical join of all 67 sources + 160th baseline).
- `output/class-health-refresh.csv` -- per-class health (789 classes).
- `output/per-root-refresh.csv` -- per-root (19 roots) rollup.
- `output/coverage-summary.json` -- machine-readable headline numbers.
- `output/conflicts.txt` -- all conflict lists (empty: 0 everywhere).
- `output/dup-key-groups.tsv` -- 203 duplicate-key groups.
- `output/delta-vs-160th.txt` -- delta vs the 160th baseline.
- `output/source-inventory.csv` -- the 67 consumed sources.
- `output/x0-inputs.txt` -- X0 sha256 verification transcript (67/67
  MATCH).

## Reproduction

Stage the 67 source CSVs + 59 kit MANIFESTs + the 160th baseline
(class-health.csv, measured-rows.csv) with "/" -> "__" naming (see
source-inventory.csv for the list), then:

```
python3 scripts/public_ledger_refresh.py <input_dir> <output_dir>
```

## Notes

- The INDET 26 rows are unchanged (cap-dependent; the r7784 third-cap
  raise remains a mount-recovery candidate).
- The closed-groups-derived assembly lane is EXHAUSTED (1100z survey:
  132 ledger + 20 published-CSV + 6 assembled = 158/158 disjoint
  partition). The remaining unmeasured rows of completed lanes have
  worklist-unique keys only in the mount-side probe-worklist; a
  rows-facts publication from a mount-access session closes them.
- This refreshed class-health (71 win_hit / 7 all_loss_full /
  54 all_loss_partial / 657 unmeasured) is the coordinator input for
  certificate-candidate selection (win_hit classes are re-selection
  currency).
