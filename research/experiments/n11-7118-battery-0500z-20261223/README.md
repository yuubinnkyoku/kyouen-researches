# n11 class-7118 battery (0500z, 2026-12-23): u62-band queue item viable_rank
146 = 7118@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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
published viable_rank order. Rank 139 = 3984 closed (2105z lineage,
STOP_AT_WIN terminal 1/62, WIN child 145989, adoption-pending); rank
140 = 4508 in flight (2115z); rank 141 = 4933 in flight (2350z lineage,
measurement owned by a parallel host, 12+/62); rank 142 = 6126 in flight
(0057z stake, measurement owned by the 0247z host, 7/62 at ck7
e04a11b4b8); rank 143 = 6536 in flight (0100z); rank 144 = 6538 staked
(0247z, queued behind 6126); rank 145 = 6653 in flight (0310z stake,
measurement owned by the 0310z host, 14/62 at ck15 bfc6ef3e92).
**This kit is the from-scratch class-7118 battery (viable_rank 146,
groups_served 3), the eighth u62-band queue item** (claim
2026-12-23-0500z-7118-battery-claim.md).

The 4 citation-closable u62 classes (12253 rank 166 / 26779 rank 193 /
29201 rank 195 / 31765 rank 203) sit behind 7118 in the published
viable_rank order and remain adjudication-pending.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce3b9c..., byte-exact
  verified on this host after CRLF restoration: 663,972 B, 12,082 data
  rows, sha1("blob <size>\0"+content) recomputed); the extraction
  filter (priority-ordered serves-classes selection) reproduces
  keys-3984 / keys-4508 / keys-4933 / keys-6126 / keys-6536 / keys-6538
  / keys-6653 byte-exact against the same CSV — keys-7118.txt is the
  **22nd consecutive extraction** (the sixth NEW keys file from the
  u62 children CSV). legal mean 107.9194 (min 90, max 113), 0 dup
  s5_index, 0 dup key, 0 winchild keys. sha256
  43e70457d75f49cea0cae6b9a48b36cc85b23e98379761a800225b4e09c72ad3
  (pinned in MANIFEST-sha256).
- **Serves-classes closure: {3984, 6439, 7118, 10056, 12741}**
  (serves-driven pre-stake sweep).
- Registry cross-check (addendum-7 post-state rebuilt on this host from
  the published 9 chain files — published-verdict-rows.csv + addendum
  1450z/1500z/1650z/1720z/1750z-b/1720z(add5)/2020z(add6) outputs +
  costchild-verdict-16246.csv + addendum-7 delta: baseline
  2,113/2,063/98/105 and post-state **2,182 pair-unique / 2,132 kids /
  101 WIN / 110 kits, all pins matching the published addendum-7
  post-state, 0 chain conflicts**): **intersection with the 62 keys =
  0 registry pre-measured keys.** 0 WIN rows among the 62 ->
  **7118 is not citation-closable**; a from-scratch battery is
  required.
- In-flight raws-derived pre-measured keys (serves-driven sweep over
  the serves closure: 3984 battery 2105z done {145989} + gate partials
  {142892, 145579}; 6439 battery 0600z done {223358} + gate partial
  {200185}; 10056 battery 0530z 7 done {350833, 350834, 350835,
  350839, 350840, 350841, 350842}; no battery for 12741; the other
  active batteries serve classes outside this key set's serves
  closure): **0 additional keys.** Total pre-measured = 0. **62 first
  cold-starts.**
- Dual-service 4 keys: 221454 (partner 6439), 249898 (partner 12741),
  252509 (partner 10056), 145974 (partner 3984). A WIN on any of them
  would close a second class (dual-closure WIN pattern). 145974 is the
  3984+7118 dual key already flagged at the 3984 stake (3984 has since
  closed via WIN 145989, so a 145974 WIN would close 7118 and give
  3984 a second independent WIN witness).

## Kit staging (disclosed two-source sed lineage)

- 6 scripts + engines staged from the published 6653 kit (0310z) by
  machine sed (6653 -> 7118) with **0 non-sed tokens** (the done
  counter already reads /62); the inverse transform (7118 -> 6653)
  reproduces the published 6653 scripts byte-exact 6/6 (audit /
  build_verdict / k18cal / measure_one / merge_raw / parallel_slice);
  jsreplay.js / third_impl.js are carried unchanged (sha-pinned).
- **audit_7118.py is the fixed-audit lineage**: the published
  audit_6653.py (0310z stake-time fixed audit, itself sed-staged from
  the published fixed audit_6538.py, the 0247z stake-time fixed audit,
  from the published fixed audit_6126.py, the 0057z closure-side
  third-escalation fix) carried by sed 6653 -> 7118; the inverse
  transform reproduces audit_6653.py byte-exact. This is the third
  u62-band stake to carry the fixed audit from stake time (no
  third-escalation false-FAIL gap).
- Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 05:03:59Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Host: 2 cores.

## Kit

research/experiments/n11-7118-battery-0500z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
