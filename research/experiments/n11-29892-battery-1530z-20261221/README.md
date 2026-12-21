# n11-29892 battery (1530z session, 2026-12-21; takeover+closure 1725z) — class 29892@59 cost-child battery

Class 29892 (viable_rank 85 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `85,29892,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start (1530z); takeover resume + closure by the 1725z session
after the 1530z session went silent ~70 min.

## Keys

- input/keys-29892.txt: the 59 class-29892-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 18..4943),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  100.237 (min 82, max 108).
- Dual-service keys disclosed (2, both harmless): 890796 (also serves 33576,
  COMPLETE 0915z 2026-12-20) and 562452 (also serves 17103, COMPLETE
  2026-12-20, WIN-excluded). No partner battery is in flight.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_29892.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the 27514/4270/15151/
  21286 kits): measure_one_29892.sh per key, parallel_slice_29892.sh
  launcher (maxpar=2 on a 2-core host), merge_raw_29892.sh deterministic
  merged-raw rebuild in published priority order. Resume-safe per-key
  raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 27514 kit (closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- build_verdict_29892.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).

## Status

- **COMPLETE 59/59 (1725z takeover session; slice4 SLICE_END 19:13:58Z
  elapsed=2854s).** All 59 keys LOSS(2) two-impl @15M (gate 4/4 fresh-cold
  node-exact, third A/B pair-identical at the resolving cap, 0 WIN rows,
  0 legal mismatches, 0 battery/30M escalations, STOP_AT_WIN not fired).
  k18cal chain: START (1530z) + rr1/rr2 (1725z pre-slice) + rr3 (1725z
  post-env-reset recovery) + END (1725z closure) = 5 brackets, 10 gate rows
  all node-exact 2794769, 5 third rows all 3206199/1825665 ttOv 66792.
  Merged raws: 236 gate rows / 118 third rows. Verdict CSV 59 rows,
  0 gate-vs-third mismatches, builder deterministic (md5 022ba0c0e5fad162fb4f41b5a7bf0e3a, 2 runs).
- Session history: 1530z from-scratch start (24/59, ck1-ck9, slice1
  COMPLETE 16:12:28Z), silent ~70 min; 1725z takeover (claim
  2026-12-21-1725z-29892-resume-claim.md) with audit-first re-parse 24/24
  ALL PASS; slice3 17:31:32Z-18:21Z (43/59 published at ck4); env reset
  ~18:25Z lost the unpublished raws of 891350/891349 (re-measured
  deterministically in slice4, see ADDENDUM-envreset-1725z.md); slice4
  18:26:24Z-19:13:58Z completed the remaining 16 keys.
- Published during the 19:05:03Z main-tree-wipe incident window (see
  research/log/2026-12-21-main-tree-wipe-incident-1910z.md): ck1-ck7 and
  the ADDENDUM predate the wipe (restorable at 85aab98b11); the closure
  files were pushed after the wipe onto the reduced tree. raw-k18cal-gate
  -full.txt / raw-k18cal-third-full.txt carry the complete 5-bracket chain
  so the rr3/END rows survive the owner's tree restoration (which would
  otherwise revert raw-k18cal-gate.txt / raw-k18cal-third.txt to their
  85aab98b11 content).
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only (free-closure candidate under
  ifadopted_r6, same as 27514).
- 11x11 empty board: UNKNOWN (unchanged).
