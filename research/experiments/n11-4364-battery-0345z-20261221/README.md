# n11-4364 battery (0345z, 2026-12-21) — class 4364@59 cost-child battery

Class 4364 (viable_rank 75 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `75,4364,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; COMPLETE 25/59 STOP_AT_WIN (closure 0345z)
(research/claims/2026-12-21-0345z-4364-battery-claim.md).

## Keys

- input/keys-4364.txt: the 59 class-4364-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 3444..5302),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  102.085 (min 84, max 111).
- Dual-service keys: NONE (all 59 rows have serves_count=1 in the published
  worklist CSV). No partner battery exists for any key of this class; no
  cross-checks are needed.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_4364.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (4270/3502/34934 kit pattern, same lineage):
  measure_one_4364.sh per key, parallel_slice_4364.sh launcher (maxpar=2),
  merge_raw_4364.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 4270 kit (0045z, same closed lineage
  as the 3502 kit), sha-verified at staging and fail-closed in the drivers.
- build_verdict_4364.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at
  the stop marker before any supplementary measurement.

## Status

- **COMPLETE 25/59 STOP_AT_WIN (0345z).** 24 keys LOSS(2) two-impl (23 @15M + 162793 third-INDET-at-15M escalated A30/B30 @30M clean, node-identical 17,208,073) + WIN child 162791 WIN(1) two-impl (gate 4/4 fresh-cold node-exact 6,706,708, third A/B pair node-identical 7,857,520, legal 92 match) -> **class 4364 WIN-excluded projection under ifadopted_r6 (adjudication chain-owner only)**. k18cal START/RESUME/END brackets all pin-exact. Verdict CSV 25 rows, 0 gate==third mismatch, 0 pair mismatch, 0 legal mismatch, builder deterministic (md5 398056a9 2x). Env-reset ~04:44Z disclosed in the claim addendum; post-reset re-measurements node-identical to pre-reset session records.
- k18cal START PASS (see output/raw/raw-k18cal-gate.txt /
  raw-k18cal-third.txt; both pins node-exact on this host).
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
