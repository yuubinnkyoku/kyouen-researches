# n11-18134 battery (0650z session, 2026-12-22) — class 18134@60 cost-child battery

Class 18134 (viable_rank 106 under ifadopted_r6, u60 band, groups_served 3;
per-class-summary row `106,18134,60,60` of the published u60 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u60).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-22-0650z-18134-battery-claim.md).

Selection note: u60 ranks 95-100 in flight under other sessions; 101-103
closed COMPLETE; 104 = 11941 in flight under the 0550z session; 105 = 14756
closed COMPLETE by this 0650z session (STOP_AT_WIN terminal 4/60,
cross-battery WIN+LOSS reproductions). Next unclaimed was u60 rank 106 =
18134@60. Claims listing re-checked at stake time: no 18134 claim existed.

## Keys

- input/keys-18134.txt: the 60 class-18134-serving rows of the published u60
  worklist CSV (next-bracket-children-r6-u60.csv, worklist priorities
  57..5688) extracted in priority order with the s5_index as key id.
  The extraction filter (exact word membership in serves_classes, priority
  sort) was validated at staging by reproducing the published keys-14756.txt
  byte-exact from the same CSV (fifth consecutive validation).
- Machine-checked at staging: 60 keys, 0 duplicate key ids, 0 duplicate
  keys, 0 1500z winchild keys. Mean legal 99.9500 (min 86, max 109).
- Dual-service keys: 3 (604094 prio 57 also serves 18958, 604726 prio 58
  also serves 19659, 528417 prio 67 also serves 16635); none has a published
  partner measurement as of staging time - all 3 are first cold-start
  records here.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_18134.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M,
  4/4 INDET -> 30M battery (b1..b4), third A/B pair at the resolving cap,
  third INDET at cap -> A30/B30 escalation @30M, STOP_AT_WIN=1.
- Per-key parallel structure (same closed lineage as the
  14756/11172/9450/6532/6419/3717/13811/34917/34885/34106/27514/29892
  kits): measure_one_18134.sh per key, parallel_slice_18134.sh launcher
  (maxpar=2 on a 2-core host), merge_raw_18134.sh deterministic merged-raw
  rebuild in published priority order. Resume-safe per-key raw + done
  markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the closed 14756 kit, sha-verified at staging and
  fail-closed in the drivers.
- build_verdict_18134.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately at
  the stop marker. No k18cal done markers are published into output/raw.

## Status

- **COMPLETE (0650z session; STOP_AT_WIN terminal at 2/60 measured, 0
  budget stop; STOP_FIRST_WIN 07:37:52Z, slice1 killed by the ~07:54Z env
  reset after the terminal, budget 3000s not exhausted).**
- k18cal START bracket PASS before measurement (ck0 e97116ac) and k18cal
  END bracket PASS after the env-reset recovery re-staging (07:58:26Z; all
  pins match the published calibration on both host instances).
- WIN child (STOP_AT_WIN terminal):
  - key 528417 (1153343854510870528:0, legal 88, published priority 67,
    dual-service also serving class 16635, first cold-start record - no
    published partner measurement): gate 4/4 fresh-cold passes result=1
    node-exact 7069371 @15M, third A/B pair-identical result=1
    8309071/4564156 at the 15M cap (no escalation needed). STOP_FIRST_WIN
    07:37:52Z; raws published immediately at the stop marker (ck1 ea79d7e0).
- Other measured key: 604726 (prio 58, dual also serving 19659, first
  cold-start record) - LOSS(2) two-impl @15M, gate 4/4 fresh-cold
  node-exact 2360948, third A/B pair-identical res=2
  2678110/1573857.
- **Env reset (~07:54Z, the kit-disappearing type, 5th of the night):
  the two pre-marker-launched workers (604094 prio 57, 605909) were in
  flight when the host reset and their partial, never-published
  observations (604094: 15M pp1..pp4 INDET + 30M b1/b2 result=2; 605909:
  15M pp1..pp4 INDET) were lost. Per the no-unpublished-result-trusted
  rule those observations are untrusted and discarded; both keys remain
  unmeasured (REMAINING list) and any later re-measure is fresh.**
- Recovery: kit + all published raws re-staged from main (26/26 git blob
  sha byte-exact), k18cal END bracket PASS on the new host instance.
- costchild-verdict-18134.csv: 2 rows, 0 gate-vs-third verdict mismatches,
  0 pair mismatches, deterministic rebuild (md5
  f93f203ab7a3c874b1d7ebcf670d220d stable across two runs; LF, byte-exact
  build_verdict output). audit-output.txt: 1 PASS plus one expected
  terminal signature (528417 WIN-gate-row / WIN-third-row = STOP_AT_WIN
  terminal, same pattern as the 13811/34917/6532/9450/11172/14756
  closures; resolved at the 15M third cap with no escalation flag).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
