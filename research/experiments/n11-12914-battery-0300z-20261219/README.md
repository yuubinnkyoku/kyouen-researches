# n11 class-12914 battery (0300z, 2026-12-19): COMPLETE —
WIN child 323727 at the 12th key, two-impl confirmed; 12914 excluded_now
projection (adoption-pending); halted 12/56 (stop-at-first-WIN)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. "12914 excluded_now" is a
  measurement-adoption-conditional projection, NOT a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 12914 (viable_rank
17 under ifadopted_r6/r6w, unknown_now 56, groups_served 13) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue after the
WIN-excluded 5343/13342/15601/5473/16957/11566/11602/23426/29046 and 8816
(r6w-excluded), with the in-flight 3392 (claim closed 01:39Z), 6547
(1915z+2230z), 9211 (2130z+0050z), 25487+26776 (2010z), 17061 (0015z),
7948 (0150z) and 10814 (0230z). Claim pushed before the battery
(`research/claims/2026-12-19-0300z-12914-battery-claim.md`, commit cecb9231).

Targets: the 56 class-12914 rows of the published r6 worklist
(`n11-next-bracket-r6-worklist-1700z-20261218`,
next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38).
All 56 keys are serves_count 1 (no dual-service keys); machine cross-checked
at staging: 0 key-level and 0 kid-level overlap against the published key
files of the in-flight batteries 10814/9211/17061/6547 AND against all 1,146
non-12914 rows of the same worklist (including every 7948/25487/26776/3392
row). Worklist priorities 97..1197, mean legal 96.3 (min 80, max 104).

## Result (COMPLETE, 03:09-03:39Z): 12 keys — 11 LOSS(2) + WIN child 323727

- k18cal START/END brackets: both byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes node-exact each; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792, clean;
  the END bracket was run manually after the halt — known gap, 2315z/2330z
  lesson).
- 11 keys measured in worklist priority order, all LOSS(2) two-impl @15M
  (no 30M escalation needed): 443504, 443505, 443491, 443492, 443495,
  223656, 443506, 443485, 443486, 443493, 443494. Every key gate 4/4
  fresh-cold node-exact; third A/B pair node-identical, clean. Legal probes
  matched the worklist legal on all 12 keys (fail-closed, 0 mismatches).
- **WIN child: 323727 (`1152921504607379488:262144`, legal 82, worklist
  priority 108)** — gate 4/4 fresh-cold node-exact, all result 1 @11,773,183
  nodes @15M; third A/B pair-identical, both result 1 @13,974,726 nodes /
  7,735,886 (ttOverwrites=9,780,422), clean. Two-impl confirmed ->
  stop-at-first-WIN halt 12/56 as claimed.
- Node counts (gate pp1 / third A): 443504 @3,000,397 / @3,446,429;
  443505 @4,399,032 / @5,122,296; 443491 @7,030,049 / @8,105,389;
  443492 @2,092,293 / @2,394,429; 443495 @4,972,921 / @5,790,211;
  223656 @3,378,373 / @3,872,946; 443506 @5,926,144 / @6,934,328;
  443485 @4,777,666 / @5,564,929; 443486 @5,742,517 / @6,646,566;
  443493 @3,979,370 / @4,602,446; 443494 @2,922,304 / @3,339,061;
  323727 @11,773,183 / @13,974,726 (see costchild-verdict-12914.csv for the
  authoritative values).
- Projection (adoption-pending): class 12914 excluded_now under measurement
  adoption. The remaining 44 keys are serves_count 1 class-exclusive (no
  frontier value under this projection).

## Structural observation (cohort-scoped, no guarantee)

All 12 measured keys share lo=1152921504607379488 (the class lo; worklist
priorities 97..118 are the top-priority cohort, 13 of the 56 class keys).
WIN at hi=262144 after 11 LOSS at hi in {4,8,16,32,64,128,8192,16384,32768,
65536,131072}. Consistent with the 23426/29046 cohort observation "WIN
children share the class lo"; no lane-wide lift is claimed (hi is not
monotone in cost: the WIN at hi=262144 cost 11.8M gate nodes vs LOSS at
hi=16 costing 7.0M).

## Resume-safety

Per-key done markers + append-only raw transcripts. The battery is COMPLETE
(stop-at-first-WIN); no resume needed. Engines staged from the published
0230z 10814 kit (174ba7ca), sha-verified before any measurement
(byte-exact):
jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
