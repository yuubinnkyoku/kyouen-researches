# n11-28003 battery (1035z session, 2026-12-21) — class 28003@59 cost-child battery

Class 28003 (viable_rank 84 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `84,28003,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-1035z-28003-battery-claim.md).

## Keys

- input/keys-28003.txt: the 59 class-28003-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 17..5014),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  100.508 (min 90, max 108).
- Dual-service keys disclosed (1, harmless): 855502 (also serves 29046).
  The partner class 29046's battery dates to 2026-12-19 (0130z claim) and no
  claim or kit touching it exists on 2026-12-20/21 (machine-checked by repo
  claims listing at staging time), so no partner battery is in flight and no
  cross-checks are needed.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_28003.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the 4270/15151/21286/
  27514 kits): measure_one_28003.sh per key, parallel_slice_28003.sh
  launcher (maxpar=2 on a 2-core host), merge_raw_28003.sh deterministic
  merged-raw rebuild in published priority order. Resume-safe per-key raw +
  done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 27514 kit (0815z, closed lineage;
  sha-verified at staging: both pins match), sha-verified again at staging
  and fail-closed in the drivers.
- build_verdict_28003.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at
  the stop marker before any supplementary measurement.

## Status

- **COMPLETE (59/59; battery finished 18:05:36Z at ck22 35a8246f, closure
  published by the 1705z session ~18:35Z).**
- All 59 keys measured LOSS(2) two-impl at the 15M resolving cap: gate 4/4
  fresh-cold node-exact passes, third A/B pair-identical clean at the same
  cap, 0 WIN rows, 0 escalations (no 30M battery, no A30/B30, no A60/B60),
  0 legal mismatches (derived == expected on all 59 keys).
- Session chain: 1035z (20/59; dual-driver near-miss and env-reset addenda
  disclosed in the claim), 1400z takeover (34/59 cumulative; env-reset
  addendum), 1705z takeover (remaining 7 keys; env reset ~17:45Z disclosed,
  830412/855570 re-measured post-reset with all replay pin fields
  node-exact identical to the lost pre-reset runs: cross-reset
  determinism).
- Closure artifacts (this push): deterministic merged-raw rebuild
  (raw-gate-passes.txt 236 gate rows / raw-third.txt 118 third rows in
  published priority order); builder-deterministic verdict CSV
  output/costchild-verdict-28003.csv (59 rows, 0 gate==third mismatches,
  0 pair mismatches, md5 d24b63feec4f6b752270db9b94a67395 over 2 runs);
  final audit 59/59 ALL PASS with scripts/audit_28003.py (independent
  re-parse of the per-key raws; gate node sum 1,115,327,084 over 4x59
  passes, of which the 52 pre-takeover keys sum 989,458,900 exactly as
  published in the ck19 audit; the 7 takeover keys add 125,868,184);
  k18cal END bracket chain 12 gate rows (rr1..rr8, rc3, rc4, er1, er2)
  node-exact 2,794,769 and 7 third rows (third x2, thirdRR2, thirdRC3,
  thirdRR5, thirdRR7, thirdER1) node-exact 3,206,199/1,825,665
  ttOverwrites=66,792.
- MANIFEST-sha256 regenerated over the full kit. input/gate-*.csv now
  covers all 59 keys: 20 published at staging, 5 staged from the 1705z
  re-measurement, 34 regenerated deterministically from keys-28003.txt
  with the driver printf format `kid,res,5,lo,hi,legal,0,0,0,0,0`.
  scripts/audit_28003.py added (closure audit, independent of the
  builder).
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged). No verdict on the empty board
  follows from this battery.
