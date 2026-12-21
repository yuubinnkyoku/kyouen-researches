# n11-34922 battery (2015z, 2026-12-20) — class 34922@59 cost-child battery

Class 34922 (viable_rank 71 under ifadopted_r6, u59 band, groups_served 4;
per-class-summary row `71,34922,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-20-2015z-34922-battery-claim.md).

## Keys

- input/keys-34922.txt: the 59 class-34922-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 394..4879),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys, 0 dual-service
  keys (every key serves class 34922 only; serves_count=1 for all 59 rows, so
  no in-flight cross-checks are needed). Mean legal 100.34 (min 86, max 108).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_34922.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (33511 kit pattern): measure_one_34922.sh per
  key, parallel_slice_34922.sh launcher (maxpar=2), merge_raw_34922.sh
  deterministic merged-raw rebuild in published priority order. Resume-safe
  per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 33511 kit (1955z, closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- Publication policy (env-reset lesson, strengthened per the 6518 incident):
  publish per-key raws at every key completion / small batch, not only at
  closure.

## Status

- IN PROGRESS (0030z takeover resume of the 2015z battery; the 2015z
  session stalled after ck8 22:14:46Z, ~2.2h above the takeover threshold;
  audit-first re-parse of the 34 published done keys all PASS, in-flight
  partials 903674/957204 recovered zero-loss, k18cal re-cal r1/r2+thirdr
  pin-exact - see research/claims/2026-12-21-0030z-34922-resume-claim.md).
- k18cal START PASS at 20:19:46Z (2015z, pins node-exact); re-cal
  r1/r2+thirdr PASS at ~00:45Z (0030z, pins node-exact).
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
