# n11 class-34337 battery (2020z, 2026-12-22): u61-band queue item viable_rank
138 = 34337@61 (groups_served 3), 61-key STOP_AT_WIN battery under the
n11 lane protocol (long-lane) -- STAKED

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
flight), rank 128 = 17004 closed (1650z, STOP_AT_WIN 2/61, WIN child
561903), rank 129 = 17044 closed (1720z, STOP_AT_WIN 2/61, WIN child
556350), rank 130 = 17180 staked (1650z, in flight; independently
xchecked by the 1750z-b session, all PASS), rank 131 = 23763 closed
(1750z, STOP_AT_WIN 9/61, WIN child 753380 dual-service 23426+23763),
rank 132 = 26782 skipped as citation-closable (adjudication pending),
rank 133 = 28750 closed (1720z, STOP_AT_WIN 3/61, WIN child 873840
dual-service 28750+29231), rank 134 = 29004 staked (1750z-b, in flight,
25/61 done markers at 20:01Z; independently xchecked by the 1830z
session, all PASS), rank 135 = 29828 closed (1830z, STOP_AT_WIN 3/61,
WIN child 889273 dual-service 29828+34796; closure keys cross-host
reproduced by the 2020z session, 67/67 checks PASS), rank 136 = 32892
staked (1830z, in flight, measurement running; kit independently
xchecked by the 2020z session, all PASS), rank 137 = 34138 staked
(1915z, in flight, 7/61 done markers at 20:02Z; kit independently
xchecked by the 2020z session, all PASS). **This kit is the
from-scratch class-34337 battery (viable_rank 138, groups_served 3)**,
the last unclaimed class of the 138-item u61 queue
(claim 2026-12-22-2020z-34337-battery-claim.md).

Session-context disclosure (2020z): this session confirmed no
mass-removal clobber on the inspected tip history of the 17:04-20:57Z
window (the last XCC-lane stale-tree clobber remains bf1854c933 at
17:04Z, restored by the 1620z session; every commit inspected since is
an additive kit/log/claim publication), re-verified the extraction
filter against keys-34138.txt byte-exact immediately before extracting
keys-34337.txt, and cross-checked the 61 keys against the addendum-6
post-state registry (2 hits, both LOSS(2) dual-service keys) plus the
published closure WIN children (0 hits).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), machine-extracted from the
  published children CSV (blob-sha-verified bd0c99a16a01..., recomputed
  this session from the fetched copy with CRLF restoration); the
  extraction filter reproduces keys-34138.txt byte-exact (re-verified
  this session immediately before the new extraction; the 13th
  published keys file reproduced by the filter) and keys-34337.txt is
  the 14th consecutive extraction. legal mean 103.3279 (min 90, max
  113), 0 dup s5_index, 0 dup key, 0 winchild.
- Full-registry cross-check (addendum-6 post-state union, 2,063 unique
  kids / 98 WIN rows, reconstructed this session from the published
  files: the 0900z baseline published-verdict-rows.csv 1,927 rows +
  addendum-1450z 66 + addendum2 57 + addendum3-1650z 8 + addendum3-1720z
  2 + addendum4 10 + addendum5 18 + addendum6 31 + the 16246 costchild
  CSV 4): **2 pre-measured keys -- 958493 = LOSS(2) (34513 kit, 1500z)
  and 955911 = LOSS(2) (34217 kit, 0040z)**, both dual-service keys
  (see below); the other 59 keys are first cold-starts (0 hits in the
  in-flight measured sets: 29004 25 done / 34138 7 done / 32892 0 done,
  all covered by the addendum-6 post-state).
- Dual-service 2 keys: 958493 (+34513, priority 23) and 955911
  (+34217, priority 28). Both registry rows are LOSS(2) (not WIN), so
  34337 is not citation-closable; a from-scratch battery is required.
  Per the cache-reuse convention the 2 pre-measured keys are excluded
  from fresh measurement (their rows are already in the registry), so
  the battery measures the 59 first cold-starts under STOP_AT_WIN.
- Kit staged from the published 34138 kit (1915z) by machine sed
  (34138 -> 34337); the sed roundtrip (34337 -> 34138) was verified
  byte-exact 6/6 on the staged scripts. Engines sha-pinned byte-exact
  (jsreplay 845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M, 4/4
  INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 20:57:32Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 (host value; environment-sensitive field --
pin judgment is nodes 3,206,199 + ttOverwrites=66,792, per the 1450z
lesson) ttOverwrites=66792, clean, quads=95670, memoPower=22.

## Kit

research/experiments/n11-34337-battery-2020z-20261222/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
