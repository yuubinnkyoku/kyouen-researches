# n11 class-6653 battery (0310z, 2026-12-23): u62-band queue item viable_rank
145 = 6653@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — CLOSED (62/62 complete, all LOSS(2), no WIN
child)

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
measurement owned by a parallel host at the 03:4xZ handoff, 12/62 at
ck13 6f3fb21a43); rank 142 = 6126 in flight (0057z stake, measurement
started by the 0247z host 03:32:39Z); rank 143 = 6536 in flight (0100z,
12/62 at ck3 5a5b94cdb6); rank 144 = 6538 staked (0247z, queued behind
6126). **This kit is the from-scratch class-6653 battery (viable_rank
145, groups_served 3), the seventh u62-band queue item** (claim
2026-12-23-0310z-6653-battery-claim.md).

The 4 citation-closable u62 classes (12253 rank 166 / 26779 rank 193 /
29201 rank 195 / 31765 rank 203) sit behind 6653 in the published
viable_rank order and remain adjudication-pending.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce3b9c..., byte-exact
  verified on this host after CRLF restoration: 663,972 B, sha1("blob
  <size>\0"+content) recomputed); the extraction filter
  (priority-ordered serves-classes selection) reproduces keys-3984 /
  keys-4508 / keys-4933 / keys-6126 / keys-6536 / keys-6538 byte-exact
  against the same CSV — keys-6653.txt is the **21st consecutive
  extraction** (the fifth NEW keys file from the u62 children CSV).
  legal mean 107.0000 (min 90, max 113), 0 dup s5_index, 0 dup key,
  0 winchild keys. sha256
  c681e71acabc552075fa58ba2bc8c8916bc7fad98f30ad658e2a09c126567e38
  (pinned in MANIFEST-sha256).
- **Serves-classes closure: {3502, 6653, 9609, 12359}** (serves-driven
  pre-stake sweep).
- Registry cross-check (addendum-7 post-state rebuilt on this host from
  the published 9 chain files — published-verdict-rows.csv + addendum
  1450z/1500z/1650z/1720z/1750z-b/1720z(add5)/2020z(add6) outputs +
  costchild-verdict-16246.csv + addendum-7 delta: baseline
  2,113/2,063/98/105 and post-state **2,182 pair-unique / 2,132 kids /
  101 WIN / 110 kits, all pins matching the published addendum-7
  post-state, 0 chain conflicts**): **intersection with the 62 keys =
  0 registry pre-measured keys.** 0 WIN rows among the 62 ->
  **6653 is not citation-closable**; a from-scratch battery is
  required.
- In-flight raws-derived pre-measured keys (serves-driven sweep: 3502
  battery 0045z 8 done / 12359 battery 0648z 12 done / no battery for
  9609; the other active batteries serve classes outside this key
  set's serves closure): **0 additional keys.** Total pre-measured =
  0. **62 first cold-starts.**
- Dual-service 3 keys: 229647 (partner 12359), 230021 (partner 9609),
  121644 (partner 3502). A WIN on any of them would close a second
  class (dual-closure WIN pattern).

## Kit staging (disclosed two-source sed lineage)

- 7 scripts + engines staged from the published 4933 kit (2350z) by
  machine sed (4933 -> 6653) with **0 non-sed tokens** (the done counter
  already reads /62); the inverse transform (6653 -> 4933) reproduces
  the published 4933 scripts byte-exact 5/5 (k18cal / measure_one /
  merge_raw / parallel_slice / build_verdict); jsreplay.js /
  third_impl.js are carried unchanged (sha-pinned).
- **audit_6653.py is staged from the published FIXED audit_6538.py**
  (the 0247z stake-time fixed audit, itself sed-staged from the
  published fixed audit_6126.py, the 0057z closure-side
  third-escalation fix) by machine sed (6538 -> 6653); the inverse
  transform reproduces audit_6538.py byte-exact. This is the second
  u62-band stake to carry the fixed audit from stake time. The fixed
  audit was verified on this host against the 12 published 4933 done
  keys (12/12 PASS, including the 30M-battery and third-escalation
  types) before staging; the gapped audit_4933.py lineage false-FAILs
  the third-escalation keys 185858/185861 (verified 10/12 on the same
  done set).
- Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 03:53:31Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Host: 2 cores (the 4933 duplicate runner was stopped
before this bracket; wall_s unaffected by contention).



## Closure (62/62 complete, 11:25:53Z)

- **Measurement complete: 62/62 keys, all LOSS(2), no WIN child,
  STOP_AT_WIN not triggered.** 61 keys resolved @15M first cold-start
  (gate 4/4 fresh-cold node-exact, third A/B pair-identical clean);
  1 key (230029) is the 30M battery type (pp1-pp4 @15M INDET
  full-budget 4/4 node-exact, b1-b4 @30M node-exact 15,244,448
  result=2, third A/B pair-identical 18,428,516 ttHits 9,187,204
  clean @30M, legal 106).
- Dual-service keys 229647 (partner 12359), 230021 (partner 9609),
  121644 (partner 3502): all LOSS(2) — no dual-closure WIN.
- Closure toolchain (1050z takeover session): merge_raw_6653.sh
  priority-order full rebuild, 252 gate rows / 124 third rows;
  build_verdict_6653.py 62 rows, 0 gate==third verdict mismatches,
  third_pair all identical (output/costchild-verdict-6653.csv);
  fixed audit_6653.py **62/62 PASS 0 FAIL** (57 published + 5 r5
  keys, incl. the 30M battery type); k18cal START (11:06:53Z) and
  END (11:27:59Z) brackets both PASS every pin (gate 2,794,769
  node-exact x2 per bracket, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 / clean / quads 95,670).
- Session lineage: 0310z stake + runners r1/r2 (0-9), 0620z orphan
  takeover r3 (9-24), sibling host (24-57, incl. the 230064
  cross-host agreement with the 0907z session), 1050z orphan
  takeover r5 (57-62, this closure; takeover log 4e2c1fe6cd). All
  62 per-key raw sets published (ck1-ck61), fetch-back byte-exact
  on every publish, 0 clobbers, 0 duplicate publishes.
- Operational note (230054): the legal-probe node process hung
  after writing its complete output line (event-loop keepalive via
  this environment's undici EnvHttpProxyAgent; output complete and
  valid, derived 113 == expected 113, wall 0.06s); killed
  11:22:18Z, measurement resumed and completed under the unchanged
  protocol. No other key affected; no pinned file changed.
- Registry: the 62 rows are new to the published winchild registry
  (0 overlap with the addendum-7 post-state union, machine-verified
  on this host; addendum-7 post-state reproduced exactly
  2,182 pair-unique / 2,132 kids / 101 WIN / 110 kits from the
  published chain files). addendum-8 registers the closure delta.
- Epistemic state unchanged: **11x11 empty board UNKNOWN**,
  verdicts NOT consumed, all 62 rows adoption-pending scratch; the
  class-6653 adjudication is the chain owner's alone.

## Kit

research/experiments/n11-6653-battery-0310z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
