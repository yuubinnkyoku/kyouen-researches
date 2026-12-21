# n11-30599 battery (1640z session, 2026-12-21) — class 30599@59 cost-child battery

Class 30599 (viable_rank 87 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `87,30599,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-1640z-30599-battery-claim.md).

## Keys

- input/keys-30599.txt: the 59 class-30599-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 90..5276),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  96.254 (min 82, max 107).
- Dual-service keys: none (all 59 rows serve_count=1, class 30599 only).
  No partner battery can be in flight.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_30599.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the 27514/29892/30208
  kits): measure_one_30599.sh per key, parallel_slice_30599.sh
  launcher (maxpar=2 on a 2-core host), merge_raw_30599.sh deterministic
  merged-raw rebuild in published priority order. Resume-safe per-key
  raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 29892 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_30599.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **COMPLETE 3/59 STOP_AT_WIN (1640z session; k18cal START 16:46:56Z /
  END 17:22:24Z both PASS; measurement 16:47:28Z-17:13:37Z
  elapsed=1569s, maxpar=2, kill 0).**
- WIN children (two-impl, adoption-pending): **890352** (gate 4/4 INDET
  @15M -> 30M battery b1-b4 WIN(1) 17,823,901 node-exact; third A/B @30M
  WIN(1) 21,640,776/10,567,809 pair-identical clean) and **897801**
  (gate 4/4 WIN(1) 13,676,513 @15M node-exact; third A/B INDET @15M ->
  A30/B30 @30M WIN(1) 16,494,973 pair-identical clean).
  STOP_FIRST_WIN fired at 897801 17:06:22Z.
- Post-stop in-flight completion disclosed: 901419 (launched in the
  known stop-marker race window at 17:06:22Z; LOSS(2) two-impl @15M,
  gate 856,432 / third 1,013,321 pair-identical clean).
- Verdict CSV: output/costchild-verdict-30599.csv (3 rows, 0 gate==third
  mismatches, 0 pair mismatches; builder deterministic
  md5 d05b71f24af12aa00824cea47dcfadd1 on both runs). Merged raws:
  16 gate rows / 8 third rows. Gate node sum 189,427,384.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only (WIN-excluded
  projection candidate under ifadopted_r6).
- 11x11 empty board: UNKNOWN (unchanged).
