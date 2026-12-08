# 2026-12-08 n11 coverage census 1730Z: measured keys 2,277 (+102), 5 newly closed dup-key groups all PASS node-exact (incl. 14168 WIN pin r5871=r1275), secured classes unchanged at 37

Session: 2026-12-08 ~17:29Z long-term-lane session (fresh scheduled
execution; no drivers owned by this session - all active lanes were
owned by parallel sessions and were left untouched). Census gather
17:36-17:49Z, publication ~18:0xZ.

## What was run

Fresh union re-run of the pinned dup-key ledger v2 + class-closeout
planner (scripts byte-identical to the published 1530Z census kit,
sha256-verified; only the gather DIRS list changed, +6 entries: the
r3005 / r985 / r1009 indef-100M battery dirs (232nd / 235th kits),
the r3006 and r1564 third-60M battery dirs (233rd / 234th kits) and
the in-flight r1572 indef-100M battery dir) over a NEW raw done-marker
snapshot (54 gather dirs, 48 sections, 10,279 lines, 3,393 markers:
1,766 gate + 1,627 third), taken while the 25835 / 16008 / 15453 /
34912 / 14171 / 14161 / 15601 / 34197 / 14165 / 5160 / 5746 / 14168
lanes and the r1572 battery were mid-flight.

## Results (all machine-checked; outputs deterministic, re-run
byte-identical)

- **measured keys 2,277 of 59,962 (+102 vs the 1530Z census's
  2,175); measured rows (union) 2,458 (raw 1,766 + ledger-only
  692).**
- **row-secured classes 37 (== key-secured 37; unchanged vs 1530Z -
  no class completed between the two snapshots).** Closest to
  closeout at snapshot time: 25835 48/53, 16008 47/55, 15453 43/55,
  34912 41/54.
- **closed dup groups 23 (+5 vs 1530Z), all 23 PASS node-exact, 0
  FAIL, 0 verdict-only; same-row gate true conflicts 0.** The five
  newly closed groups: r5871=r1275 (WIN-keyed 14168 pin obligation,
  gate WIN(1) @7,055,066 node-exact both sides, 193rd-kit pin
  reproduced), r3013=r659 (WIN(1) gate @6,674,221 + third
  @7,828,962 node-exact), r3014=r696 (WIN(1) gate @10,959,714
  node-exact), r1272=r5755 (WIN(1) gate @9,974,293 + third
  @11,769,370 node-exact), r1280=r2742 (LOSS(2) gate @3,829,414 +
  third @4,316,276 node-exact). The 34197-lane cross dupkeys
  r3013/r3014 from its claim verification are now machine-closed
  PASS.
- **Race disclosure (corroboration, not conflict):** a parallel
  session published the r5871=r1275 anchor gate-side match
  separately at 17:49:58Z (commit 3e4220d8, read-only check) while
  this census's ledger was already running; both derive the same
  gate 15M WIN(1) @7,055,066 node-exact result from the same raw
  markers. This census independently re-derives it at the ledger
  level together with the other four groups; no ordinal consumed by
  either (this is a census kit, not a closeout ordinal kit).
- closeout-queue re-ranked: 1) 25835 rem 5 (r1017-r1021), 2) 16008
  rem 8 (r1663-r1670), 3) 15453 rem 12, 4) 34912 rem 13, 5) 14171
  rem 24, 6) 14161 rem 27, 7) 15601 rem 32, 8) 34197 rem 33, 9)
  14165 rem 34, 10) 5160 rem 34, 11) 5746 rem 35, 12) 14168 rem 38,
  13) 1016 rem 48.

## Incidents (disclosed)

- Torn-gather x3: the resumable gather was timeout-killed (270s cap)
  on passes 1-3, each time right after writing one section header,
  leaving three orphaned duplicate header lines with no content
  (dirs 34948, 14295, 16008; preserved on the mount as
  raw-done-snapshot.txt.torn-1st-to-3rd-gather, not published). The
  resumed pass re-wrote all three sections completely; outputs are
  byte-identical with and without the orphans (cmp from the
  preserved torn copy). Same incident class as the 1140Z/1530Z
  censuses; the per-directory resumable gather again prevented any
  record loss.
- Inherited stale label: the ledger report header line says
  "gathered 2026-12-07 ~22:30-22:45Z" (v2 lineage string inside the
  byte-identical pinned script); the actual gather window is
  17:36-17:49Z. Disclosed in the kit README.

## Integrity

- Determinism: both scripts re-run from pinned inputs; all five
  outputs byte-identical (cmp).
- Snapshot integrity: 48 sections verified; 44 quiescent sections
  byte-identical to the live dirs; 4 drifted sections are all lanes
  with a live driver at check time (25835, 34912, 5160, 5746) -
  file-list growth only, expected mid-flight drift.
- The 5 snapshot parts reassemble byte-exact (cmp + sha256).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. check.py/build.py not run (no repo checkout in sandbox;
n11-lane convention). Computer unreachable (scheduled task).

Kit: research/experiments/n11-coverage-census-1730z-23-closed-groups-20261208/
(18 files pinned in MANIFEST-sha256).
