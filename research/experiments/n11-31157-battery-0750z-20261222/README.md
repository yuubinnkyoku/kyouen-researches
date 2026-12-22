# n11-31157 battery (0750z session, 2026-12-22) — class 31157@60 cost-child battery

Class 31157 (viable_rank 109 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `109,31157,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-22-0750z-31157-battery-claim.md).

Selection note: u60 ranks 95-100 are in flight under other sessions (11605,
3717, 5947, 6397, 6419, 6475); ranks 101-103 (6532, 9450, 11172), 105
(14756), 106 (18134) and 107 (26516) were closed COMPLETE (STOP_AT_WIN
terminals; 26516 was a double WIN terminal); rank 104 = 11941 is in flight
under the 0550z session; rank 108 = 29231 is in flight under the 0650z
session (kit fa166cdf, ck0 2a8a05d0). Next unclaimed in the published rank
order is u60 rank 109 = 31157@60. Claims listing re-checked at stake time:
no 31157 claim exists.

## Keys

- input/keys-31157.txt: the 60 class-31157-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  24..5618) extracted in priority order with the s5_index as key id.
  The extraction filter (exact word membership in serves_classes, priority
  sort) was validated at staging by reproducing the published keys-26516.txt
  byte-exact from the same CSV (seventh consecutive validation; the same
  filter previously reproduced keys-6419.txt, keys-9450.txt, keys-11172.txt,
  keys-11941.txt, keys-14756.txt and keys-18134.txt byte-exact in earlier
  stagings).
- Machine-checked at staging (from the published CSV, not by hand): 60 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  100.3667 (min 82, max 109).
- Dual-service keys: 2 (916088 prio 24 also serves 31542, 896882 prio 30
  also serves 30409). Neither partner kit has a published measurement of
  the shared kid as of staging time (checked against the published
  31542 and 30409 kits) - both are first cold-start records here; the keys
  are re-measured per the dual-service convention and cross-battery
  determinism vs any later partner measurement is checked at audit time.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_31157.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  26516/18134/14756/11172/9450/6532/6419/3717/13811/34917/34885/34106/27514/
  29892 kits): measure_one_31157.sh per key, parallel_slice_31157.sh
  launcher (maxpar=2 on a 2-core host), merge_raw_31157.sh deterministic
  merged-raw rebuild in published priority order. Resume-safe per-key raw +
  done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the closed 26516 kit, sha-verified at staging and
  fail-closed in the drivers.
- build_verdict_31157.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at
  the stop marker before any supplementary measurement. No k18cal done
  markers are published into output/raw (9450 closure lesson: they crash
  build_verdict's done-*.txt glob).

## Status

- IN PROGRESS (0750z session; k18cal START bracket pending).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
