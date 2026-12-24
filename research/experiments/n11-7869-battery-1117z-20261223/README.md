# n11 class-7869 battery (1117z, 2026-12-23): u62-band queue item viable_rank
149 = 7869@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — STAKED

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u62 band (0900z bandscan kit, band-scan-u62) has 211 classes (73 new
at exactly 62, all groups_served 3), 12,082 distinct keys, queue in
published viable_rank order. Ranks 139-148 are all claimed or closed at
the 11:26Z re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989, adoption-pending projection); 140 =
4508 (2115z, 8 done, last publish 22:09Z 12/22); 141 = 4933 (parallel
host, 18 done); 142 = 6126 (0907z host); 143 = 6536 (0100z, 36 done at
ck21 11:10:39Z); 144 = 6538 (1045z host, 3 done at ck2 11:01:46Z);
145 = 6653 (1050z takeover session, 61 done at ck60 11:21:30Z); 146 =
7118 (0900z sibling, 19 done); 147 = 7626 (0510z, 19 done); 148 = 7710
(1041z host, 2 done at ck1, runner r2 active after the 11:18:49Z
reset-recovery publication). **This kit is the from-scratch class-7869
battery (viable_rank 149, groups_served 3), the ninth u62-band queue
item** (claim 2026-12-23-1117z-7869-battery-claim.md).

Session-context disclosure (1117z): this session first rebuilt the 7710
kit from main and ran a local k18cal START bracket, then detected the
1041z host's active runner r2 publication (6399b2d05e, 11:18:49Z) at
the pre-launch re-check and yielded 7710 per the first-claim precedent
(yield log b1e509d157; no duplicate runner launched, no 7710 raws
pushed; the local duplicate k18cal bracket discarded unpublished). The
env-reset disclosure for the 1041z host is recorded there. This 7869
stake is the next unclaimed queue item. No 7869 claim or experiment
directory existed at the pre-push re-check (search_code 0 matches for
7869 in claims paths, for 7869-battery and for n11-7869 anywhere;
claims listing re-checked).

The 4 citation-closable u62 classes (12253 rank 166 / 26779 rank 193 /
29201 rank 195 / 31765 rank 203) sit behind 7869 in the published
viable_rank order and remain adjudication-pending.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 data lines); the extraction filter (rows whose
  serves_classes contains the class, in published priority order,
  output s5_index key legal) re-reproduces keys-6538, keys-6653 and
  keys-7710 byte-exact against the same CSV on this host (sha256
  52a4f9b4a11e... / c681e71acabc... / b9fe62aa9d4e... all matching
  the published pins) — keys-7869.txt is the **23rd consecutive
  extraction**. legal mean 103.919 (min 82, max 113), 0 dup s5_index,
  0 dup key, 0 winchild keys. sha256 4ea2e2bd304aa84f7f3ac36b800c4f2f5
  54c040c2498c1a6389dfaede2b2ddb22 (pinned in MANIFEST-sha256).
- **Serves-classes closure: {7869, 6397, 13397, 10738, 4763, 9355}**
  (serves-driven pre-stake sweep, per the 0100z part-2 lesson):
  5 dual-service keys, one per partner class.
- Registry cross-check (addendum-7 post-state rebuilt on this host
  from the published 9 chain files — published-verdict-rows.csv +
  addendum outputs 1450z/1500z/1650z/1720z/1750z-b/1720z-add5/2020z-
  add6/addendum7 + costchild-verdict-16246.csv — = **2,182 pair-unique
  rows / 2,132 unique kids / 101 WIN rows, 0 verdict conflicts, all
  matching the published post-state pins**): **3 registry
  pre-measured keys, all dual-service, all LOSS(2) adoption-pending
  — 179260 (4763, n11-4763-battery-0920z-20261219: gate 4/4
  node-exact 9,976,278 result=2 @15M, third A/B pair-identical
  11,831,146), 250554 (13397, n11-13397-battery-0150z-20261220:
  gate 4/4 node-exact 4,998,391, third 5,817,369), 272842 (10738,
  n11-10738-battery-0615z-20261221: gate 4/4 node-exact 7,129,716,
  third 8,285,433)**. 0 WIN rows among the 62 -> **7869 is not
  citation-closable**; a from-scratch battery is required.
