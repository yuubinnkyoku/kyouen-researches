# n11 class-34138 battery (1915z, 2026-12-22): u61-band queue item viable_rank
137 = 34138@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane) — STAKED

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
14/61 done markers at 19:2xZ; independently xchecked by the 1830z
session, all PASS), rank 135 = 29828 closed (1830z, STOP_AT_WIN 3/61,
WIN child 889273 dual-service 29828+34796), rank 136 = 32892 staked
(1830z, 19:13:38Z, in flight, measurement running). **This kit is the
from-scratch class-34138 battery (viable_rank 137, groups_served 3)**,
the next unclaimed class needing a battery
(claim 2026-12-22-1915z-34138-battery-claim.md).

Session-context disclosure (1915z): this session confirmed no new main
clobber in the 17:30-19:18Z window (no mass-removal commits on tip;
the last XCC-lane stale-tree clobber remains bf1854c933 at 17:04Z,
restored by the 1620z session), re-verified the extraction filter
against keys-32892.txt byte-exact immediately before extracting
keys-34138.txt, and cross-checked the 61 keys against every published
verdict-row file (0 hits) plus the 29004 in-flight measured set
(0 intersection).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), machine-extracted from the
  published children CSV (blob-sha-verified bd0c99a16a01..., recomputed
  this session); the extraction filter reproduces keys-32892.txt
  byte-exact (re-verified this session immediately before the new
  extraction; the 12th published keys file reproduced by the filter)
  and keys-34138.txt is the 13th consecutive extraction. legal mean
  104.0984 (min 88, max 113), 0 dup s5_index, 0 dup key, 0 winchild.
- Full-registry cross-check (all published verdict-row files: the 0900z
  baseline published-verdict-rows.csv 1,927 rows + addendum-1450z 66 +
  addendum2 57 + addendum3-1650z 8 + addendum3-1720z 2 + addendum4 10 +
  addendum5 18 + the 29828 closure CSV 3 + the 16246 costchild CSV 4,
  plus the 29004 in-flight measured kids at 19:2xZ): **0 pre-measured
  keys -- all 61 keys are first cold-starts**.
- Dual-service 0 keys: every class-34138 child in the published children
  CSV has serves_count = 1 (serves class 34138 only), so no cross-class
  WIN witness can exist and 34138 is not citation-closable; a
  from-scratch battery is required.
- Kit staged from the published 32892 kit (1830z) by machine sed
  (32892 -> 34138); the sed roundtrip (34138 -> 32892) was verified
  byte-exact 6/6 on the staged scripts. Engines sha-pinned byte-exact
  (jsreplay 845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M, 4/4
  INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 19:27:13Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 (host value; environment-sensitive field --
pin judgment is nodes 3,206,199 + ttOverwrites=66,792, per the 1450z
lesson) ttOverwrites=66792, clean, quads=95670, memoPower=22.

## Kit

research/experiments/n11-34138-battery-1915z-20261222/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
