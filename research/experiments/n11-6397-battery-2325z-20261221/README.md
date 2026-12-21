# n11-6397 battery (2325z session, 2026-12-21) — class 6397@60 cost-child battery

Class 6397 (viable_rank 98 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `98,6397,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-2325z-6397-battery-claim.md).

Selection note: 14620@58 COMPLETE 3/58 STOP_AT_WIN (2315z session closure
dd9572bb, WIN child 144838, adoption-pending). In flight: 11605@60 (2235z
session), 3717@60 (2250z session), 5947@60 (2345z session; the 2325z
session's earlier 5947 stake was yielded to it after the ~23:53Z env reset,
see the 5947 yield addendum). Claims listing re-checked at stake time: no
6397 claim exists; the next clean unclaimed fail-closed queue item is u60
rank 98 = 6397@60.

## Keys

- input/keys-6397.txt: the 60 class-6397-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  16..6165) extracted in priority order with the s5_index as key id. The
  extraction procedure was validated against the published keys-11605.txt
  (EXACT_MATCH on all 60 rows) before use.
- Machine-checked at staging (from the published CSV, not by hand): 60 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  101.2333 (min 84, max 110).
- Dual-service keys: 2 (222945 also serves 13397, 179267 also serves 4763;
  both re-measured per the lane convention; cross-battery determinism vs
  any published partner measurement is checked at audit time).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before the battery (scripts/k18cal_6397.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  11605/34917/34885/34106/30599/29892/27514/22150 kits): measure_one_6397.sh
  per key, parallel_slice_6397.sh launcher (maxpar=2 on a 2-core host),
  merge_raw_6397.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 11605 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_6397.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).

## Status

- IN FLIGHT (2325z session). k18cal START bracket and per-key raws are
  published as they complete; a WIN child's raws are published immediately
  at the stop marker before any supplementary measurement.
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
