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

- **COMPLETE (0550z session; STOP_AT_WIN terminal at 8/60 measured, 0
  budget stop; SLICE_END 05:50:06Z, slice1 elapsed 2184s wall, maxpar=2 on a
  2-core host, budget 3000s not exhausted).**
- k18cal START bracket PASS before measurement (commit 75933fcd) and k18cal
  END bracket PASS after the terminal (both: gate pp1/pp2 node-exact
  2794769 @15M; third 3206199/1825665 ttOv=66792; all pins match the
  published calibration).
- WIN child: key 199224 (8070450549427798016:16384, legal 102, published
  priority 5, dual-service also serving class 6490) measured WIN by both
  engines: gate 4/4 fresh-cold passes result=1 node-exact 14668436 @15M;
  third A/B at the 15M cap pair-identical INDET (runlimit 15000001 /
  7782264); A30/B30 @30M escalation pair-identical result=1
  17377561/9089299. STOP_FIRST_WIN 05:46:24Z; raws published immediately
  at the stop marker (commit 51cde0c4), before any supplementary
  measurement.
- Dual-service note: the 6490 partner battery has no published measurement
  of 199224 as of closure time (checked against the published 6490 kit
  raws), so this is the first cold-start record of the key; the
  cross-battery determinism check remains open for the partner side.
- Other measured keys (all launched before the stop marker and run to
  completion per the lane convention where applicable): 274269, 252023,
  265096, 158663, 323764, 323381, 321830 - all LOSS(2) two-impl @15M
  (gate 4/4 fresh-cold node-exact, third A/B pair-identical res=2).
- costchild-verdict-9450.csv: 8 rows, 0 gate-vs-third verdict mismatches,
  0 pair mismatches, deterministic rebuild (md5
  cb3bbe75af0cb555d20c275573dde492 stable across two runs; LF,
  byte-exact build_verdict output). audit-output.txt: 7 PASS plus the one
  expected terminal signature (199224 WIN-gate-row/WIN-third-row =
  STOP_AT_WIN terminal, same pattern as 221274 in the 13811 closure,
  528015 in the 34917 closure and 168462 in the 6532 closure).
- Staging deviation disclosed and fixed: ck0 published a
  done-k18cal-START.txt marker into output/raw (the closed-lineage kits keep
  no k18cal done markers there; build_verdict's done-*.txt glob crashes on
  the non-numeric name). Removed in commit d8ff02c1 before the closure
  rebuild; no measurement data affected.
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
