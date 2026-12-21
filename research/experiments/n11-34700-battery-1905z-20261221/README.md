# n11-34700 battery (1905z session, 2026-12-21) — class 34700@59 cost-child battery

Class 34700 (viable_rank 92 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `92,34700,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-1905z-34700-battery-claim.md, d87a953f).

## Keys

- input/keys-34700.txt: the 59 class-34700-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 7..4893),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  101.0000 (min 86, max 108).
- Dual-service key disclosed (1): 961446 (also serves 34796, 58 unknown;
  no 34796 claim exists, no partner battery in flight). Re-measured in this
  battery per the 29892 dual-service convention so the class-34700 raw set
  stays self-contained.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_34700.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the 27514/29892/30208/
  30599/32198/32595 kits): measure_one_34700.sh per key, parallel_slice_34700.sh
  launcher (maxpar=2 on a 2-core host), merge_raw_34700.sh deterministic
  merged-raw rebuild in published priority order. Resume-safe per-key
  raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 32595 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_34700.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- IN PROGRESS (1905z session). k18cal START PASS 20:03:51Z (gate pp1/pp2
  node-exact 2794769, third 3206199/1825665 ttOverwrites=66792 clean).
  slice1 launched after kit publication (budget=3000, maxpar=2,
  STOP_AT_WIN=1).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
