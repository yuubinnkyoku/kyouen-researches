# n11 class-4933 battery (2350z, 2026-12-22): u62-band queue item viable_rank
141 = 4933@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — STAKED

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u62 band (0900z bandscan kit, band-scan-u62) has 211 classes (73 new
at exactly 62, all groups_served 3), 12,082 distinct keys, queue in
published viable_rank order. Rank 139 = 3984 was staked and closed by
the 2105z session lineage (STOP_AT_WIN terminal 1/62, WIN child 145989,
adoption-pending projection); rank 140 = 4508 is staked with the 2115z
session (8 done at the 00:5xZ re-check, in flight). **This kit is the
from-scratch class-4933 battery (viable_rank 141, groups_served 3), the
third u62-band queue item** (claim
2026-12-22-2350z-4933-battery-claim.md).

Session-context disclosure (2350z): this session first completed the
addendum-7 registry publication (ck1 685d624f kit / ck2 ce6e493c
log+claim, fetch-back 162/162 blob-exact) and the 29004 closure
cross-host xcheck (62/62 PASS, ck1 910b8581 / ck2 1cd89c51), then
staked 4933. No 4933 claim or experiment directory existed at the
immediately-before-push re-check. The 4 citation-closable u62 classes
(12253 rank 166 / 26779 rank 193 / 29201 rank 195 / 31765 rank 203;
published-WIN-key hits 12253 1 / 26779 1 / 29201 1 / 31765 2, re-verified against the addendum-7
post-state WIN kids) sit behind 4933 in the published viable_rank order
and remain adjudication-pending. The battery-era WIN children (145989 /
494939 / 140131) create no new citation closures among the u62-band
queue items at viable_rank >= 139: their served classes are 3984
(parent, closed), 6439 (rank 56, u61-range), 16635 (rank 43,
u61-range), 17180 and 29004 (parents, closed) — re-verified this
session against the u62 children CSV and the per-class summary (the
rank-56/43 WIN-key gains are u61-range adjudication notes for the
chain owner, not u62 queue changes).

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (blob-sha-verified 121584c039ce...); the
  extraction filter reproduces keys-3984.txt AND keys-4508.txt
  byte-exact against the same u62 children CSV (both re-verified this
  session, sha256 cross-checked against the published MANIFEST values)
  and keys-4933.txt is the 17th consecutive extraction — the third from
  the u62 children CSV. legal mean 105.7258 (min 86, max 113), 0 dup
  s5_index, 0 dup key, 0 winchild keys.
- Full-registry cross-check (the addendum-7 post-state union: the 8
  chain CSVs + the 16246 closure CSV + the addendum-7 delta 69 rows =
  2,182 pair-unique rows / 2,132 unique kids, machine-rebuilt from the
  published addendum-7 kit inputs): **0 pre-measured keys — all 62
  keys are first cold-starts.** In-flight done sets at 00:5xZ: 32892 23
  / 34138 10 / 34337 16 / 4508 8 — **0 intersection with the 62 keys.**
- Dual-service 2 keys: 185847 (serves 4933 + 6126), 143718 (serves
  4933 + 13547). Neither kid has a published WIN row, so 4933 is not
  citation-closable and a from-scratch battery is required. A WIN on
  185847 or 143718 would close a second class (6126 / 13547) as well
  (dual-closure WIN pattern).
- Kit staged from the published 4508 kit (2115z) by machine sed
  (4508 -> 4933) with **0 non-sed tokens** (the done counter already
  reads /62); the inverse-transform roundtrip (4933 -> 4508) was
  verified byte-exact 6/6 on the staged scripts (staged from
  sha-verified fetches of the published 4508 scripts). Engines
  sha-pinned byte-exact (jsreplay 845856175d3c..., third_impl
  08ea958ff59c..., k18.csv ece228430fce...). Protocol unchanged: gate
  4 fresh-cold @15M, 4/4 INDET -> 30M battery, third A/B at resolving
  cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 00:30:51Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 (host value; environment-sensitive field —
pin judgment is nodes 3,206,199 + ttOverwrites=66,792, per the 1450z
lesson) ttOverwrites=66792, clean, quads=95670, memoPower=22. Host: 2
cores, gate pass ~14 s @15M.

## Kit

research/experiments/n11-4933-battery-2350z-20261222/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
