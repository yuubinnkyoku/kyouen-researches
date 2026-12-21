# n11-33301 battery (1915z session, 2026-12-21) — class 33301@59 cost-child battery

Class 33301 (viable_rank 90 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `90,33301,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-1915z-33301-battery-claim.md).

## Context: main tree wipe incident (19:05:03Z)

This kit was staged and is published during the main-tree wipe incident
documented by the fast lane 1910z session
(research/log/2026-12-21-main-tree-wipe-incident-1910z.md, commit dc9e67c6):
at 19:05:03Z commit a55f337c replaced the whole main tree with a stale
~2026-12-05 checkout. Git history is intact; the last full tree is 85aab98b
(19:04:42Z). Post-wipe commits (including this kit) sit on the wiped tree but
are preserved in git history; the owner can restore per the incident log's
procedure. Observed in this session: post-wipe commits by the wipe lane are
empty (no further tree changes) and post-wipe pushes by other lanes survive
(verified empirically at 19:13Z for dc9e67c6 and 459075b0). All source files
for this kit (worklist CSV, 32198 kit lineage) were fetched by commit SHA
from the intact history, not from the wiped tip tree.

## Keys

- input/keys-33301.txt: the 59 class-33301-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 12..4938),
  extracted in priority order with the s5_index as key id. The extraction
  procedure was validated byte-exact against the published input/keys-32198.txt
  of the 1845z kit (cmp EXACT_MATCH) before applying it to class 33301.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  101.0339 (min 88, max 108).
- Dual-service keys disclosed (2): 946799 (also serves 33576, COMPLETE 0915z
  2026-12-20) and 562639 (also serves 17103, COMPLETE 2026-12-20). Per the
  29892 dual-service convention both are re-measured in this battery so the
  class-33301 raw set stays self-contained; no partner class is in flight.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_33301.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
  START PASS at 19:16:36Z (both pins node-exact).
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (same closed lineage as the 27514/29892/30208/
  30599/32198/32595 kits): measure_one_33301.sh per key,
  parallel_slice_33301.sh launcher (maxpar=2 on a 2-core host),
  merge_raw_33301.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 32198 kit (30599/29892/27514 closed
  lineage), sha-verified at staging and fail-closed in the drivers.
- build_verdict_33301.py includes the disclosed 60M supplementary-escalation
  rule from the 3502 closure (consumes an A60/B60 pair only when the 30M
  pair is INDET; third_cap=60000000).
- Publication policy (env-reset lessons): publish per-key raws at every key
  completion / small batch, and publish a WIN child's raws immediately at the
  stop marker before any supplementary measurement.

## Status

- **IN PROGRESS (1915z session; k18cal START PASS 19:16:36Z, measurement
  launched from priority 12 = 946799).**
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
