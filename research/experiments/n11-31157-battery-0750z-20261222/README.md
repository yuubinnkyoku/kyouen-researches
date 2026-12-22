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

- COMPLETE (0750z session; STOP_AT_WIN terminal 8/60). Two slices: slice1
  08:13:08Z-08:35Z (5 keys) interrupted by env reset #6 at ~08:43Z (work
  tree lost, in-flight 907132/908550 lost with no published loss, fresh
  re-measured), slice1b resume 08:50:15Z-09:28:58Z done=8/60 elapsed=2323s
  after full kit + raws reconstruction from commit patches (kit 13/13
  sha256-MANIFEST verified, raws 27 files, k18cal RR bracket PASS,
  rck0 f958ffda).
- WIN child: 907132 (prio 28, single-service, first cold-start, legal 94)
  = WIN(1) two-impl via 30M battery: 15M gate 4/4 INDET (runlimit), 30M
  battery b1-b4 node-exact 16458712 res=1, third A/B pair-identical
  WIN(1) 19612104/10061232 @30M. STOP_FIRST_WIN 09:21:44Z (rck1 6aea0381).
  NEW WIN discovery; adoption-pending scratch, not an adjudicated verdict.
- LOSS children (7, all two-impl): 916088 (gate 2811035, third 3208134/
  1837641 @15M), 896882 (4286500, 4988663/2711521 @15M), 904096 (4811761,
  5652394/2967986 @15M), 905632 (7897128, 9377850/4737125 @15M), 916578
  (heavy legal 100: gate 13848101 @15M, third INDET at 15M cap escalated
  A30/B30 @30M pair-identical 16465117/8143598), 908550 (15M 4/4 INDET,
  30M battery 18401316, third 22270918/11109786 @30M), 858412 (11262078,
  13391307/6740796 @15M). Both dual-service keys (916088 also serves
  31542, 896882 also serves 30409) are first cold-start records.
- Closure pipeline: k18cal START PASS 08:12:41Z, RR PASS 08:50:03Z, END
  PASS 09:30:37Z (all brackets node-exact on the pins); merge_raw 40 gate
  rows / 18 third rows; build_verdict 8 rows, 0 mismatch, md5
  965f3d75a5134e5f380dc7de0783f4c0 stable across 2 runs (LF), NOTE
  916578 third-INDET-at-gate-cap-escalated-30M; audit 6 PASS + 2 expected
  signatures (916578 third-result-vs-gate escalation signature, same
  pattern as the 9450 closure's 199224; 907132 WIN-gate-row/WIN-third-row
  terminal signature), REMAINING 52 keys.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
