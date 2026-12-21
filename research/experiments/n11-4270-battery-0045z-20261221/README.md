# n11-4270 battery (0045z second task, 2026-12-21) — class 4270@59 cost-child battery

Class 4270 (viable_rank 74 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `74,4270,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-0045z-4270-battery-claim.md).

## Keys

- input/keys-4270.txt: the 59 class-4270-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 53..5300),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  102.1 (min 88, max 110).
- Dual-service keys disclosed (3, all harmless): 158676 (also serves 6490,
  viable_rank 76, unclaimed), 158674 (also serves 7397, viable_rank 36,
  battery COMPLETE 2026-12-19 1030z halted 36/57 STOP_AT_WIN - no in-flight
  work), 158684 (also serves 12213, viable_rank 79, unclaimed). No partner
  battery is in flight, so no cross-checks are needed.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_4270.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (34922/34934/3502 kit pattern, same lineage):
  measure_one_4270.sh per key, parallel_slice_4270.sh launcher (maxpar=2),
  merge_raw_4270.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 3502 kit (0045z, closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_4270.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at
  the stop marker before any supplementary measurement.

## Status

- **IN PROGRESS (0045z second task).**
- k18cal START PASS (see output/raw/raw-k18cal-gate.txt /
  raw-k18cal-third.txt).
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
