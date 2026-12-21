# n11-14620 battery (2315z session, 2026-12-21) — class 14620@58 cost-child battery

Class 14620 (viable_rank 62 under ifadopted_r6, u59 band scan, groups_served 3;
per-class-summary row `62,14620,58,58` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-2315z-14620-battery-claim.md).

## Keys

- input/keys-14620.txt: the 58 class-14620-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 49..4861),
  extracted in priority order with the s5_index as key id. Cross-checked at
  staging against the u58 top-level children CSV
  (next-bracket-children-r6-u58.csv): the same 58 rows, byte-identical in
  (s5_index, key, legal) and priority order.
- Machine-checked at staging (from the published CSV, not by hand): 58 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys, 0 key
  collisions with other classes. Mean legal 98.9655 (min 80, max 106).
  1 dual-service key (144838 also serves 6345; the 6345 battery was claimed
  2026-12-20 and is COMPLETE, not in flight); the key is re-measured here
  per the dual-service convention.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_14620.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  13811/34917/34885/34106/27514/29892 kits): measure_one_14620.sh per key,
  parallel_slice_14620.sh launcher (maxpar=2 on a 2-core host),
  merge_raw_14620.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 13811 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_14620.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **COMPLETE 3/58 STOP_AT_WIN (2315z session; closure claim
  research/claims/2026-12-21-2315z-14620-closure.md).** slice1 ran the
  published priority order under STOP_AT_WIN=1 and stopped at the first
  measured WIN: 144838 (prio 1) WIN(1) two-impl @15M, gate 4/4 node-exact
  11967237, third A/B pair-identical res=1 14229945/7491270 ttOv=10035641
  clean, STOP_FIRST_WIN 23:31:32Z. In-flight-at-stop key 485358 ran to
  completion per the 34917 convention. Other measured keys: 484269 LOSS(2)
  two-impl @15M (12385697, third 14717314/7493206), 485358 LOSS(2) two-impl
  @15M (7878349, third 9242649/4780842). costchild-verdict-14620.csv: 3
  rows, 0 mismatches, all pairs identical. k18cal END bracket not run
  (STOP_AT_WIN terminal; per-key raws + merged raws published instead, same
  convention as the 32198/34934/34917 STOP_AT_WIN closures).
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
