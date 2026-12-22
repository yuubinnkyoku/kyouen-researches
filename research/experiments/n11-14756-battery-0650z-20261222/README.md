# n11-14756 battery (0650z session, 2026-12-22) — class 14756@60 cost-child battery

Class 14756 (viable_rank 105 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `105,14756,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-22-0650z-14756-battery-claim.md).

Selection note: u60 ranks 95-100 are in flight under other sessions (11605,
3717, 5947, 6397, 6419, 6475); ranks 101-103 (6532, 9450, 11172) were closed
COMPLETE (STOP_AT_WIN terminals) and rank 104 = 11941 is in flight under the
0550z session (5/60 at 06:45Z). Next unclaimed in the published rank order is
u60 rank 105 = 14756@60. Claims listing re-checked at stake time: no 14756
claim exists.

## Keys

- input/keys-14756.txt: the 60 class-14756-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  20..6140) extracted in priority order with the s5_index as key id.
  The extraction filter (exact word membership in serves_classes, priority
  sort) was validated at staging by reproducing the published keys-11172.txt
  and keys-11941.txt byte-exact from the same CSV (third and fourth
  consecutive validations; the same filter previously reproduced
  keys-6419.txt, keys-9450.txt byte-exact in earlier stagings).
- Machine-checked at staging (from the published CSV, not by hand): 60 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  104.8167 (min 94, max 112).
- Dual-service keys: 5.
  - 350122 (prio 20, also serves 12213): the 12213 battery has a PUBLISHED
    measurement of this kid - LOSS(2) two-impl @15M, gate 4/4 node-exact
    6066594, third A/B pair-identical 7159052/3688409. Re-measured here per
    the dual-service convention; cross-battery determinism is checked at
    audit time (LOSS side).
  - 265100 (prio 91, also serves 7397): the 7397 battery has a PUBLISHED
    measurement of this kid - WIN(1) two-impl @15M, gate 4/4 node-exact
    7755941, third A/B pair-identical 9117516/4739799. Per the STOP_AT_WIN
    design this key is expected to terminate the battery; the re-measure is
    a cross-battery WIN reproduction check (same pattern as 168462 in the
    6532 closure reproducing the 12249 published WIN).
  - 158665 (prio 93, also serves 4270): no published partner measurement
    (4270 kit has 3 done markers, none for this kid) - first cold-start
    record.
  - 145084 (prio 96, also serves 6490): no published partner measurement
    (6490 kit has 2 done markers, none for this kid) - first cold-start
    record.
  - 252023 (prio 106, also serves 9450): the 9450 battery has a PUBLISHED
    measurement of this kid - LOSS(2) two-impl @15M, gate 4/4 node-exact
    8004522, third A/B pair-identical 9359519/4917539. Likely unreached if
    the stop marker fires at 265100 (launching stops at the marker;
    already-launched workers run to completion per the lane convention).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_14756.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  11172/9450/6532/6419/3717/13811/34917/34885/34106/27514/29892 kits):
  measure_one_14756.sh per key, parallel_slice_14756.sh launcher (maxpar=2
  on a 2-core host), merge_raw_14756.sh deterministic merged-raw rebuild in
  published priority order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the closed 11172 kit (git blob sha verified at
  staging: 12eac69518c92725ff9c4ac4f6479550b8cd390d /
  75fe206adf8fba5a37b4154b43ffaeb7d1bfc385), sha-verified at staging and
  fail-closed in the drivers.
- build_verdict_14756.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at
  the stop marker before any supplementary measurement. No k18cal done
  markers are published into output/raw (9450 closure lesson: they crash
  build_verdict's done-*.txt glob).

## Status

- IN PROGRESS (0650z session; k18cal START bracket pending).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
