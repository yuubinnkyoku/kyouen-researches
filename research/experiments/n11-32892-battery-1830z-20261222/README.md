# n11 class-32892 battery (1830z, 2026-12-22): u61-band queue item viable_rank
136 = 32892@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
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
flight, 4 keys all LOSS(2)), rank 128 = 17004 closed (1650z, STOP_AT_WIN
2/61, WIN child 561903), rank 129 = 17044 closed (1720z, STOP_AT_WIN
2/61, WIN child 556350), rank 130 = 17180 staked (1650z, in flight;
independently xchecked by the 1750z-b session, all PASS), rank 131 =
23763 closed (1750z, STOP_AT_WIN 9/61, WIN child 753380 dual-service
23426+23763), rank 132 = 26782 skipped as citation-closable
(adjudication pending), rank 133 = 28750 closed (1720z, STOP_AT_WIN 3/61,
WIN child 873840 dual-service 28750+29231), rank 134 = 29004 staked
(1750z-b, in flight 11/61 at 18:54Z; independently xchecked by the 1830z
session, all PASS, fresh-host k18cal reproduction), rank 135 = 29828
closed (1830z, STOP_AT_WIN 3/61, WIN child 889273 dual-service
29828+34796). **This kit is the from-scratch class-32892 battery
(viable_rank 136, groups_served 3)**, the next unclaimed class needing
a battery
(claim 2026-12-22-1830z-32892-battery-claim.md).

Session-context disclosure (1830z): this session published the 29004
stake kit xcheck (c6693617a6 -- keys byte-exact re-extraction 10th
consecutive class, MANIFEST 12/12, staging-source sed equivalence 6/6,
k18cal START bracket fully reproduced on a fresh third host, addendum-4
post-state union independently reconstructed 2,064/2,019/94/100 all
PASS), the 29828 battery stake + same-session STOP_AT_WIN closure
(a51fa0193 / 2ff855bc0 / 524446495 -- WIN child 889273 dual-service
29828+34796, WIN-aware closure audit script published alongside its
output), and the winchildren cross-host xcheck (c31e68ae4 -- 23763/28750
closure WIN children 753380/873840/873751 all WIN(1) two-impl
fresh-cold, 24/24 checks PASS). It now stakes this queue item.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), machine-extracted from the
  published children CSV (blob-sha-verified bd0c99a16a01..., recomputed
  this session); the extraction filter reproduces keys-29828.txt
  byte-exact (11th consecutive repro, re-verified this session
  immediately before the new extraction) and keys-32892.txt is the
  12th consecutive extraction. An independent awk re-extraction is
  byte-identical. legal mean 104.4426 (min 84, max 113), 0 dup s5_index,
  0 dup key, 0 winchild.
- Full-registry cross-check (addendum-5 post-state union, 2,082
  pair-unique rows / 2,032 unique kids / 97 WIN / 0 verdict conflicts,
  reconstructed from the published files this session: baseline +
  addendum-1450z + addendum2 + addendum3-1650z + addendum3-1720z +
  addendum4 + addendum5 (1720z, published 18:43Z) + the 16246 costchild
  CSV added with its kit name): **1 pre-measured key -- 559751 =
  LOSS(2) (16831 kit, 1550z)**, a dual-service key (see below); the
  other 60 keys are first cold-starts.
- Dual-service 2 keys: 559751 (+16831, priority 26) and 943591
  (+33072, priority 69). 559751's registry row is LOSS(2) (not WIN) and
  943591 is not in the registry at all, so 32892 is not
  citation-closable.
- Kit staged from the published 29828 kit (1830z) by machine sed
  (29828 -> 32892); the sed roundtrip (32892 -> 29828) was verified
  byte-exact 6/6 on the staged scripts. Engines sha-pinned byte-exact
  (jsreplay 845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M, 4/4
  INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 19:10:50Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 (host value; environment-sensitive field --
pin judgment is nodes 3,206,199 + ttOverwrites=66,792, per the 1450z
lesson) ttOverwrites=66792, clean, quads=95670, memoPower=22.

## Kit

research/experiments/n11-32892-battery-1830z-20261222/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
