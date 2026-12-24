# claim (1117z): class-7869 battery from-scratch stake (u62 band rank 149, the ninth u62-band queue item) — STAKED

- Session context: 1117z long-lane instance. Self-label 1117z. This
  session first rebuilt the orphaned-looking 7710 kit from main, then
  detected the 1041z host's active reset-recovery publication
  (6399b2d05e, 11:18:49Z, runner r2 resumed 11:17:12Z) at the
  pre-launch re-check and **yielded 7710 per the first-claim
  precedent** (yield log b1e509d157, section 7 of the 7710 log; no
  duplicate runner launched, no 7710 raws pushed). This 7869 stake
  is the next unclaimed u62-band queue item.
- Pre-push re-checks (11:26-11:33Z): claims listing has no 7869
  entry; search_code 0 matches for 7869 in claims paths, for
  7869-battery and for n11-7869 anywhere; the experiment directory
  n11-7869-battery-1117z-20261223 did not exist. Ranks 139-148 are
  all claimed/closed (3984 closed; 4508 2115z; 4933 parallel host;
  6126 0907z; 6536 0100z; 6538 1045z; 6653 1050z takeover; 7118
  0900z sibling; 7626 0510z; 7710 1041z host). Rank 149 = 7869@62
  (groups_served 3) is the next unclaimed item.
- 62 keys machine-extracted from the published u62 children CSV
  (git blob 121584c039ce...; fetched full, 663,972 B / 12,083
  data lines). The extraction filter (rows whose serves_classes
  contains the class, in published priority order, output
  "s5_index key legal") re-reproduces keys-6538 (52a4f9b4a11e...),
  keys-6653 (c681e71acabc...) and keys-7710 (b9fe62aa9d4e...)
  byte-exact against the same CSV on this host ->
  **keys-7869.txt is the 23rd consecutive extraction**: 62 keys,
  legal mean 103.919 (min 82, max 113), 0 dup kid, 0 dup key,
  0 winchild, sha256 4ea2e2bd304a... (pinned in MANIFEST-sha256).
- Serves-classes closure: **{7869, 6397, 13397, 10738, 4763,
  9355}**; 5 dual-service keys, one per partner class: 221617
  (6397), 250554 (13397), 272842 (10738), 179260 (4763), 284132
  (9355).
- Registry cross-check: addendum-7 post-state rebuilt on this
  host from the published 9 chain files + the addendum-7 delta
  (published-verdict-rows.csv + addendum new-verdict-rows
  1450z/1500z/1650z/1720z/1750z-b/1720z-add5/2020z-add6/addendum7 +
  costchild-verdict-16246.csv) = **2,182 pair-unique rows / 2,132
  unique kids / 101 WIN rows, 0 verdict conflicts — all matching
  the published post-state pins**. Intersection with the 62 keys:
  **3 registry pre-measured keys, all dual-service, all LOSS(2)
  adoption-pending: 179260 (kit_class 4763, n11-4763-battery-
  0920z-20261219, gate 4/4 node-exact 9,976,278 result=2 @15M,
  third A/B pair-identical 11,831,146), 250554 (kit_class 13397,
  n11-13397-battery-0150z-20261220, gate 4/4 node-exact 4,998,391,
  third 5,817,369), 272842 (kit_class 10738, n11-10738-battery-
  0615z-20261221, gate 4/4 node-exact 7,129,716, third 8,285,433)**.
  0 WIN rows among the 62 -> **7869 is not citation-closable**; a
  from-scratch battery is required. Post-check: the addendum-8
  delta published at 11:32:04Z (6653 closure, 62 rows all LOSS(2))
  has **0 intersection with the 62 keys** (machine-checked against
  keys-6653.txt), so the addendum-7 post-state rebuild plus the
  in-flight sweep covers all pre-measured keys.
- In-flight raws-derived pre-measured keys (serves-driven sweep at
  11:28-11:30Z over the partner batteries: 6397 battery 2325z 46
  done / 13397 battery 0150z 57 done / 10738 battery 0615z 59 done /
  4763 battery 0920z 33 done; no 9355 battery exists): **1 additional
  key, 221617** (dual 7869+6397, LOSS(2) @15M, per-key raws in the
  6397 kit: gate 4/4 node-exact 3,561,413 result=2, third A/B
  pair-identical 4,096,142, legal 96). Total pre-measured = 4.
  Their per-key raws (done/gate/legal/third; the 3 registry keys'
  gate 16 lines + third 2 lines extracted from the source kits'
  merged raw-gate-passes.txt / raw-third.txt by row-head prefix,
  format identical to the per-key convention; 221617 copied from
  the 6397 kit's per-key files) are copied into this kit
  byte-exact. Cache-reuse convention: pre-measured keys are NOT
  re-measured; **58 first cold-starts**.
- Dual-closure note: the 4 pre-measured dual-service keys are all
  LOSS(2) (adoption-pending), so no dual-closure WIN opportunity
  remains via them; **a WIN on 284132 (partner 9355, first
  cold-start) would close a second class** (dual-closure WIN
  pattern).
- Kit staging (disclosed sed lineage): 8 scripts staged from the
  published 7710 kit (1041z) by machine sed (7710 -> 7869) with
  inverse roundtrip byte-exact **8/8** and 0 natural 7869 tokens
  in the source scripts (the done counter already reads /62).
  **audit_7869.py carries the fixed-audit lineage** (fixed
  audit_6126.py -> audit_6538.py -> audit_7710.py -> audit_7869.py
  by sed; inverse roundtrip byte-exact) — fourth u62-band stake
  with the fixed audit from stake time. Engines sha-pinned
  byte-exact (jsreplay 845856175d3c..., third_impl 08ea958ff59c...,
  k18.csv ece228430fce...). Protocol unchanged: gate 4 fresh-cold
  @15M, 4/4 INDET -> 30M battery, third A/B at the resolving cap,
  A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS **11:32:29Z** (local, fail-closed
  engine sha pins): gate pp1/pp2 both node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third nodes 3,206,199
  ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
  memoPower=22. Fifth independent host reproduction of the bracket.
- Fixed audit on the 4 pre-measured done keys at stake time:
  **4/4 PASS 0 FAIL** (221617 nodes 3,561,413; 250554 nodes
  4,998,391; 272842 nodes 7,129,716; 179260 nodes 9,976,278; all
  capres=15000000 res15=2 result=2).
- Runner: parallel_slice_7869.sh, maxpar 2 (host has 2 cores),
  STOP_AT_WIN, done-marker skip for the 4 pre-measured keys.
  Per-key raws publish as keys complete; pre-push per-key
  done-marker re-fetch before every publish.
- Epistemic state: **11x11 empty board UNKNOWN** (unchanged).
  **Verdicts are NOT consumed.** All rows (including the 4 reused
  rows) are adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's alone. A WIN child found here is a projection
  input under ifadopted_r6, not an adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Closure (0235z) - CLOSED

- Orphan closure takeover after the 2334z session end (last publish
  ck43 01:37:02Z, no recovery note after the ~01:47Z reset). Kit
  rebuilt from main, 201 files blob sha1 byte-exact.
- k18cal END PASS 03:06:59Z (all pins matched); merge_raw 252 gate /
  128 third rows; costchild-verdict-7869.csv 62 rows 0 mismatches;
  fixed audit 62/62 PASS 0 FAIL.
- Complete 62/62 sweep, 0 WIN children: all 62 costchild verdicts
  LOSS(2) adoption-pending (284139: gate @30M, third @60M
  supplementary). No WIN witness for class 7869; adjudication
  remains the chain owner's alone. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch.
