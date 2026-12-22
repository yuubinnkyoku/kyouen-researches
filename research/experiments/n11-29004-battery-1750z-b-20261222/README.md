# n11 class-29004 battery (1750z-b, 2026-12-22): u61-band queue item viable_rank
134 = 29004@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u61 band scan (0900z kit, n11-next-bracket-r6-u61-bandscan-0900z-20261222)
extends the frozen r6 extraction to unknown_now <= 61: 138 classes, 29 new
at exactly 61. Queue consumption in published viable_rank order: ranks
110-124 as published (8825/6503 closed; 13547/3610/3822/4596/6860/6961/
9176/9378/9710/9809/12200 staked, in flight; 7486/9435 skipped as
citation-closable), rank 125 = 14568 closed (1550z, STOP_AT_WIN 2/61,
WIN child 392668), rank 126 = 16246 closed (1550z, STOP_AT_WIN 4/61,
WIN children 547560/528105/547566), rank 127 = 16831 staked (1550z, in
flight, 4 keys all LOSS(2)), rank 128 = 17004 closed (1650z, STOP_AT_WIN
2/61, WIN child 561903), rank 129 = 17044 closed (1720z, STOP_AT_WIN
2/61, WIN child 556350), rank 130 = 17180 staked (1650z, in flight;
independently xchecked by the 1750z-b session, all PASS), rank 131 =
23763 staked (parallel 1750z, in flight; xchecked by 1720z, 6/6 PASS),
rank 132 = 26782 skipped as citation-closable (adjudication pending),
rank 133 = 28750 staked (1720z, in flight; independently xchecked by
the 1750z-b session the same day, all PASS). **This kit is the
from-scratch class-29004 battery (viable_rank 134, groups_served 3)**,
the next unclaimed class needing a battery
(claim 2026-12-22-1750z-b-29004-battery-claim.md).

Session-context disclosure (1750z-b): this session published the 17180
stake kit xcheck (24290ab002), the registry addendum-4 canonical merge
of the dual addendum-3 (7f7b57ca8c / c016cf78cf / 03600f1c2b; post-state
2,064 pair-unique rows / 2,019 unique kids / 94 WIN rows, all
adoption-pending), and the 28750 stake kit xcheck (a3a38df9c2), then
stakes this queue item. Self-label 1750z-b: the parallel 1750z instance
staked 23763 at 17:47:50Z.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), machine-extracted from the
  published children CSV (blob-sha-verified bd0c99a16a01...); the
  extraction filter reproduces the published keys-17180.txt and
  keys-28750.txt byte-exact (7th/8th consecutive repros, re-verified
  this session) and keys-29004.txt is the 9th consecutive byte-exact
  extraction. legal mean 101.0328 (min 78, max 111), 0 dup s5_index,
  0 dup key, 0 winchild.
- Full-registry cross-check (addendum-4 post-state union, 2,064
  pair-unique rows / 2,019 unique kids): **2 pre-measured keys** --
  840450 (LOSS(2) two-impl @15M, from the 27514 battery kit
  n11-27514-battery-0815z-20261221) and 858742 (LOSS(2) two-impl @15M,
  from the 28120 battery kit n11-28120-battery-1345z-20261219); the
  other 59 keys are first cold-starts. Per the 9809 precedent the
  pre-measured keys are re-measured fresh first (cross-host node-exact
  reproduction expected), then the battery continues down the priority
  order.
- Dual-service 5 keys (priorities 75/76/77/99/151): 840450 (+27514,
  pre-measured LOSS(2)), 858742 (+28120, pre-measured LOSS(2)), 870734
  (+28604, cold), 509715 (+15151, cold), 562437 (+17061, cold);
  partners are earlier-band classes with no WIN row on these dual
  keys, so 29004 is not citation-closable.
- Kit staged from the published 28750 kit (1720z) by machine sed
  (28750 -> 29004); the staging source pins were re-verified 12/12
  against its published MANIFEST this session (the 28750 xcheck)
  before sed. Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 18:12:47Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 (host value; environment-sensitive field --
pin judgment is nodes 3,206,199 + ttOverwrites=66,792, per the 1450z
lesson) ttOverwrites=66792, clean, quads=95670, memoPower=22.

## Kit

research/experiments/n11-29004-battery-1750z-b-20261222/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
