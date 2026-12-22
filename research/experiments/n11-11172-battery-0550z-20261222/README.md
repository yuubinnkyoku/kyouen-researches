# n11-11172 battery (0550z session, 2026-12-22) — class 11172@60 cost-child battery

Class 11172 (viable_rank 103 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `103,11172,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-22-0550z-11172-battery-claim.md).

Selection note: u60 ranks 95-100 are in flight under other sessions (11605,
3717, 5947, 6397, 6419, 6475); rank 101 = 6532 was closed COMPLETE by the
0350z session and rank 102 = 9450 was closed COMPLETE by this 0550z session
(both STOP_AT_WIN terminals). Next unclaimed in the published rank order is
u60 rank 103 = 11172@60. Claims listing re-checked at stake time: no 11172
claim exists.

## Keys

- input/keys-11172.txt: the 60 class-11172-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  36..6153) extracted in priority order with the s5_index as key id.
  The extraction filter (exact word membership in serves_classes, priority
  sort) was validated at staging by reproducing the published
  keys-9450.txt byte-exact from the same CSV (second consecutive
  validation; the same filter also reproduced keys-6419.txt byte-exact in
  the 9450 staging).
- Machine-checked at staging (from the published CSV, not by hand): 60 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  99.9500 (min 78, max 109).
- Dual-service keys: 5 (349123 also serves 13811, 53753 also serves 1924,
  273233 also serves 8316, 167447 also serves 5231, 221289 also serves
  6271; none of those batteries has a published measurement of the shared
  kid as of staging time - checked against the published kits - so all 5
  are first cold-start records here; the keys are re-measured per the
  dual-service convention and cross-battery determinism vs any later
  partner measurement is checked at audit time).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_11172.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the
  9450/6532/6419/3717/13811/34917/34885/34106/27514/29892 kits):
  measure_one_11172.sh per key, parallel_slice_11172.sh launcher (maxpar=2
  on a 2-core host), merge_raw_11172.sh deterministic merged-raw rebuild in
  published priority order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the closed 9450 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_11172.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at
  the stop marker before any supplementary measurement. No k18cal done
  markers are published into output/raw (9450 closure lesson: they crash
  build_verdict's done-*.txt glob).

## Status

- **COMPLETE (0550z session; STOP_AT_WIN terminal at 6/60 measured, 0
  budget stop; SLICE_END 06:25:44Z, slice2 elapsed 660s wall, maxpar=2 on a
  2-core host, budget 3000s not exhausted).**
- k18cal START bracket PASS before measurement (commit 94c63918); an RR
  bracket PASS after the ~06:08-06:11Z env reset recovery (rck0 bf1eae71,
  gate pp1/pp2 node-exact 2794769, third 3206199/1825665 ttOv=66792) and
  k18cal END bracket PASS after the terminal (06:31:12Z); all pins match
  the published calibration on both host instances.
- WIN children (two, the first battery in this lineage with two WIN
  terminals):
  - key 221289 (3530962845346824192:32, legal 78, published priority 5,
    dual-service also serving class 6271): gate 4/4 fresh-cold passes
    result=1 node-exact 3625822 @15M, third A/B pair-identical result=1
    4133560/2388527 at the 15M cap (no escalation needed).
    STOP_FIRST_WIN 06:18:14Z; raws published immediately at the stop
    marker (rck1 b4d538f3), before any supplementary measurement.
  - key 273233 (1152922466679586816:0, legal 92, published priority 3,
    dual-service also serving class 8316): launched before the stop
    marker and ran to completion per the lane convention. Gate 4/4
    fresh-cold passes result=1 node-exact 10236235 @15M, third A/B
    pair-identical result=1 12041239/6472107 at the 15M cap. The gate
    node count is a node-exact replication of the same key's lost
    unpublished pre-reset observation (10236235 on pp1/pp2 before the
    env reset), a within-battery determinism check across a host
    reset; the pre-reset partial raws were never published and were
    re-measured fresh per the no-unpublished-result-trusted rule.
- Other measured keys: 53753, 349123, 167447 (measured before the env
  reset, published, re-staged byte-exact) and 392670 (launched
  pre-stop-marker, ran to completion) - all LOSS(2) two-impl @15M (gate
  4/4 fresh-cold node-exact, third A/B pair-identical res=2).
- costchild-verdict-11172.csv: 6 rows, 0 gate-vs-third verdict
  mismatches, 0 pair mismatches, deterministic rebuild (md5
  a7bd8e1ec31fde6de1c869a81fb0936a stable across two runs; LF,
  byte-exact build_verdict output). audit-output.txt: 4 PASS plus two
  expected terminal signatures (221289 and 273233 WIN-gate-row /
  WIN-third-row = STOP_AT_WIN terminals, same pattern as 221274 in the
  13811 closure, 528015 in the 34917 closure, 168462 in the 6532 closure
  and 199224 in the 9450 closure; both resolved at the 15M third cap
  with no escalation flag).
- Dual-service note: no partner battery (13811, 1924, 8316, 5231, 6271)
  has a published measurement of any shared kid as of closure time, so
  all measurements here are first cold-start records; cross-battery
  determinism checks remain open for the partner sides.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
