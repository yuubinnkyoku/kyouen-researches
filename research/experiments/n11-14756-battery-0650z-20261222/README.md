# n11-14756 battery (0650z session, 2026-12-22) — class 14756@60 cost-child battery

Class 14756 (viable_rank 105 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `105,14756,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-22-0650z-14756-battery-claim.md).

Selection note: u60 ranks 95-100 are in flight under other sessions (11605,
3717, 5947, 6397, 6419, 6475); ranks 101-103 (6532, 9450, 11172) were closed
COMPLETE (STOP_AT_WIN terminals) and rank 104 = 11941 is in flight under the
0550z session. Next unclaimed in the published rank order was u60 rank 105 =
14756@60. Claims listing re-checked at stake time: no 14756 claim existed.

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
- Dual-service keys: 5 (350122 also serves 12213, 265100 also serves 7397,
  158665 also serves 4270, 145084 also serves 6490, 252023 also serves
  9450).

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
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker before any supplementary measurement. No k18cal done
  markers are published into output/raw (9450 closure lesson).

## Status

- **COMPLETE (0650z session; STOP_AT_WIN terminal at 4/60 measured, 0
  budget stop; SLICE_END 07:20:59Z, slice1 elapsed 1137s wall, maxpar=2 on a
  2-core host, budget 3000s not exhausted).**
- k18cal START bracket PASS before measurement (ck0 01b82aa6) and k18cal END
  bracket PASS after the terminal (07:22:36Z); all pins match the published
  calibration (gate pp1/pp2 node-exact 2794769, third 3206199/1825665,
  ttOv=66792) on both brackets.
- WIN child (STOP_AT_WIN terminal):
  - key 265100 (1441151897938427904:16386, legal 94, published priority 91,
    dual-service also serving class 7397): gate 4/4 fresh-cold passes
    result=1 node-exact 7755941 @15M, third A/B pair-identical result=1
    9117516/4739799 at the 15M cap (no escalation needed).
    STOP_FIRST_WIN 07:10:21Z; raws published immediately at the stop marker
    (ck1 10e59f38), before any supplementary measurement.
  - **Cross-battery WIN reproduction: every replay field of the 265100
    measurement matches the published 7397 battery measurement of the same
    kid (gate 7755941, third 9117516/4739799, ttOverwrites=4923219,
    quads=95670) - the second cross-battery WIN reproduction in the u60
    band after 168462 (6532 vs 12249), here across a different host
    instance.**
- Cross-battery LOSS reproduction: key 350122 (prio 20, dual also serving
  12213) - LOSS(2) two-impl @15M, gate 4/4 node-exact 6066594, third A/B
  pair-identical 7159052/3688409, matching every replay field of the
  published 12213 battery measurement of the same kid.
- First cold-start records: keys 158665 (prio 93, dual also serving 4270)
  and 145084 (prio 96, dual also serving 6490), both LOSS(2) two-impl @15M
  (gate 4/4 fresh-cold node-exact 11750200 / 9178478, third A/B
  pair-identical res=2 13766256/7024909 and 10969391/5659622); launched
  before the stop marker and ran to completion per the lane convention.
  Partner batteries 4270 and 6490 have no published measurement of these
  kids; cross-battery determinism checks remain open on the partner sides.
- 252023 (prio 106, dual also serving 9450, published partner LOSS(2)
  measurement in the 9450 kit) was not reached: the stop marker fired at
  265100 before its launch.
- costchild-verdict-14756.csv: 4 rows, 0 gate-vs-third verdict mismatches,
  0 pair mismatches, deterministic rebuild (md5
  a711449148e7abdcf889a9c6be03ea9a stable across two runs; LF, byte-exact
  build_verdict output). audit-output.txt: 3 PASS plus one expected
  terminal signature (265100 WIN-gate-row / WIN-third-row = STOP_AT_WIN
  terminal, same pattern as 221274 in the 13811 closure, 528015 in the
  34917 closure, 168462 in the 6532 closure, 199224 in the 9450 closure
  and 221289/273233 in the 11172 closure; resolved at the 15M third cap
  with no escalation flag).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
