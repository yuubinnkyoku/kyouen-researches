# n11 class-7626 battery (0510z, 2026-12-23): u62-band queue item viable_rank
147 = 7626@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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
measurement owned by a parallel host); rank 142 = 6126 in flight (0057z
stake, measurement owned by the 0247z host, 7/62 at ck7 e04a11b4b8);
rank 143 = 6536 in flight (0100z); rank 144 = 6538 staked (0247z, queued
behind 6126); rank 145 = 6653 in flight (0310z stake, measurement owned
by a parallel host, 17/62 at ck18 f64f39048f); rank 146 = 7118 in flight
(0500z stake, measurement owned by the 0500z host, 1/62 at ck2
bcd4c8fc08).
**This kit is the from-scratch class-7626 battery (viable_rank 147,
groups_served 3), the ninth u62-band queue item** (claim
2026-12-23-0510z-7626-battery-claim.md).

The 4 citation-closable u62 classes (12253 rank 166 / 26779 rank 193 /
29201 rank 195 / 31765 rank 203) sit behind 7626 in the published
viable_rank order and remain adjudication-pending.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce3b9c..., byte-exact
  verified on this host after CRLF restoration: 663,972 B, 12,082 data
  rows, sha1("blob <size>\0"+content) recomputed); the extraction
  filter (priority-ordered serves-classes selection) reproduces
  keys-3984 / keys-4508 / keys-4933 / keys-6126 / keys-6536 / keys-6538
  / keys-6653 / keys-7118 byte-exact against the same CSV —
  keys-7626.txt is the **23rd consecutive extraction** (the seventh
  NEW keys file from the u62 children CSV). legal mean 106.2903
  (min 78, max 113), 0 dup s5_index, 0 dup key, 0 winchild keys.
  sha256
  879c403b94f2db341810f38d01c023718277af89fd2c54514d7780ddaf53c423
  (pinned in MANIFEST-sha256).
- **Serves-classes closure: {4508, 7626, 9274, 10502, 13170}**
  (serves-driven pre-stake sweep).
- Registry cross-check (addendum-7 post-state rebuilt on this host from
  the published 9 chain files — published-verdict-rows.csv + addendum
  1450z/1500z/1650z/1720z/1750z-b/1720z(add5)/2020z(add6) outputs +
  costchild-verdict-16246.csv + addendum-7 delta: baseline
  2,113/2,063/98/105 and post-state **2,182 pair-unique / 2,132 kids /
  101 WIN / 110 kits, all pins matching the published addendum-7
  post-state, 0 chain conflicts**): **intersection with the 62 keys =
  1 registry pre-measured key, 169215** (dual 4508+7626, LOSS(2),
  addendum-7 row from the 4508 battery 2115z: gate 4/4 node-exact
  11,030,824 @15M result=2, third A/B pair-identical 13,215,003,
  legal 102). 0 WIN rows among the 62 -> **7626 is not
  citation-closable**; a from-scratch battery is required.
- In-flight raws-derived pre-measured keys (serves-driven sweep over
  the serves closure: 4508 battery 2115z 8 done {143353, 166805,
  169215, 169232, 169237, 169241, 169243, 169244} — only 169215 in
  this key set; 9274 battery 0430z (2026-12-20) STOP_AT_WIN terminal
  5/62 done {198774, 302514, 304471, 307901, 309408} — the 9274+7626
  dual key 274962 is NOT among them; no battery for 10502; no battery
  for 13170; the other active batteries serve classes outside this
  key set's serves closure): **0 additional keys.** Total pre-measured
  = 1 (169215). **61 first cold-starts.**
- The pre-measured 169215 per-key raws (done / gate / legal / third /
  slice, 5 files) are reused byte-exact from the published 4508
  battery kit output (2115z) into this kit's output/raw; the runner's
  done-marker skip covers it and merge_raw_7626.sh includes it in
  published priority order (6126-kit precedent for pre-measured raws
  reuse).
- Dual-service 4 keys: 274962 (partner 9274), 250354 (partner 13170),
  272612 (partner 10502), 169215 (partner 4508, pre-measured LOSS(2)
  — the 4508+7626 dual-closure WIN opportunity is already consumed).
  A WIN on 274962 / 250354 / 272612 would close a second class
  (dual-closure WIN pattern).

## Kit staging (disclosed two-source sed lineage)

- 6 scripts + engines staged from the published 7118 kit (0500z) by
  machine sed (7118 -> 7626) with **0 non-sed tokens** (the done
  counter already reads /62); the inverse transform (7626 -> 7118)
  reproduces the published 7118 scripts byte-exact 6/6 (audit /
  build_verdict / k18cal / measure_one / merge_raw / parallel_slice);
  jsreplay.js / third_impl.js are carried unchanged (sha-pinned).
- **audit_7626.py is the fixed-audit lineage**: the published
  audit_7118.py (0500z stake-time fixed audit, itself sed-staged from
  the published fixed audit_6653.py, the 0310z stake-time fixed audit,
  from the published fixed audit_6538.py, the 0247z stake-time fixed
  audit, from the published fixed audit_6126.py, the 0057z
  closure-side third-escalation fix) carried by sed 7118 -> 7626; the
  inverse transform reproduces audit_7118.py byte-exact. This is the
  fourth u62-band stake to carry the fixed audit from stake time (no
  third-escalation false-FAIL gap).
- Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 05:16:28Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Host: 2 cores.

## Kit

research/experiments/n11-7626-battery-0510z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).

## Terminal (1940z) - STOP_AT_WIN, WIN WITNESS, CLOSED

- STOP_AT_WIN terminal 47/62 at 21:12:47Z (runner r9 clean exit
  21:14:48Z): **WIN witness 56097** (single-service 7626), 45 LOSS(2),
  1 INDET@30M (274934), 15 unmeasured (completeness not claimed).
- Closure artifacts on main: per-key raws 47x5 + stop-first-win.txt +
  runner logs; merged raw-gate-passes.txt (196 rows) / raw-third.txt
  (102 rows) byte-exact (git blob sha1 verified); k18cal 4 brackets
  (START x3 + END 21:18:15Z) all pins matched;
  costchild-verdict-7626.csv 47 rows 0 mismatches.
- audit_7626.py closure-side WIN-validation fix disclosed (fixed audit
  47/47 PASS; 8910 WIN-flags-only convention; 0057z closure-side fix
  precedent).
- 56097 is a WIN costchild witness for class 7626 under ifadopted_r6,
  adoption-pending; adjudication is the chain owner's alone.
  **11x11 empty board UNKNOWN; verdicts NOT consumed.**
