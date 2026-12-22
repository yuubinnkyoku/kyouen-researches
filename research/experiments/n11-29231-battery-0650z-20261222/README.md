# n11-29231 battery (0650z session, 2026-12-22) — class 29231@60 cost-child battery

Class 29231 (viable_rank 108 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `108,29231,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-22-0650z-29231-battery-claim.md).

Selection note: u60 ranks 95-104 in flight or closed under other sessions;
105 = 14756 and 106 = 18134 closed COMPLETE by this 0650z session
(STOP_AT_WIN terminals 4/60 and 2/60); 107 = 26516 taken by the 0750z
session (in flight, WIN child 826476 published). Next unclaimed was u60
rank 108 = 29231@60. Claims listing re-checked at stake time: no 29231
claim existed.

## Keys

- input/keys-29231.txt: the 60 class-29231-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  1..5534) extracted in priority order with the s5_index as key id.
  The extraction filter (exact word membership in serves_classes, priority
  sort) was validated at staging by reproducing the published keys-18134.txt
  byte-exact from the same CSV (sixth consecutive validation).
- Machine-checked at staging: 60 keys, 0 duplicate key ids, 0 duplicate
  keys, 0 1500z winchild keys. Mean legal 99.6333 (min 82, max 109).
- Dual-service keys: 3 (528637 prio 1 also serves 16982, 855593 prio 5
  also serves 28003, 879232 prio 42 also serves 29046). Published partner
  measurements at staging time:
  - 528637: LOSS(2) two-impl @15M published in the 16982 kit
    (n11-16982-battery-0840z-20261221; gate 4/4 node-exact 6432374,
    third A/B pair-identical 7489031/3990943) - cross-battery LOSS
    reproduction opportunity.
  - 855593: LOSS(2) two-impl @15M published in the 28003 kit
    (n11-28003-battery-1035z-20261221; gate 4/4 node-exact 2648299,
    third A/B pair-identical 3006390/1776287) - cross-battery LOSS
    reproduction opportunity.
  - 879232: no published partner measurement (29046 kit has no per-key
    raws for it) - first cold-start record here.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_29231.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M,
  4/4 INDET -> 30M battery (b1..b4), third A/B pair at the resolving cap,
  third INDET at cap -> A30/B30 escalation @30M, STOP_AT_WIN=1.
- Per-key parallel structure (same closed lineage as the
  18134/14756/11172/9450/6532/6419/3717/13811/34917/34885/34106/27514
  kits): measure_one_29231.sh per key, parallel_slice_29231.sh launcher
  (maxpar=2 on a 2-core host), merge_raw_29231.sh deterministic merged-raw
  rebuild in published priority order. Resume-safe per-key raw + done
  markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the closed 18134 kit, sha-verified at staging and
  fail-closed in the drivers.
- build_verdict_29231.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker. No k18cal done markers are published into output/raw.

## Status

- IN PROGRESS (0650z session continuation; slice1 not yet launched at
  publication time of the kit + claim).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
