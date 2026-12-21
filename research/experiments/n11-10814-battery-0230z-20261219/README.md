# n11 class-10814 battery (0230z, 2026-12-19): COMPLETE — WIN child 380739 at
# the 50th key, two-impl confirmed; class 10814 excluded_now under
# measurement adoption (projection, adoption-pending)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. "10814 excluded_now" is a measurement-
  adoption projection, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 10814 (viable_rank
16 under ifadopted_r6/r6w, unknown_now 56, groups_served 26) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue after the
WIN-excluded 5343/13342/15601/5473/16957/11566/11602/23426/29046 and 8816
(r6w-excluded), with the in-flight 3392 (2050z+2335z) / 6547 (1915z+2230z) /
9211 (2130z+0050z) / 25487+26776 (2010z) / 17061 (0015z) / 7948 (0150z).
Claim pushed before the battery
(`research/claims/2026-12-19-0230z-10814-battery-claim.md`, commit 4faa6897).

Targets: the 56 class-10814 rows of the published r6 worklist
(`n11-next-bracket-r6-worklist-1700z-20261218`,
next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38).
All 56 keys are serves_count 1 (no dual-service keys); machine cross-checked
at staging against the published key files of every in-flight battery
(3392/6547/9211/25487/26776/17061), the 7948 worklist rows and the published
23426/29046 keys: key-level overlap 0, kid-level overlap 0. Worklist
priorities 175..1199, mean legal 95.3 (min 80, max 104).

## Result: 49 LOSS keys then a WIN child at the 50th key (02:36-04:30Z)

- k18cal START bracket: both pins byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes node-exact; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792, clean).
- 49 keys measured in worklist priority order (the whole 380748..380767 /
  167091 / 326347..377959 head of the class-10814 worklist rows): every key
  gate 4/4 fresh-cold passes @15M node-exact, result 2 (LOSS); third A/B pair
  @15M node-identical, result 2, clean. All 49 resolved at the 15M cap (no
  30M escalation). Legal probes matched the worklist legal on all measured
  keys (fail-closed, 0 mismatches). Node counts (gate / third) range from
  @1,436,027 / @1,622,235 (380748) up to @8,332,441 / @9,622,080 (380759).
- Key 50 (priority 645): 380739 `1234056666643693568:16` legal 97 —
  **WIN(1) two-impl confirmed.** Gate 4/4 fresh-cold passes @15M all INDET
  (result 0 at the cap) -> 30M battery: 4/4 fresh-cold passes @30M
  node-exact, all result 1 @19,343,382 nodes. Third A/B pair @30M
  node-identical, both result 1 @23,109,184 nodes (pair-identical on all
  fields except wallS). The first 15M-INDET escalation of this battery and
  it resolved WIN at 30M.
- Stop-at-first-WIN halt as claimed (STOP_AT_WIN=1 only). The remaining
  6 keys (380764, 92046, 203645, 223179, 323230, 114505) are 10814-exclusive
  (serves_count 1): no stranded value.
- k18cal END bracket run manually after the halt (2315z/2330z known-gap
  lesson): both pins byte-exact (gate `88,0,15000000,2,2794769` 2 passes;
  third `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792).
- costchild-verdict-10814.csv: 50 rows, verdict 2 x 49 + verdict 1 x 1,
  gate==third verdict mismatches 0, third_pair identical 50/50.

## Outcome semantics (projection, adoption-pending)

Class 10814 holds a measured WIN cost child (380739, two-impl): under
measurement adoption, 10814 is excluded_now (projection). Verdicts are NOT
consumed; WIN/LOSS adjudication is chain-owner only. The 6 unmeasured keys
are class-exclusive and carry no frontier value for the queue.

## Resume-safety / reproducibility

Per-key done markers + append-only raw transcripts; the driver
(`scripts/measure_10814.sh`) was invoked in foreground slices with a wall
budget (this host kills background processes between tool calls). Engines
staged from the published 0130z 29046 kit (a3876bc6), sha-verified before
any measurement (byte-exact):
jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
In-progress snapshots 1 (13 keys, f5579412/c09b702c/174ba7ca) and 2 (33
keys, f2ddc667/ff9d1492) were published during the battery; this README
supersedes their progress sections (raw transcripts are append-only and
fully consistent with the final state).
