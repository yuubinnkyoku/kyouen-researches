# n11 class-11602 battery (2330z, 2026-12-18): IN-PROGRESS snapshot 1 — the
# next unclaimed r6 fail-closed queue item 11602@56, 3/56 unknown cost
# children measured so far, ALL LOSS(2) two-impl (no WIN child yet; battery
# continues in later sessions from done markers)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. Nothing here is a class-level closure yet.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 11602 (viable_rank
11 under ifadopted_r6/r6w, unknown_now 56, groups_served 4) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue after the
WIN-excluded 5343/13342/15601/5473/16957/11566 (11566 excluded at the FIRST
key by the 2315z session), 8816 (r6w-excluded), and the in-flight 3392
(2050z) / 6547 (1915z+2230z) / 25487+26776 (2010z) / 9211 (2130z). Claim
pushed before the battery
(`research/claims/2026-12-18-2330z-11602-battery-claim.md`, commit 57ab4b28).

Targets: the 56 worklist rows of
`n11-next-bracket-r6-worklist-1700z-20261218` (next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38)
where serves_classes contains 11602. All 56 keys are serves_count 1 (no
dual-service keys); machine cross-checked at staging against the published
key files of every in-flight battery (3392/6547/9211/25487/26776): overlap 0.
Worklist priorities 40..1058 (the priority-40 key is among the cheapest of
the whole published worklist), mean legal 95.7 (min 82, max 104).

## Snapshot-1 results (23:22-23:30Z, 3 keys, all LOSS(2) two-impl)

`output/costchild-verdict-11602.csv` (gate 4/4 node-exact each; third A/B
pair-identical each; nodes gate/third):

- 404168 1152921504606912512:65541 legal 90 @5,619,315 / @6,532,947
- 404199 1152921504606912512:65545 legal 98 @4,331,353 / @4,990,406
- 404216 1152921504606912512:65553 legal 98 @5,351,576 / @6,188,279

All legal probes matched the worklist legal (fail-closed, 0 mismatches).
All 3 keys share the lo=1152921504606912512 prefix (the class_lo
neighborhood; worklist priorities 40-42).

## Bank status (adoption-pending)

11602: **3/56 banked, 0 WIN children so far**. If all 56 keys measure
LOSS, 11602 becomes a free-closure candidate under ifadopted_r6. Any WIN ->
excluded_now (stop-at-first-WIN halt).

## Resume

- 53 unknown keys remain; next unmeasured in priority order: 404242
  (1152921504606912512:65569, legal 98; gate pp1-pp3 already banked in the
  published raw when this snapshot was cut). The driver
  `scripts/measure_11602.sh` is resume-safe (per-key done markers; per-pass
  skip); run in foreground slices with a wall budget. Partial snapshots are
  publishable as-is.
- k18cal START bracket reproduced both pins byte-exactly at 23:22Z (gate
  `88,0,15000000,2,2794769` 2 passes; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792). The END
  bracket runs when the battery completes (or manually at a
  stop-at-first-WIN halt — the 2315z lesson about the driver's END-block
  gap is recorded).
- Engine pins and keys file are in the kit; verify shas before resuming.
