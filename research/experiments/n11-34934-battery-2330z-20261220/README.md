# n11-34934 battery (2330z, 2026-12-20) — class 34934@59 cost-child battery

Class 34934 (viable_rank 72 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `72,34934,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-20-2330z-34934-battery-claim.md).

## Keys

- input/keys-34934.txt: the 59 class-34934-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 226..5279),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys, 0 dual-service
  keys (every key serves class 34934 only; serves_count=1 for all 59 rows, so
  no in-flight cross-checks are needed). Mean legal 100.49 (min 88, max 107).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_34934.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (34922 kit pattern, same lineage): measure_one_34934.sh
  per key, parallel_slice_34934.sh launcher (maxpar=2), merge_raw_34934.sh
  deterministic merged-raw rebuild in published priority order. Resume-safe
  per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 34922 kit (2015z, closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- Publication policy (env-reset lesson, strengthened per the 6518 incident):
  publish per-key raws at every key completion / small batch, not only at
  closure.

## Status

- IN PROGRESS (2330z session). k18cal START PASS at 23:29:05Z
  (output/raw/raw-k18cal-gate.txt 2 passes node-exact, pin match;
  output/raw/raw-k18cal-third.txt pin match ttOverwrites=66792).
- ck1 (00:1xZ): 7/59 done, STOP_AT_WIN fired. Measured keys:
  353108 LOSS(2) two-impl @15M (gate 4/4 node-exact 6,381,061; third A/B
  pair-identical 7,551,766), 438596 LOSS(2) (5,680,438 / 6,707,329),
  **546106 WIN(1) two-impl @30M** (gate 4/4 INDET @15M -> 30M battery 4/4
  WIN node-exact 16,906,252; third A/B pair-identical WIN 20,343,948 /
  10,376,286) - first WIN, STOP_FIRST_WIN at 00:10:30Z, 628063 LOSS(2),
  734198 LOSS(2), 811924 LOSS(2), 867567 LOSS(2). In-flight workers
  (901174, 921919) run to completion per the lane convention; their rows
  are included when done. Class 34934 WIN-excluded projection via WIN
  child 546106 (adjudication is the chain owner's only; verdicts are NOT
  consumed).
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
