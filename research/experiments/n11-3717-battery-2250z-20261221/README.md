# n11-3717 battery (2250z session, 2026-12-21) — class 3717@60 cost-child battery

Class 3717 (viable_rank 96 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `96,3717,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-2250z-3717-battery-claim.md).

Selection note: u60 rank 95 = 11605 is in flight under the 2235z session
(ck0 published); u59 rank 62 = 14620@58 is in flight under the 2315z session
(claim 2026-12-21-2315z-14620-battery-claim.md). Next unclaimed in the
published rank order is u60 rank 96 = 3717@60. Claims listing re-checked
at stake time: no 3717 claim exists.

## Keys

- input/keys-3717.txt: the 60 class-3717-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  70..6157) extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 60 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  103.7500 (min 84, max 111).
- Dual-service keys: 1 (132397 also serves 12549; the 12549 battery was
  claimed on 2026-12-19/20 and is not in flight; the key is re-measured
  here per the dual-service convention; cross-battery determinism vs any
  published partner measurement is checked at audit time).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_3717.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  13811/34917/34885/34106/27514/29892 kits): measure_one_3717.sh per key,
  parallel_slice_3717.sh launcher (maxpar=2 on a 2-core host),
  merge_raw_3717.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 13811 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_3717.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **IN PROGRESS (2250z session; k18cal START bracket, measurement launched
  from priority 1 = 132397).**
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
