# n11-5947 battery (2325z session, 2026-12-21) — class 5947@60 cost-child battery

Class 5947 (viable_rank 97 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `97,5947,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-2325z-5947-battery-claim.md).

Selection note: 13811@58 COMPLETE 5/58 STOP_AT_WIN (2250z session closure,
WIN child 221274, adoption-pending). In flight: 14620@58 (2315z session,
ck0 c322bda9), 11605@60 (2235z session, ck0 045cb8c7), 3717@60 (2250z
session, ck0 fd3ccee5). Claims listing re-checked at stake time: no 5947
claim exists; the next clean unclaimed fail-closed queue item is u60
rank 97 = 5947@60.

## Keys

- input/keys-5947.txt: the 60 class-5947-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  3837..5712) extracted in priority order with the s5_index as key id. The
  extraction procedure was validated against the published keys-11605.txt
  (EXACT_MATCH on all 60 rows) before use.
- Machine-checked at staging (from the published CSV, not by hand): 60 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  99.9000 (min 82, max 109).
- Dual-service keys: 0 (every key serves exactly one class in the published
  u60 worklist).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before the battery (scripts/k18cal_5947.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  11605/34917/34885/34106/30599/29892/27514/22150 kits): measure_one_5947.sh
  per key, parallel_slice_5947.sh launcher (maxpar=2 on a 2-core host),
  merge_raw_5947.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 11605 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_5947.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).

## Status

- YIELDED to the 2345z session (dual stake at 23:44Z; this session's slice
  killed by the ~23:53Z env reset; see the yield addendum in the claim).
  Standing published rows: k18cal START bracket (ck0) and key 125464
  LOSS(2) two-impl @15M (ck1) - cross-battery determinism reference for
  the 2345z battery. The 2325z session moved to class 6397@60.
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
