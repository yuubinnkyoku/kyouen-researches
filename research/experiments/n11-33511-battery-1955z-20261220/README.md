# n11-33511 battery (1955z, 2026-12-20) — class 33511@59 cost-child battery

Class 33511 (viable_rank 70 under ifadopted_r6, u59 band, groups_served 4;
per-class-summary row `70,33511,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-20-1955z-33511-battery-claim.md).

## Keys

- input/keys-33511.txt: the 59 class-33511-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 168..5277),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging: 59 keys, 0 duplicate key ids, 0 duplicate keys,
  0 1500z winchild keys, 0 dual-service keys (every key serves class 33511
  only; serves_count=1 for all 59 rows, so no in-flight cross-checks are
  needed). Mean legal 98.93 (min 86, max 108).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_33511.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (12235 kit pattern): measure_one_33511.sh per
  key, parallel_slice_33511.sh launcher (maxpar=2, host 2 cores),
  merge_raw_33511.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 33072 kit (1355z, closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- Publication policy (env-reset lesson, strengthened per the 6518 incident):
  publish per-key raws at every key completion / small batch, not only at
  closure.

## Status

- **COMPLETE (1955z session): 4/59 keys measured, STOP_AT_WIN at the first
  WIN key.** k18cal START PASS at 19:51:52Z and END PASS at 20:42:59Z
  (both brackets: gate 2 passes node-exact pin
  `88,0,15000000,2,2794769`, third pin
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- Measured keys (verdict CSV output/costchild-verdict-33511.csv, builder
  deterministic, md5 identical on 2 runs):
  - 384818 LOSS(2) two-impl @15M (gate 4/4 fresh-cold node-exact 7,260,115;
    third A/B pair-identical 8,717,138, ttOverwrites=4,522,870)
  - **467597 WIN(1) two-impl @30M** (gate 4/4 INDET @15M -> 30M battery
    4/4 WIN node-exact 22,569,522; third A/B pair-identical WIN 27,092,936,
    ttOverwrites=22,898,632) - first WIN -> STOP_FIRST_WIN 20:34:22Z
  - **560171 WIN(1) two-impl @30M** (gate 4/4 INDET @15M -> 30M battery
    4/4 WIN node-exact 16,343,142; third A/B pair-identical WIN 19,835,410,
    ttOverwrites=15,641,106) - in-flight worker, completed after the stop
    marker (independent second WIN key)
  - 661126 LOSS(2) two-impl @15M (gate 9,405,652; third pair-identical
    11,219,081, ttOverwrites=7,024,777) - in-flight worker, completed after
    the stop marker
- 0 gate==third verdict mismatches, 0 third pair mismatches, 0 legal
  mismatches (legal-mismatch.log absent), 0 A30/B30 third escalations
  (both WIN keys resolved at the 30M gate cap), 2 INDET gate escalations
  @15M->30M (the two WIN keys).
- **Class 33511 WIN-excluded projection via WIN children 467597 and
  560171, both two-impl** (two independent WIN keys in the same class;
  stronger than the single-WIN-child precedents). Verdicts are NOT
  consumed; adoption of the projection is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged). No class-level WIN/LOSS claim is
  made from these mid-battery results.
