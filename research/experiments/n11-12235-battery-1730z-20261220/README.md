# n11-12235 battery (1730z, 2026-12-20) — class 12235@59 cost-child battery

Class 12235 (viable_rank 69 under ifadopted_r6, u59 band, groups_served 4;
per-class-summary row `69,12235,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-20-1730z-12235-battery-claim.md).

## Keys

- input/keys-12235.txt: the 59 class-12235-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 2..4866),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging: 59 keys, 0 duplicate key ids, 0 duplicate keys,
  0 1500z winchild keys, 0 keys serving the in-flight 22150 battery.
  Mean legal 103.73 (min 93, max 111).
- Dual-service keys (4): 168159 (6518+12235, partner in-flight 1600z re-run),
  273896 (9478+12235, partner in-flight 1650z battery, ck1 already published
  this key LOSS(2) two-impl @15M), 224783 (6547+12235, partner u56 battery
  COMPLETE), 116048 (3392+12235, partner u57 battery COMPLETE all-LOSS).
  All four are measured here as independent re-measurement cross-checks
  (deterministic engines; append-only separate kit, disturbs nothing).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (scripts/k18cal_12235.sh).
  Pins: gate `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Per key: legal probe (third cap=1), gate 4 fresh-cold passes @15M
  (node-exact on replay fields), 4/4 INDET -> 30M battery (b1..b4), third
  A/B pair at the resolving cap, third INDET at cap -> A30/B30 escalation
  @30M, STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Per-key parallel structure (22150 kit pattern): measure_one_12235.sh per
  key, parallel_slice_12235.sh launcher (maxpar=2, host 2 cores),
  merge_raw_12235.sh deterministic merged-raw rebuild in published priority
  order. Resume-safe per-key raw + done markers.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df)
  and third_impl.js (sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998),
  staged byte-exact from the published 33072 kit (1355z, closed lineage),
  sha-verified at staging and fail-closed in the drivers.
- Publication policy (env-reset lesson, strengthened per the 6518 incident):
  publish per-key raws at every key completion / small batch, not only at
  closure.

## Status

- IN PROGRESS (1730z session). k18cal START PASS at 17:31:33Z
  (output/raw/raw-k18cal-gate.txt 2 passes node-exact, pin match;
  output/raw/raw-k18cal-third.txt pin match ttOverwrites=66792).
- ck1 (17:52Z): 6/59 keys done (168159, 273896, 224783, 116048, 349754,
  395501); ck2 (18:04Z): +397237/398807/400396/401803 = 10/59.
  **Env-reset incident ~18:28Z** (third in the lane today; disclosed in the
  claim addendum): the local post-ck2 raws were lost; re-run started
  18:36:11Z from the published kit (66/66 MANIFEST entries sha-verified at
  re-staging; 384805 gate pp1/pp2 recovered byte-identical from the
  published merged raws, 22150-takeover precedent).
  ck3 (19:10Z): +384805/387180/389454/391524/393614/370918/374023/376747/
  382273/54372/379666 = 21/59, all LOSS(2) two-impl @15M (gate 4/4
  fresh-cold node-exact, third A/B pair-identical, 0 INDET escalation,
  0 legal mismatch, 0 WIN). The env-reset loss window is fully
  re-established by the deterministic re-run (384805 pp1/pp2 node-exact
  vs the recovered published rows).
  Dual-key cross-checks node-exact vs published rows: 273896 gate
  5,516,949 / third 6,494,553|3,435,696 (9478 ck1), 168159 gate 4,765,978
  consistent with the 6518 session-recorded LOSS(2) @15M, 224783 gate
  3,849,523 / third 4,486,143 (6547 kit verdict CSV), 116048 gate 4,529,857
  / third 5,241,243 (3392 kit verdict CSV).
  ck2 MANIFEST stale entries (6 in-flight files listed but not pushed)
  repaired at ck3: the MANIFEST is regenerated from the actual kit files
  (done keys only) and no longer lists unpublished files.
- **Takeover (2110z session)**: the 1730z session went silent after ck3
  (~2.1h); resume claim
  research/claims/2026-12-20-2110z-12235-resume-claim.md (audit-first
  re-parse of the 21 published keys all PASS; k18cal RESUME bracket
  node-exact on the takeover host). In-flight partial keys recovered from
  the published merged raw: 353088 pp1-pp3 (node 5,111,370) and 356875
  pp1-pp2 (node 3,382,036), byte-identical split-back; fresh passes
  appended node-consistently (cross-session determinism confirmed).
  ck4 (21:3xZ): +353088/356875/360806/364204 = 25/59, all LOSS(2)
  two-impl @15M (gate 4/4 node-exact, third A/B pair-identical, 0 INDET
  escalation, 0 legal mismatch, 0 WIN). Stale README entry in
  MANIFEST-sha256 repaired: MANIFEST regenerated from the actual kit
  files at this checkpoint.
  ck5 (21:5xZ): +367688/414335/414345/414353/414358/413785/413955 =
  32/59, all LOSS(2) two-impl @15M (gate 4/4 node-exact, third A/B
  pair-identical, 0 INDET escalation, 0 legal mismatch, 0 WIN).
  **Env-reset ~22:05Z (2110z session; disclosed in the claim addendum)**:
  4 post-ck5 done keys (414103/414206/414280/324816) + 2 in-flight lost
  locally; 414103/414206 pp1 recovered from the ck5 merged raw; re-run
  from the published kit started 22:13:17Z. The re-measured keys
  reproduced the pre-reset values node-exactly (414103 8,780,174 /
  414206 6,450,393 vs the recovered pp1 rows; cross-reset determinism).
  ck6 (22:3xZ): +414103/414206/414280/324816/332984/412246 = 38/59,
  all LOSS(2) two-impl @15M (gate 4/4 node-exact, third A/B
  pair-identical, 0 INDET escalation, 0 legal mismatch, 0 WIN).
  ck7 (22:5xZ): +412664/413022/413328/413586/860/337952 = 44/59,
  all LOSS(2) two-impl @15M (gate 4/4 node-exact, third A/B
  pair-identical, 0 INDET escalation, 0 legal mismatch, 0 WIN).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only.
- 11x11 empty board: UNKNOWN (unchanged).