- In-flight raws-derived pre-measured keys (serves-driven sweep:
  6397 battery 2325z 46 done / 13397 battery 0150z 57 done / 10738
  battery 0615z 59 done / 4763 battery 0920z 33 done; no batteries
  for 9355): **1 additional key — 221617 (dual 7869+6397, LOSS(2)
  @15M, 6397 kit per-key raws: gate 4/4 node-exact 3,561,413
  result=2, third A/B pair-identical 4,096,142, legal 96).** Total
  pre-measured = 4. Their per-key raws (done/gate/legal/third; the 3
  registry keys extracted from the source kits' merged raw files by
  row-head prefix — gate 16 lines, third 2 lines, format identical
  to the per-key convention; 221617 copied from the 6397 kit's
  per-key files) are copied into this kit byte-exact and verified
  against the registry row_raw values (gate nodes and third nodes
  exact matches). Cache-reuse convention: pre-measured keys are NOT
  re-measured; **58 first cold-starts**.
- Dual-service 5 keys: 221617 (partner 6397), 250554 (partner
  13397), 272842 (partner 10738), 179260 (partner 4763), 284132
  (partner 9355). The 4 pre-measured dual keys are all LOSS(2)
  (adoption-pending), so no dual-closure WIN opportunity remains via
  them; **a WIN on 284132 (first cold-start) would close a second
  class (dual-closure WIN pattern)**.

## Kit staging (disclosed sed lineage)

- 8 scripts staged from the published 7710 kit (1041z) by machine
  sed (7710 -> 7869) with **0 non-sed tokens** (the done counter
  already reads /62; 0 natural 7869 tokens in the source scripts);
  the inverse transform (7869 -> 7710) reproduces the published 7710
  scripts byte-exact **8/8**.
- **audit_7869.py carries the fixed-audit lineage** (published fixed
  audit_6126.py, 0057z closure-side third-escalation fix ->
  audit_6538.py -> audit_7710.py -> audit_7869.py by sed; inverse
  roundtrip byte-exact) — fourth u62-band stake with the fixed audit
  from stake time.
- Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 11:32:29Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Fifth independent host reproduction of the bracket
(0247z, 1045z, 1041z stake, 1041z rebuild, this host). Host: 2 cores,
gate pass ~13-15 s @15M (host-local wall_s field; node counts
deterministic).

## Fixed audit at stake time

4/4 PASS 0 FAIL on the pre-measured done set (221617 nodes 3,561,413;
250554 nodes 4,998,391; 272842 nodes 7,129,716; 179260 nodes
9,976,278; all capres=15000000 res15=2 result=2).

## Kit

research/experiments/n11-7869-battery-1117z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).

## Closure (0235z, orphan closure takeover) - CLOSED

- The 2334z host went silent after ck43 (62/62 complete raws,
  01:37:02Z) with the closure un-started; this session rebuilt the
  kit from main (201 files git-blob sha1 byte-exact), re-ran the
  closure pipeline and closed the battery.
- k18cal END PASS 03:06:59Z (gate 2,794,769 node-exact, third
  3,206,199 / ttOv 66,792, all pins matched); merge_raw full rebuild
  252 gate / 128 third rows; costchild-verdict-7869.csv 62 rows 0
  mismatches (NOTE 284139 third-INDET-at-30M-escalated-60M-supp);
  fixed audit 62/62 PASS 0 FAIL.
- **Battery CLOSED: complete 62/62 sweep, 0 WIN children.** All 62
  costchild verdicts LOSS(2) adoption-pending; no WIN witness for
  class 7869 in its full key set (second full-completion closure in
  the u62 band after 6653). Verdicts NOT consumed; adjudication is
  the chain owner's alone.
- 11x11 empty board UNKNOWN (unchanged).
