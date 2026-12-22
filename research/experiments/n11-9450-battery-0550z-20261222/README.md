# n11-9450 battery (0550z session, 2026-12-22) — class 9450@60 cost-child battery

Class 9450 (viable_rank 102 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `102,9450,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-22-0550z-9450-battery-claim.md).

Selection note: u60 ranks 95-100 are in flight under other sessions (11605
under the 0250z takeover-resume session, 3717 under the 0045z takeover-resume
session, 5947 under the 0250z takeover-resume session, 6397 under the 0350z
takeover-resume session, 6419 under the 0450z takeover-resume session, 6475
under the 0250z session); rank 101 = 6532 was closed COMPLETE by the 0350z
session (STOP_AT_WIN terminal, 3/60). Next unclaimed in the published rank
order is u60 rank 102 = 9450@60. Claims listing re-checked at stake time:
no 9450 claim exists.

## Keys

- input/keys-9450.txt: the 60 class-9450-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  105..6169) extracted in priority order with the s5_index as key id.
  The extraction filter (exact word membership in serves_classes, priority
  sort) was validated at staging by reproducing the published
  keys-6419.txt byte-exact from the same CSV.
- Machine-checked at staging (from the published CSV, not by hand): 60 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  102.9000 (min 86, max 112).
- Dual-service keys: 5 (274269 also serves 12213, 252023 also serves 14756,
  265096 also serves 7397, 158663 also serves 4270, 199224 also serves 6490;
  the 7397/4270/6490/12213 batteries were claimed on 2026-12-19/21 and are
  not in flight, 14756 has no battery claim yet; the keys are re-measured
  here per the dual-service convention; cross-battery determinism vs any
  published partner measurement is checked at audit time).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_9450.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  6419/6532/3717/13811/34917/34885/34106/27514/29892 kits):
  measure_one_9450.sh per key, parallel_slice_9450.sh launcher (maxpar=2 on
  a 2-core host), merge_raw_9450.sh deterministic merged-raw rebuild in
  published priority order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 6419 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_9450.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **IN PROGRESS (0550z session; k18cal START bracket, measurement launched
  from priority 1 = 274269).**
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
