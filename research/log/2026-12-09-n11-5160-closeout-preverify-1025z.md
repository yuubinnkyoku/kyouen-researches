# 5160 lane closeout preverify (2026-12-09 10:25Z)

Read-only closeout preverify of the class-5160 lane (mount
`_n11-167th-class5160-lane/output/`, 55 rows r1396-r1450,
LANE5160_DONE 10:10:31Z). Third-party session: this session reclaimed
the dead driver (claim 02e93683 10:05Z, pushed BEFORE relaunch; owner
driver died 09:31:00Z just after START r1450, 31.5 min silence, zero
r1450 files, no new claimant on main) and relaunched it 10:03:27Z
(SKIP-guarded, resume-safe, pins 3/3 re-verified); the relaunched
driver completed r1450 in 7 minutes. No owner closeout preverify was
on main at 10:16Z, so this session ran one; nothing was written to the
lane dir.

preverify_5160.py (S1-S8), adapted from preverify_8583.py (184 OK).

## Result

**PREVERIFY_OK=174 / PREVERIFY_BAD=0, two runs byte-identical
(exit 0 both).**

- S2: pinned worklist sha re-verified; class-5160 = exactly 55 rows;
  all 110 done files are pinned worklist rows.
- S3: 55/55 gate verdicts re-derived from 4/4 raw replays at the done
  cap, node-exact, key/legal == worklist. Distribution 41W/14L/0I.
- S4: 55/55 thirds re-derived from A/B raws (resolved: pair
  node-identical, wall excluded; INDET: A-side runlimit:cap verified
  at every cap). 40W/13L/2I.
- S5: **53/53 resolved-third two-impl agreement**, zero conflicts.
  2 two-impl-open rows: r1399 (gate 2 @25884778 @30M, third INDET
  @30M) and r1449 (gate 1 @26964405 @30M, third INDET @30M). External
  high-cap battery for these two rows is chain-owner work; no battery
  kit published at preverify time.
- S7: 79 lane-log START lines all agree with the worklist (includes
  the dead driver's 09:31:00 START r1450 and the relaunch's 10:03:30
  START r1450 - identical key/legal, no drift across the death).
- S8: dup map r1396..r1450 recomputed from the pinned worklist =
  exactly 3 dup rows: r1415==r2558, r1416==r3625, r1430==r2464.
  All 3 partners UNMEASURED at the pinned 22:30Z census snapshot
  (ledger + raw-done-snapshot re-checked): byte-check obligations
  recorded, activating upon partner measurement. This lane's values
  pinned: r1415 "1 4318696 15000000", r1416 "1 4005442 15000000",
  r1430 "1 3826299 15000000".

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (5160 included)
remain UNKNOWN at all times; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn bookkeeping, not game outcomes or distances; check.py /
build.py not run (no repo checkout, customary disclosure); computer
unreachable (scheduled-task run).

## Files

- preverify_5160.py - pinned verifier (S1-S8)
- preverify-output.txt - run 1 (exit 0)
- preverify-output-run2.txt - run 2 (exit 0, byte-identical)
- snapshot.txt - sorted (name, size) listing of the lane output dir
- hashes-manifest.txt - sha256 of every file consumed
- MANIFEST-sha256
