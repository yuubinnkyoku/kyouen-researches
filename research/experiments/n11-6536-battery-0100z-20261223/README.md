# n11 class-6536 battery (0100z, 2026-12-23): u62-band queue item viable_rank
143 = 6536@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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

The u62 band (0900z bandscan kit, band-scan-u62) queue in published
viable_rank order: rank 139 = 3984 closed (2105z lineage), 140 = 4508 in
flight (2115z), 141 = 4933 in flight (2350z; xchecked 0100z 33/33), 142
= 6126 staked (0057z; xchecked 0100z 25/25). **This kit is the
from-scratch class-6536 battery (viable_rank 143, groups_served 3), the
fifth u62-band queue item** (claim
2026-12-23-0100z-6536-battery-claim.md).

Session-context disclosure (0100z): this session first published the
4933 stake xcheck (c269fbcacd / af5dad5ba) and the 6126 stake xcheck
with the stake-race yield record (864f28f5b1 / a95906565), then staked
the next unclaimed queue item. No 6536 claim, experiment, or log
existed at the immediately-before-push re-check (claims listing
re-fetched; stake race protocol honored). The 4 citation-closable u62
classes (12253 rank 166 / 26779 rank 193 / 29201 rank 195 / 31765 rank
203) sit behind 6536 in viable_rank order and remain
adjudication-pending. Note 168531 (dual 6536+12253) is one of the
citation-closable class 12253's published-WIN-key hits pending
adjudication; a WIN on 168531 in this battery would close 12253 as
well.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce... byte-exact on
  this host this session, verified in both 0100z xcheck kits).
  keys-6536.txt is the 19th consecutive extraction (the third NEW keys
  file from the u62 children CSV this session). legal mean 106.0645
  (min 88, max 114), 0 dup s5_index, 0 dup key, 0 winchild keys.
- **Serves-classes closure: the 62 keys serve exactly {6536, 12253,
  12549, 14791, 3717, 6860, 9496, 9809}** — so only batteries of those
  classes can ever have measured them (serves-classes-driven pre-stake
  sweep, per the 0100z part-2 lesson).
- Registry cross-check (the addendum-7 post-state: 2,182 pairs / 2,132
  kids / 101 WIN, rebuilt from the 9 published chain CSVs + delta and
  stage2-verified on this host this session): **1 registry pre-measured
  key — 223961 (dual 6536+12549, LOSS, published verdict row via the
  12549 battery lineage).** No key of class 6536 has a published WIN
  row, so 6536 is not citation-closable; a from-scratch battery is
  required.
- In-flight raws-derived pre-measured keys (serves-driven sweep of the
  3717 legacy kit (2250z, 35 done), the 6860 battery (1300z, 16 done)
  and the 9809 battery (1450z, 16 done); the 12549 battery's only
  relevant key is the registry-covered 223961; no batteries exist for
  12253 / 14791 / 9496): **3 keys — 132578 (dual 3717+6536, LOSS(2) @15M
  gate 4/4 node-exact 8,986,510 + third A/B 10,502,652, 3717 kit),
  221599 (dual 6536+6860, LOSS(2) @15M gate 4/4 node-exact 6,918,196 +
  third A/B 8,101,191, 6860 kit), 223875 (dual 6536+9809, LOSS(2) @15M
  gate 4/4 node-exact 2,890,017 + third A/B 3,323,379, 9809 kit).**
  Their per-key raws (done/gate/legal/third) are copied into this kit
  byte-exact from the source kits (verified this session). Under the
  cache-reuse convention these 4 keys (223961 registry + 132578 /
  221599 / 223875 raws-derived) are NOT re-measured: **58 first
  cold-starts.**
- Dual-service 7 keys: 223961 (6536 12549), 223875 (6536 9809), 221599
  (6536 6860), 132578 (3717 6536), 168531 (6536 12253), 145097 (6536
  14791), 199231 (6536 9496). All 4 pre-measured dual keys are
  LOSS(2) (adoption-pending), so no dual-closure WIN opportunity
  remains via them; a WIN on 168531 / 145097 / 199231 (unmeasured
  partners) would close a second class.

## Kit staging

Kit staged from the published 4933 kit (2350z) by machine sed
(4933 -> 6536) with 0 non-sed tokens (the done counter already reads
/62); the inverse-transform roundtrip (6536 -> 4933) verified byte-exact
6/6 on the staged scripts; 0 residual 4933 tokens. Engines sha-pinned
byte-exact (jsreplay 845856175d3c..., third_impl 08ea958ff59c...,
k18.csv ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M,
4/4 INDET -> 30M battery, third A/B at resolving cap, A30/B30
escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 01:19:02Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Host: 2 cores, gate pass ~14 s @15M.

## Kit

research/experiments/n11-6536-battery-0100z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, the pre-measured raws copies and
closure additions are output-side only per the lane convention).
