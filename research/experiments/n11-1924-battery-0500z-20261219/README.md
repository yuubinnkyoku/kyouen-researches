# n11 class-1924 battery (0500z, 2026-12-19): IN-PROGRESS snapshot 1 —

10/56 banked, all LOSS(2) two-impl @15M; k18cal START bracket byte-exact

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. Any "excluded/free" statement below is a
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

## Status at this snapshot (05:17Z)

- k18cal START bracket: byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes node-exact; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792, clean).
- 10 keys measured in worklist priority order, all LOSS(2) two-impl @15M
  (no 30M escalation needed): 83433, 83447, 83425, 83417, 3306, 9259,
  15023, 20718, 26025, 29727. Every key gate 4/4 fresh-cold node-exact;
  third A/B pair node-identical, clean. Legal probes matched the worklist
  legal on all 10 keys (fail-closed, 0 mismatches).
- Verdict CSV: `output/costchild-verdict-1924.csv` (10 rows, 0 gate==third
  mismatches, 0 pair mismatches).
- Battery CONTINUES (stop-at-first-WIN, STOP_AT_WIN=1 only). This snapshot
  is resume-safe: per-key done markers + append-only raw transcripts.

## Resume-safety

Per-key done markers + append-only raw transcripts. Engines staged from the
published 0300z 12914 kit (2ff20e333b), sha-verified before any measurement
(byte-exact):
jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
