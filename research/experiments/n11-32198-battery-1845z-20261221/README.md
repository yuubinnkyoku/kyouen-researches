# n11-32198 battery (1845z session, 2026-12-21) — class 32198@59 cost-child battery

Class 32198 (viable_rank 88 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `88,32198,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-1845z-32198-battery-claim.md).

## Keys

- input/keys-32198.txt: the 59 class-32198-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 13..4929),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  99.4746 (min 84, max 107).
- Dual-service keys disclosed (3): 930538 (also serves 32595, viable_rank 89,
  unclaimed, no partner battery in flight), 930859 (also serves 32858,
  COMPLETE 0845z 2026-12-19) and 886915 (also serves 30208, in flight under
  the 1850z takeover session; 886915 was already measured LOSS(2) two-impl
  @15M in the 30208 battery ck1). Per the 29892 dual-service convention all
  three are re-measured in this battery so the class-32198 raw set stays
  self-contained; the 886915 re-measurement doubles as a cross-battery
  determinism check (node-exact expected).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_32198.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the 27514/29892/30208/
  30599 kits): measure_one_32198.sh per key, parallel_slice_32198.sh
  launcher (maxpar=2 on a 2-core host), merge_raw_32198.sh deterministic
  merged-raw rebuild in published priority order. Resume-safe per-key
  raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 30599 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_32198.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **IN PROGRESS (1845z session; k18cal START PASS 18:44:50Z, measurement
  launched from priority 13 = 930538).**
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
