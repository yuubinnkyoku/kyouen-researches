# n11-27514 battery (0815z session, 2026-12-21) — class 27514@59 cost-child battery

Class 27514 (viable_rank 83 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `83,27514,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-0815z-27514-battery-claim.md).

## Keys

- input/keys-27514.txt: the 59 class-27514-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 31..5014),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  99.932 (min 84, max 108).
- Dual-service keys disclosed (3, all harmless): 839537 (also serves 28120),
  840038 (also serves 28604), 562373 (also serves 17061). All three partner
  classes' batteries date to 2026-12-19 and no claim or kit touching them
  exists on 2026-12-20/21 (machine-checked by repo code search at staging
  time), so no partner battery is in flight and no cross-checks are needed.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_27514.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the 4270/15151/21286
  kits): measure_one_27514.sh per key, parallel_slice_27514.sh launcher
  (maxpar=2 on a 2-core host), merge_raw_27514.sh deterministic merged-raw
  rebuild in published priority order. Resume-safe per-key raw + done
  markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 4270 kit (0045z, closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_27514.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **COMPLETE (59/59, 2026-12-21). Closure chain: 0815z from-scratch claim
  (env reset ~09:17Z, recovered) -> 1120z resume takeover (env reset
  ~12:05Z, recovered, ck13..ck20 49/59) -> 1415z resume takeover (stall
  since ck20 13:07:21Z; ck21..ck24 + closure, claims 69a0cf32 /
  886a6e68 / 0a5284b0 / 53c7b654 / 5461b059).**
- Final audit (1415z host, from the published per-key raws): 59/59 done
  markers; every key gate 4/4 fresh-cold node-exact @15M, all result=2
  (58 keys resolved at 15M; 668726 gate 13,772,170 LOSS(2) @15M with third
  A/B INDET runlimit:cap @15M -> A30/B30 @30M clean LOSS(2) node-identical
  16,205,789/8,387,926, the battery's only escalation); third A/B
  pair-identical on all fields except tag/wallS for all 59; legal
  derived==expected 59/59; 0 WIN rows anywhere; STOP_AT_WIN never fired.
- gate node sum 290,742,950 (min 2,087,541 = 404470 / med 4,104,132 / max
  13,772,170 = 668726). Verdict CSV 59 rows (CRLF), 0 gate==third
  verdict mismatches, 0 pair mismatches, builder deterministic
  (md5 4ef6d42e8a1d651f802e9d43384a86f6 twice).
- k18cal bracket chain: START (0815z) + reset-recovery brackets by the
  0815z/1120z sessions (7 published brackets) + rr1 (1415z reset-recovery)
  + er1 (1415z END) = 9 brackets, 18 gate rows / 9 third rows, all pins
  node-exact (gate 2,794,769 result=2 on all 18 rows; third
  3,206,199/1,825,665 ttOverwrites=66,792 on all 9 rows).
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only. With 0 WIN children, class 27514
  is a free-closure candidate under ifadopted_r6 (projection only).
- 11x11 empty board: UNKNOWN (unchanged).
