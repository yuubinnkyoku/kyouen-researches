# n11-34917 battery (2150z session, 2026-12-21) — class 34917@59 cost-child battery

Class 34917 (viable_rank 94 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `94,34917,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-2150z-34917-battery-claim.md).

## Keys

- input/keys-34917.txt: the 59 class-34917-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 82..5278),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys, 0 key
  collisions with other classes. Mean legal 99.6610 (min 84, max 107). No
  dual-service keys (all rows serve only class 34917). No partner battery
  is in flight.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_34917.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  34885/34106/27514/29892 kits): measure_one_34917.sh per key,
  parallel_slice_34917.sh launcher (maxpar=2 on a 2-core host),
  merge_raw_34917.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 34885 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_34917.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **IN PROGRESS (2150z session; k18cal START bracket, measurement launched
  from priority 1 = 962382).**
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
