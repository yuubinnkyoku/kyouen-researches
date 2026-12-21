# n11-3502 battery (0045z, 2026-12-21) — class 3502@59 cost-child battery

Class 3502 (viable_rank 73 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `73,3502,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-0045z-3502-battery-claim.md).

## Keys

- input/keys-3502.txt: the 59 class-3502-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 3379..5015),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys, 0 dual-service
  keys (every key serves class 3502 only; serves_count=1 for all 59 rows, so
  no in-flight cross-checks are needed). Mean legal 100.59 (min 87, max 109).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_3502.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (34922/34934 kit pattern, same lineage):
  measure_one_3502.sh per key, parallel_slice_3502.sh launcher (maxpar=2),
  merge_raw_3502.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 34934 kit (2330z, closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- Publication policy (env-reset lesson, strengthened per the 6518 incident):
  publish per-key raws at every key completion / small batch, not only at
  closure.

## Status

- **IN PROGRESS (0045z session). 7/59 banked at ck3 (~01:33Z).**
- k18cal START PASS at 00:46:01Z (gate 2 passes node-exact
  `88,0,15000000,2,2794769`, third node-exact
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- Measured keys (7): 121659 LOSS(2) two-impl @15M (gate 4/4 node-exact
  5,469,485; third A/B pair-identical 6,439,109), 121660 LOSS(2)
  (6,334,332 / 7,432,617), 121674 LOSS(2) (11,977,896 / 14,256,203,
  heavy key), 121661 LOSS(2) (5,452,042 / 6,382,175), 121672 LOSS(2)
  (5,485,364 / 6,453,464), 121679 LOSS(2) (8,365,744 / 9,952,410),
  121667 LOSS(2) (7,875,330 / 9,319,929). 0 WIN so far, 0 legal
  mismatch, 0 gate==third verdict mismatch, 0 third pair mismatch.
  In flight at ck3: 121666 (gate 4/4 INDET @15M -> 30M battery b1..b3
  all WIN(1) node-exact 25,504,536 so far - potential WIN child).
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
