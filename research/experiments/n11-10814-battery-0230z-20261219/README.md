# n11 class-10814 battery (0230z, 2026-12-19): IN-PROGRESS snapshot 1 —
13/56 keys banked, all LOSS(2) two-impl, no WIN child yet

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. No projection is asserted yet (no WIN child
  found so far; if all 56 resolve LOSS, class 10814 becomes a free-closure
  candidate under ifadopted_r6 — adjudication chain-owner only).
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

## Progress (snapshot 1, 02:36-02:58Z): 13 keys, all LOSS(2) two-impl

- k18cal START bracket: both pins byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes node-exact; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792, clean).
- 13 keys measured in worklist priority order (380748, 380754, 380731,
  326347, 331249, 336115, 340795, 345255, 348824, 351483, 355259, 359194,
  365946): every key gate 4/4 fresh-cold passes @15M node-exact, result 2
  (LOSS); third A/B pair @15M node-identical, result 2, clean. All 13
  resolved at the 15M cap (no 30M escalation needed so far). Legal probes
  matched the worklist legal on all 13 (fail-closed, 0 mismatches).
- Node counts (gate pp1 / third A): 380748 @1,436,027 / @1,622,235;
  380754 @2,726,829 / @3,067,733; 380731 @3,352,525 / @3,797,191;
  326347 @2,544,185 / @2,885,499; 331249 @5,893,916 / @6,697,205;
  336115 @2,930,616 / @3,384,270; 340795 @4,595,582 / @5,316,389 (see
  costchild-verdict-10814.csv for the authoritative values).
- No WIN child yet. Stop-at-first-WIN armed (STOP_AT_WIN=1 only); if a WIN
  child is fully two-impl confirmed the battery halts as claimed and class
  10814 becomes excluded_now under measurement adoption (projection,
  adoption-pending).

## Resume-safety

Per-key done markers + append-only raw transcripts. The driver
(`scripts/measure_10814.sh`, foreground slices with a wall budget; this
host kills background processes between tool calls) skips completed gate
passes / third runs / keys on resume. If this session ends mid-battery, the
next session resumes from this published raw state (claim continues, no
re-claim needed). Engines staged from the published 0130z 29046 kit
(a3876bc6), sha-verified before any measurement (byte-exact):
jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
