# n11-6532 battery (0350z session, 2026-12-22) — class 6532@60 cost-child battery

Class 6532 (viable_rank 101 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `101,6532,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-22-0350z-6532-battery-claim.md).

Selection note: u60 ranks 95-100 are in flight under other sessions (11605
under the 0250z takeover-resume, 3717 under the 0045z takeover-resume, 5947
under the 0250z takeover-resume, 6397 under the 0155z takeover-resume, 6419
under the 0155z session, 6475 under the 0250z session). Next unclaimed in
the published rank order is u60 rank 101 = 6532@60. Claims listing
re-checked at stake time: no 6532 claim exists.

## Keys

- input/keys-6532.txt: the 60 class-6532-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  94..6162) extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 60 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  101.5333 (min 88, max 110).
- Dual-service keys: 1 (168462 also serves 12249; the 12249 battery was
  claimed on 2026-12-19 and is not in flight; the key is re-measured here
  per the dual-service convention; cross-battery determinism vs any
  published partner measurement is checked at audit time).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_6532.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  6419/3717/13811/34917/34885/34106/27514/29892 kits): measure_one_6532.sh per
  key, parallel_slice_6532.sh launcher (maxpar=2 on a 2-core host),
  merge_raw_6532.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 6419 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_6532.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **COMPLETE (0350z session; STOP_AT_WIN terminal at 3/60, slice1
  elapsed 1652s, budget 3000s not exhausted).**
- WIN child: 168462 (priority 1, dual-service also serving 12249) measured
  WIN(1) by both engines, node-exact on every replay field vs the published
  12249-battery WIN measurement (2215z closure): gate 4/4 fresh-cold
  node-exact 7228855 @15M, third A/B pair-identical WIN(1) 8485829/4519629
  ttOv=4291568. STOP_FIRST_WIN 04:16:01Z; raws published immediately
  (commit ce0ae5ab).
- Other measured keys: 202556 LOSS(2) two-impl @15M (gate node-exact
  3752945, third pair-identical 4336141/2373548); 200600 INDET at the full
  30M escalation (gate 4/4 INDET @15M -> 30M battery 4/4 INDET at the 30M
  budget -> third A/B INDET -> A30/B30 INDET, runlimit:cap 30000001,
  recorded as verdict 0, adoption-pending). Both were launched before the
  stop marker was detected and ran to completion per the lane convention.
- k18cal START and END brackets both PASS (gate pp1/pp2 node-exact 2794769
  @15M, third 3206199/1825665 ttOv=66792).
- costchild-verdict-6532.csv: 3 rows, 0 gate-vs-third mismatches, 0 pair
  mismatches, deterministic rebuild (md5 stable across two runs).
  audit-output.txt: 2 PASS plus the one expected terminal signature
  (168462 WIN rows = STOP_AT_WIN terminal).
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only. Nothing here asserts or projects
  a class-6532 verdict.
- 11x11 empty board: UNKNOWN (unchanged).
