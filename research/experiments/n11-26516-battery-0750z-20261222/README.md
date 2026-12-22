# n11-26516 battery (0750z session, 2026-12-22) — class 26516@60 cost-child battery

Class 26516 (viable_rank 107 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `107,26516,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-22-0750z-26516-battery-claim.md).

Selection note: u60 ranks 95-100 are in flight under other sessions (11605,
3717, 5947, 6397, 6419, 6475); ranks 101-103 (6532, 9450, 11172) and 105
(14756) were closed COMPLETE (STOP_AT_WIN terminals); rank 104 = 11941 is in
flight under the 0550z session; rank 106 = 18134 is in flight under the 0650z
session (actively publishing, STOP_FIRST_WIN observed at 07:37:52Z, closure
pending). Next unclaimed in the published rank order is u60 rank 107 =
26516@60. Claims listing re-checked at stake time: no 26516 claim exists.

## Keys

- input/keys-26516.txt: the 60 class-26516-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  49..5710) extracted in priority order with the s5_index as key id.
  The extraction filter (exact word membership in serves_classes, priority
  sort) was validated at staging by reproducing the published keys-18134.txt
  byte-exact from the same CSV (sixth consecutive validation; the same
  filter previously reproduced keys-6419.txt, keys-9450.txt,
  keys-11172.txt, keys-11941.txt and keys-14756.txt byte-exact in earlier
  stagings).
- Machine-checked at staging (from the published CSV, not by hand): 60 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  100.8000 (min 74, max 111).
- Dual-service keys: 4 (799986 prio 49 also serves 25487, 815927 prio 50
  also serves 26060, 535040 prio 63 also serves 15831, 826476 prio 83
  also serves 26776). Published partner measurements checked at staging:
  799986 has a published LOSS(2) measurement in the closed 25487/26776 kit
  (gate 2232522 @15M, third 2514255, verdict row identical) and 815927 has a
  published LOSS(2) measurement in the closed 26060 kit (gate 2897094 @15M,
  third 3332072); both are re-measured here per the dual-service convention
  and cross-battery determinism vs those published values is checked at
  audit time. 535040 (partner kit 15831) and 826476 (partner kit
  25487/26776) have no published partner measurement of the shared kid as
  of staging time (checked against the published kits) - first cold-start
  records here.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_26516.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  18134/14756/11172/9450/6532/6419/3717/13811/34917/34885/34106/27514/29892
  kits): measure_one_26516.sh per key, parallel_slice_26516.sh launcher
  (maxpar=2 on a 2-core host), merge_raw_26516.sh deterministic merged-raw
  rebuild in published priority order. Resume-safe per-key raw + done
  markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the closed 14756 kit, sha-verified at staging and
  fail-closed in the drivers.
- build_verdict_26516.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at
  the stop marker before any supplementary measurement. No k18cal done
  markers are published into output/raw (9450 closure lesson: they crash
  build_verdict's done-*.txt glob).

## Status

- COMPLETE (0750z session; STOP_AT_WIN terminal 6/60, elapsed 917s,
  SLICE_END 08:05:10Z). Double WIN terminal (same pattern as the 11172
  closure): WIN children 826476 (prio 83, dual also serves 26776, first
  cold-start, legal 74 = battery min) and 826480 (prio 81, single-service,
  launched pre-marker run-to-completion), both WIN(1) two-impl @15M
  (826476: gate 4/4 fresh-cold node-exact 3983360, third A/B pair-identical
  4516057/2686386; 826480: gate 4/4 node-exact 10217969, third A/B
  pair-identical 12108319/6309465). STOP_FIRST_WIN fired on 826476 at
  07:57:14Z; 826480 completed after the marker per the pre-marker
  run-to-completion convention.
- Cross-battery reproductions: 799986 LOSS(2) node-exact reproduces the
  published 25487/26776 kit measurement (gate 2232522, third 2514255);
  815927 LOSS(2) node-exact reproduces the published 26060 kit measurement
  (gate 2897094, third 3332072). 535040 and 773473 are first cold-start
  LOSS(2) records.
- Closure pipeline: k18cal START PASS (07:48:50Z) and END PASS (08:08:54Z),
  both brackets node-exact on the pins; merge_raw 24 gate rows / 12 third
  rows; build_verdict 6 rows, 0 mismatch, md5 ad0fbefa2328097cf5090508f07dc570
  stable across 2 runs (LF); audit 4 PASS + 2 expected terminal signatures
  (826476/826480 WIN-gate-row/WIN-third-row), REMAINING 54 keys.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. The 2 WIN(1) rows are
  adoption-pending scratch measurements, not adjudicated verdicts.
- 11x11 empty board: UNKNOWN (unchanged).
