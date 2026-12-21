# n11-30208 battery (1550z session, 2026-12-21) — class 30208@59 cost-child battery

Class 30208 (viable_rank 86 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `86,30208,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-1550z-30208-battery-claim.md).

## Keys

- input/keys-30208.txt: the 59 class-30208-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 19..4935),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  99.8475 (min 87, max 108).
- Dual-service keys disclosed (2, both harmless): 886915 (also serves 32198,
  viable_rank 88, unknown, no battery in flight at staging) and 898166 (also
  serves 32858, COMPLETE 0845z 2026-12-19). No partner battery is in flight.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_30208.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the 27514/29892 kits):
  measure_one_30208.sh per key, parallel_slice_30208.sh launcher (maxpar=2
  on a 2-core host), merge_raw_30208.sh deterministic merged-raw rebuild in
  published priority order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 29892 kit (27514 closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_30208.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **IN PROGRESS (1550z session; k18cal START PASS 16:01:12Z, gate pin
  `88,0,15000000,2,2794769` node-exact on pp1/pp2, third pin
  `3206199/1825665` ttOverwrites=66792; measurement slice1 launched
  16:01:58Z maxpar=2 from priority 1 = 886915).**
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
