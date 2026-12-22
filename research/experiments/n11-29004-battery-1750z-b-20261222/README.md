# n11 class-29004 battery (1750z-b, 2026-12-22): u61-band queue item viable_rank
134 = 29004@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane) — CLOSED (STOP_AT_WIN terminal 38/61, resumed and
closed by the 2130z session)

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

## Closure (STOP_AT_WIN terminal, 22:40:36Z)

- **Terminal 38/61: WIN child 140131** (key 1153502115465789456:0, legal
  89), the 38th key in published priority order, measured by the 2130z
  resume session (this key is not one of the 5 dual-service keys, so
  the WIN row is the first WIN witness for the class 29004 alone).
  - gate: 4/4 fresh-cold WIN node-exact @15M — all four passes
    identical on every replay field, result=1, nodes 11,321,357.
  - third: A/B pair-identical WIN @15M — nodes 13,440,605,
    ttHits 7,088,873, clean, ttOverwrites=9,246,301, memoPower=22
    (B completed 22:40:36Z).
  - legal: derived 89 == expected 89.
  - verdict CSV row: 140131,1153502115465789456:0,89,15000000,1,
    11321357,1,13440605,15000000,identical (costchild-verdict-29004.csv,
    38 rows, 0 gate/third mismatches, deterministic 2-run md5 4dfa15a0).
- Resume disclosure (2130z): the 1750z-b session's last commit was ck8
  20:01:49Z (25/61); no other session touched the kit between ck8 and
  the 2130z resume ck9 (verified before each push). The 2130z session
  measured keys 26-38 (12 LOSS(2) + the terminal WIN), published
  per-slice (ck9-ck15). One environment reset occurred between ck14
  and the terminal slice: the local workspace was wiped and rebuilt
  from published sources only; the post-reset host-calibration
  bracket RESUME-2130z-B PASSed 22:34:54Z before the terminal key.
  Killed-slice resume events (295s bash timeouts, skip-grep resume,
  zero re-runs, zero data loss): 874712, 581121, 585076, 878467,
  878380, 140131 (the terminal key: two timeouts, mid-third after
  4/4 gate, then third B completed on resume).
- k18cal brackets: START (1750z-b, 18:12:47Z), RESUME-2130z (21:44:45Z),
  RESUME-2130z-B (22:34:54Z, post-reset), END (22:41:35Z, manual run
  per the STOP_AT_WIN-bypasses-END lesson) — all four pin-matched
  (gate 2,794,769 2x node-exact per bracket; third 3,206,199
  ttOverwrites=66,792 clean per bracket).
- Merged raws: raw-gate-passes.txt 152 gate rows / raw-third.txt 76
  third rows (deterministic 2-run, priority order, merge_raw_29004.sh).
- **23 keys unmeasured; completeness is not claimed.** 0 further
  stop-first-win markers.
- Cross-host xcheck of the terminal key: **pending** per the 1500z
  closure convention (fresh-cold reproduction by a later session).
- audit_29004.py latent path bug recorded (not fixed; scripts are
  pinned at stake time; inherited unchanged through the published sed
  chain and latent in every derived kit). The closure audit for this
  kit is the raw-side checks above (4/4 node-exact gates,
  pair-identical thirds, legal match, build_verdict 38/38, k18cal
  brackets), per the 29828/3984 closure convention. No pinned file was
  changed; closure additions are output-side only, and MANIFEST-sha256
  pins remain the stake-time state.

## Kit

research/experiments/n11-29004-battery-1750z-b-20261222/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
