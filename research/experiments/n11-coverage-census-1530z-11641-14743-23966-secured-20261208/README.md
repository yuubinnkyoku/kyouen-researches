# n11 coverage census 1530Z: classes 11641 (35th), 14743 (36th) and 23966 (37th) secured classes machine-confirmed (2026-12-08 ~15:36-16:0xZ, long-term-lane session)

Fresh union re-run of the pinned dup-key ledger v2 + class-closeout
planner scripts (byte-identical to the published 1140Z census kit
scripts; only the gather DIRS list changed, +2 entries: the
14168 lane launched ~12:05Z and the r1538-r1560-r1827 third-60M
battery output dir, both after the 1140Z gather window; the battery
is third-only and carries no r*.done markers by design) over a NEW
raw done-marker snapshot, taken while seven lanes were mid-flight.
Three new secured classes are machine-confirmed at the coverage
level: class 11641 (55/55 rows; LANE11641_DONE 13:51:25Z; 229th kit
published, independently re-parsed ALL PASS by the 15:12Z session
with across-budget two-impl 55/55) becomes the 35th secured class,
class 14743 (55/55 rows; LANE14743_DONE 13:45:14Z; 228th kit
published, independently re-parsed ALL PASS by the 15:20Z session
with a battery-crosscheck addendum by the 15:12Z session) becomes
the 36th, and class 23966 (55/55 rows; LANE23966_DONE 15:35:13Z)
becomes the 37th. Verdicts are NOT consumed; "secured" here is a
coverage statement only (every worklist row of the class carries a
raw gate record or ledger coverage); every row stays
adoption-pending scratch; WIN/LOSS adjudication remains with the
chain owner. The standard 11x11 empty board and all closure classes
remain UNKNOWN.

## Results (output/, determinism re-run byte-identical, see verify/)

- snapshot: 9,627 snapshot lines, 45 sections (48 gather dirs; the
  221st third-60M battery, the r1399 third-60M battery and the
  r1538-r1560-r1827 third-60M battery carry no r*.done markers by
  design - third-only batteries); all 45 headers unique; 3,182
  markers (1,659 gate + 1,523 third); the 5 line-aligned parts
  reassemble byte-exact (cmp).
- **Torn-first-gather incident (disclosed, repaired):** the first
  gather invocation was killed by the execution-environment
  280s timeout right after writing the 5690 section header,
  leaving ONE orphaned duplicate header line with no content
  (preserved as input/raw-done-snapshot.txt.torn-1st-gather on the
  mount, not published; same incident class as the 1140Z census).
  The resumed gather re-wrote the 5690 section completely. The
  orphaned header was removed; the ledger/planner outputs are
  byte-identical with and without it (cmp, machine-checked),
  confirming it carried no records. The timeout also killed this
  session's two lane drivers (14171/14161), which were relaunched
  resume-safe with zero completed-pass loss (see the session log).
- raw gate rows 1,659 / raw third rows 1,523 / ledger coverage rows
  1,259 (pinned ledger-measured-rows input, not regenerated);
  measured rows (union) 2,353 (raw 1,659 + ledger-only 694);
  **measured keys 2,175 of 59,962 (+141 vs the 1140Z census's
  2,034)**.
- **row-secured classes: 37 (== key-secured 37; +3 vs the 1140Z
  census's 34): newly secured 11641, 14743, 23966.**
  key-secured-but-not-row-secured: 0.
- dup groups: 3,597; closed groups (>=2 raw gate members): 18, all
  18 PASS node-exact, 0 FAIL, 0 verdict-only; same-row gate true
  conflicts: 0.
- closeout-queue head (rank, class, remaining_keys, measured/rows):
  1) 25835: 9 remaining (44/53; lane log-active, rank 1 for the
  first time), 2) 16008: 14 (41/55), 3) 15453: 16 (39/55), 4) 34912:
  20 (34/54), 5) 14171: 37 (18/56), 6) 14165: 38 (20/58), 7) 5160:
  41 (14/55), 8) 5746: 42 (16/58), 9) 14168: 42 (15/58), 10) 14161:
  43 (14/58), 11) 15601: 46 (10/56), 12) 1016: 48 (7/55), 13) 34197:
  49 (7/56; a session launched it at ~15:41Z, after this census's
  snapshot window for that dir).

## Integrity (verify/)

- Determinism: dupkey_ledger_v2.py + class_planner.py re-run from
  the pinned inputs after the first full run; all five outputs
  byte-identical (cmp) across runs (also byte-identical across the
  torn-header repair).
- Snapshot integrity (verify/integrity-run.log): 45 sections
  verified; 38 quiescent sections byte-identical to the live lane
  dirs; 7 sections drifted (verify/active-drift.log), ALL of them
  lanes with a driver running at check time (25835, 34912, 5160,
  5746, 34197, 15601, 14161) - file-list growth only, expected
  mid-flight drift, no quiescent section drifted.

## Inputs (pinned, on the knowledge mount; not republished here)

- probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (asserted by both scripts at run time).
- ledger-measured-rows.csv part1of2+part2of2 (pinned input, not
  regenerated; byte-identical copies of the 1140Z census kit's
  inputs), results-170th-kit.md, results-180th-shv.md (same).
- raw-done-snapshot.txt gathered 15:36-15:44Z by
  scripts/gather_snapshot_v2.sh (resumable; .gather-progress.txt
  shows all 48 dirs).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed by this census; all
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention).
