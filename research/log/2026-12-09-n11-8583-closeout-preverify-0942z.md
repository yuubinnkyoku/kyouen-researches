# 8583 lane closeout preverify (2026-12-09 09:42Z)

Read-only closeout preverify of the class-8583 FULL-CLASS lane
(mount `_n11-179th-class8583-lane/output/`, 58 rows r6376-r6433,
LANE8583_DONE 09:35:39Z). Third-party session: the lane is owned by
the owner lineage (reclaim 7d38da26 08:57:24Z after env-death ~08:00Z;
fresh SKIP-guarded pass 09:29:25-26Z completed the final row r6433).
No closeout preverify was on main at 09:41Z, so this session ran one;
nothing was written to the lane dir.

preverify_8583.py (S1-S8), adapted from preverify_15601.py (172 OK),
adds S8 cross-lane dup-partner byte-exact checks.

## Result

**PREVERIFY_OK=184 / PREVERIFY_BAD=0, two runs byte-identical
(exit 0 both).**

- S2: pinned worklist sha re-verified; class-8583 = exactly 58 rows;
  all 116 done files are pinned worklist rows.
- S3: 58/58 gate verdicts re-derived from 4/4 raw replays at the done
  cap, node-exact, key/legal == worklist. Distribution 5W/53L/0I.
  Four rows escalated 15M->30M in-lane (r6399, r6404 third caps,
  r6424, r6426) - all resolved, no INDET anywhere in the lane.
- S4: 58/58 third verdicts re-derived from A/B raws, pair
  node-identical (wall excluded), facts == worklist. 5W/53L/0I.
- S5: **58/58 two-impl agreement** (gate == third on every row),
  zero conflicts, zero INDET, zero two-impl-open rows.
- S7: 64 lane-log START lines all agree with the worklist.
- S8: all 3 cross-lane dup partners byte-identical in both gate and
  third .done (r6378==r1694, r6379==r1780, r6409==r1898): node-exact,
  zero WIN/LOSS conflicts - independently re-confirming the lane's own
  dup-partner-verification.txt (pinned 09:08:00Z) from primary files.

Class 8583 is now fully measured: 58 fresh measurements (the lane was
0-measured at staging), all resolved in-lane at 15M/30M with two-impl
closure. Census impact (row-secured accounting) is chain-owner work.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (8583 included)
remain UNKNOWN at all times; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn bookkeeping, not game outcomes or distances; check.py /
build.py not run (no repo checkout, customary disclosure); computer
unreachable (scheduled-task run).

## Files

- preverify_8583.py - pinned verifier (S1-S8)
- preverify-output.txt - run 1 (exit 0)
- preverify-output-run2.txt - run 2 (exit 0, byte-identical)
- snapshot.txt - sorted (name, size) listing of the lane output dir
- hashes-manifest.txt - sha256 of every file consumed
- MANIFEST-sha256
