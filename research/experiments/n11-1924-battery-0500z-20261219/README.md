# n11 class-1924 battery (0500z, 2026-12-19): COMPLETE —

WIN child 83363 at the 24th key, two-impl confirmed; 1924 excluded_now
projection (adoption-pending); halted 24/56 (stop-at-first-WIN)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. "1924 excluded_now" is a
  measurement-adoption-conditional projection, NOT a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 1924 (viable_rank
21 under ifadopted_r6/r6w, unknown_now 56, groups_served 1) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue after the
WIN-excluded 5343/13342/15601/5473/16957/11566/11602/23426/29046/12914/
10814 and 8816 (r6w-excluded), with in-flight 3392 (claim closed 01:39Z),
6547 (1915z+2230z), 9211 (2130z+0050z), 25487+26776 (2010z), 17061 (0015z),
7948 (0150z) and 13080 (0315z+0345z, ACTIVE at staging 04:57Z). Claim pushed
before the battery (`research/claims/2026-12-19-0500z-1924-battery-claim.md`,
commit ed5ccc50).

Targets: the 56 class-1924 rows of the published r6 worklist
(`n11-next-bracket-r6-worklist-1700z-20261218`,
next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38).
All 56 keys are serves_count 1 (no dual-service keys); machine cross-checked
at staging: 0 key-level overlap against all 1,145 non-1924 rows of the same
worklist (which contain every in-flight battery's key set) AND against the
published key file of the ACTIVE 13080-0315z session directly (0 overlap).
Worklist priorities 366..1189, mean legal 94.4 (min 80, max 104).

## Result (COMPLETE, 05:00-06:53Z): 24 keys — 23 LOSS(2) + WIN child 83363

- k18cal START/END brackets: both byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes node-exact each; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792, clean;
  the END bracket was run manually after the halt — known gap, 2315z/2330z
  lesson). A post-reset k18cal START re-run (06:03Z, after the environment
  reset below) also reproduced both pins byte-exact.
- 23 keys measured in worklist priority order, all LOSS(2) two-impl: 83433,
  83447, 83425, 83417, 3306, 9259, 15023, 20718, 26025, 29727, 33113,
  37519, 42077, 46363, 50584, 53753, 55982, 59532, 63127, 66624, 72415,
  75316, 78220. Every key gate 4/4 fresh-cold node-exact; third A/B pair
  node-identical, clean. 22 of 23 resolved @15M; 50584 needed the mechanical
  third-INDET-at-15M escalation (A30/B30 @30M, third result 2 @15,511,682
  nodes; gate LOSS(2) @15M @13,389,239 nodes stands). Legal probes matched
  the worklist legal on all 24 keys (fail-closed, 0 mismatches).
- **WIN child: 83363 (`1152922466813739008:0`, legal 92, worklist priority
  389)** — gate 4/4 INDET @15M (all result 0 @15,000,000) -> 30M battery
  4/4 fresh-cold node-exact, all result 1 @18,401,720 nodes; third A/B
  pair-identical, both result 1 @21,638,643 nodes / 12,010,120
  (ttOverwrites=17,444,339), clean. Two-impl confirmed ->
  stop-at-first-WIN halt 24/56 as claimed.
- Node counts (gate resolving-cap pass / third A): see
  `output/costchild-verdict-1924.csv` (24 rows, 0 gate==third mismatches,
  0 pair mismatches) for the authoritative values.
- Projection (adoption-pending): class 1924 excluded_now under measurement
  adoption. The remaining 32 keys are serves_count 1 class-exclusive (no
  frontier value under this projection).

## Structural observation (cohort-scoped, no guarantee)

The WIN child 83363 has lo=1152922466813739008, which is NOT the class lo
(1152922191935832064). All four class-lo cohort keys measured (hi=4/8/16/32:
83433/83447/83425/83417) were LOSS(2). This is a counterexample to the
"WIN children share the class lo" pattern observed in the 23426/29046/12914
cohorts at the key level — consistent with those sessions' own caution that
the observation was cohort-scoped and no lane-wide lift was claimed. 83363
is also the first WIN child in this battery series found via the 15M-INDET
-> 30M-WIN gate escalation path (15601's 526862/526945 needed 30M too, but
resolved at the 30M gate as WIN after 15M INDET — same mechanism, first
instance in the 0500z lane).

## Environment reset disclosure (own incident, no result impact)

At ~05:56Z the sandbox environment was reset and the local working
directory was lost. Published state at that point: kit snapshot 1 (10/56
banked, commit 01e6d164, fetch-back verified). The 13 keys measured after
snapshot 1 (33113..78220) had unpublished raw transcripts, which were lost.
Recovery (15601-1910z template): kit re-staged from GitHub snapshot 1,
engine sha pins re-verified byte-exact, k18cal START re-run post-reset
(both pins byte-exact), and all 13 lost keys re-measured fresh-cold.
Node-exact cross-checks against pre-reset values observed in-session:
50584 gate pp4 13,389,239 (=), 55982 third 7,376,752 (=), 59532 gate pp2
8,669,777 (=). The published raw for keys 11-23 is the post-reset
re-measurement (fresh-cold), which doubles as a cross-environment
reproduction check of the same engine pair. No pre-reset value disagreed
with its re-measurement where observable.

## Resume-safety

Per-key done markers + append-only raw transcripts. The battery is COMPLETE
(stop-at-first-WIN); no resume needed. Engines staged from the published
0300z 12914 kit (2ff20e333b), sha-verified before any measurement
(byte-exact):
jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
