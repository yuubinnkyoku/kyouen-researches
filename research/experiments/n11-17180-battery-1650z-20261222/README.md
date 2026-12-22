# n11 class-17180 battery (1650z, 2026-12-22): u61-band queue item viable_rank
130 = 17180@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an adjudicated
  verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u61 band scan (0900z kit, n11-next-bracket-r6-u61-bandscan-0900z-20261222)
extends the frozen r6 extraction to unknown_now <= 61: 138 classes. Queue
consumption in published viable_rank order (per the 16246/17004 kit
narratives): ranks 110-126 closed or staked through 16246 (closed 16:19Z),
rank 127 = 16831 in flight (1550z session), rank 128 = 17004 closed by the
1650z session (STOP_AT_WIN terminal 2/61, WIN child 561903, ck3 3350377ea9),
rank 129 = 17044 staked by the 1720z session at 17:27Z (in flight).
**This kit stakes viable_rank 130 = 17180@61 (groups_served 3)**, the next
unclaimed class needing a battery, as a from-scratch STOP_AT_WIN battery
(claim 2026-12-22-1650z-17180-battery-claim.md). Stake race disclosure:
claims listing re-fetched immediately before this push (0 matches for
17180); if a parallel stake lands within the push window, earlier ck0
timestamp wins per the 9809 precedent and the later session yields.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 87..7209, legal mean
  102.3770 (min 84, max 111), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (23rd/24th consecutive)**: the same filter
  (serves_classes CONTAINS the class token, CSV priority order, `s5_index
  key legal` lines) reproduces the published keys-16831.txt AND the
  published keys-17004.txt byte-exact from the published u61 children CSV
  (both re-verified this session against the CSV fetched fresh at 17:39Z),
  and the class-17180 rows produce this kit's keys-17180.txt.
- **Full-registry cross-check (2,062-row combined registry = 1,927-row
  0900z published-verdict-rows.csv + 66-row 1450z addendum + 57-row
  addendum-2 + 4-row 16246 closure CSV + 8-row addendum-3, all
  published)**: 1 pre-measured key among the 61 -- 561868 (LOSS(2)
  two-impl @30M battery, measured by the 17004 battery this session and
  incorporated into the registry by addendum-3). The other 60 keys are
  first cold-starts under this lineage. 561868 is skipped as pre-measured
  per the lane convention (no re-measurement; its published raws remain
  the evidence).
- **Dual-service 5 keys**: 563582 (serves 17180 + 18134, priority 87),
  564289 (serves 17180 + 18958, priority 88), 564991 (serves 17180 +
  19659, priority 90), 494939 (serves 16635 + 17180, priority 105),
  561868 (serves 17004 + 17180, priority 131, pre-measured LOSS(2)).
  Partner status at staging: 18134 closed 0650z (own WIN child 528417 +
  second witness 561903 via the 17004 closure, all adoption-pending);
  18958/19659/16635 have no registry rows for 564289/564991/494939
  (first cold-starts here).

## Kit staging (machine sed from the published 17004 kit)

- Kit staged from the published 17004 kit (1650z, same-session lineage)
  by machine sed (17004 -> 17180). The sed roundtrip (17180 -> 17004)
  reproduces all 6 derived scripts byte-exact (6/6), and the shared
  engines are byte-identical copies: jsreplay.js 845856175d3c...,
  third_impl.js 08ea958ff59c..., k18.csv ece228430fce... (all match the
  published 17004 kit MANIFEST pins; sha-pinned in-script and verified
  at the k18cal run).
- k18cal START bracket PASS 17:42:27Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 / ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792, per the 1450z lesson) /
  ttOverwrites=66,792, clean (all pins match the published lineage).

## Session log

research/log/2026-12-22-17004-battery-1650z.md (this session's log; the
17180 stake is recorded in the claim).
Claim: research/claims/2026-12-22-1650z-17180-battery-claim.md
