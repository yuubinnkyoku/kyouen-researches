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

- **COMPLETE (0815z takeover session, 2026-12-21): 3/59 STOP_AT_WIN.**
- Lineage: 0045z second task (from-scratch start, ck1 158674 + ck2 158684,
  stalled ~3h) -> 0545z takeover (staked 05:41Z, stalled ~2h35m with zero
  keys published) -> 0815z takeover (this closure; audit-first re-parse of
  the 2 published keys, k18cal reset-recovery bracket rr1/rr2 PASS).
- Measured keys (verdict CSV output/costchild-verdict-4270.csv, builder
  deterministic, md5 f56900086acd0f122cb73402b813eb53 on both runs):
  - 158674: LOSS(2) two-impl @15M (gate 4/4 fresh-cold node-exact
    6,660,635; third A/B pair-identical 7,721,254/4,261,009 clean).
  - 158684: LOSS(2) two-impl (gate 4/4 @15M node-exact 13,535,354; third
    A/B @15M INDET -> A30/B30 @30M clean node-identical 16,189,049).
  - **158676: WIN(1) two-impl — WIN child** (gate 4/4 INDET @15M -> 30M
    battery b1..b4 all WIN(1) node-exact 19,399,480; third A/B @30M
    pair-identical WIN 23,283,634/11,684,543 clean). STOP_FIRST_WIN fired
    08:46:18Z. **Cross-kit reproduction node-exact against the published
    6490-kit rows** (all 10 rows match on every field except wallS),
    satisfying the 6490 closure's reproduction requirement.
- 0 legal mismatches, 0 gate==third verdict mismatches, 0 pair
  mismatches, 1 disclosed third escalation (158684, resolved at 30M).
- k18cal brackets: START PASS (0045z), reset-recovery rr1/rr2 PASS (0815z
  takeover host), END er1/er2 PASS (all pins node-exact: gate 2,794,769
  on all 10 rows, third 3,206,199/1,825,665 ttOverwrites=66792 on all 5
  rows).
- Class 4270 WIN-excluded projection (ifadopted_r6): the class is served
  by a WIN(1) two-impl cost child, so it drops out of the r6 fail-closed
  set pending the chain owner's adjudication. Verdicts are NOT consumed;
  every row is adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
