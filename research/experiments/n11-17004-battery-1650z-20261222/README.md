# n11 class-17004 battery (1650z, 2026-12-22): u61-band queue item viable_rank
128 = 17004@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane) - CLOSED (STOP_AT_WIN terminal 2/61 at 17:12:54Z, WIN child 561903)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an adjudicated
  verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u61 band scan (0900z kit, n11-next-bracket-r6-u61-bandscan-0900z-20261222)
extends the frozen r6 extraction to unknown_now <= 61: 138 classes, 29 new
at exactly 61. Queue consumption in published viable_rank order: ranks
110-124 as published (8825/6503 closed; 13547/3610/3822/4596/6860/6961/
9176/9378/9710/9809/12200 staked, in flight; 7486/9435 skipped as
citation-closable), rank 125 = 14568 (closed by the parallel 1550z
session's battery, STOP_AT_WIN terminal 2/61, WIN child 392668,
adoption-pending), rank 126 = 16246 **closed** (1550z session, STOP_AT_WIN
terminal 4/61, WIN children 547560/528105/547566), rank 127 = 16831 staked
by the 1550z session (in flight; env reset #9 disclosed ~16:48Z with
re-measurement under way). **This kit is the from-scratch class-17004
battery (viable_rank 128, groups_served 3)**, the next unclaimed class
needing a battery (claim 2026-12-22-1650z-17004-battery-claim.md).

Session-context disclosure (1650z): this session began during the restore
of the second stale-tree clobber (bb302028c3, XCC lane, 16:35:22Z, removed
the 1610z e37 kit + 16246/16831 closure files + claims + K2835/K2836 +
logs). Before staking, this session independently verified the parallel
1630z session's restore: e37 kit dir (25 root files + 24 outputs), 16246
and 16831 kit dirs (recursive), claims (e37/16246/14568), K2835/K2836
items, and session logs all blob-SHA or name+size byte-exact vs the
pre-clobber commit 0e2578329f; the single 16831-claim blob-SHA diff vs
pre-clobber is the managing session's legitimate env-reset-#9 addendum,
not a restore error. The staging source below is the restored, verified
16831 kit.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 131..7208, legal mean
  100.7049 (min 84, max 111), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (21st consecutive)**: the same filter
  (serves_classes CONTAINS the class token, CSV priority order, `s5_index
  key legal` lines) reproduces the published keys-8825.txt byte-exact and
  the published keys-16831.txt byte-exact (both re-verified this session),
  and the class-17004 rows produce this kit's keys-17004.txt.
- **Full-registry cross-check (2,113-row combined registry = 1,927-row
  0900z published-verdict-rows.csv + 66-row 1450z addendum + 57-row 1500z
  addendum2 + 57-row 12213 closure verdict CSV + 4-row 16246 closure
  verdict CSV + 2-row 14568 closure verdict CSV; 2,011 unique kids)**: 0
  pre-measured keys among the 61 -- all 61 keys are first cold-starts
  under this lineage.
- **Dual-service 5 keys**: 561868 (serves 17004 + 17180, priority 131),
  561903 (serves 17004 + 18134, priority 132), 561938 (serves 17004 +
  18958, priority 133), 561960 (serves 17004 + 19659, priority 134),
  556599 (serves 16635 + 17004, priority 135) -- all five first
  cold-starts (0 registry rows). Partner status: 17180 is a u61-band
  new@61 class (viable_rank 130, never staked); 18134 was closed 0650z
  (STOP_AT_WIN at WIN child 528417, its audit lists 561903 among the 58
  unmeasured remaining keys); 18958/19659/16635 are earlier-band kits
  whose cross-band dual keys are classified UNMEASURED in the 0900z
  citation audit (crossband-classification.csv), consistent with this
  session's registry cross-check. No other 17004 key serves another
  class.

## Kit staging (machine sed from the published 16831 kit)

- Kit staged from the published 16831 kit (1550z, restored post-clobber
  and MANIFEST-verified this session) by machine sed (16831 -> 17004).
  Before sed, all 12 non-README/claim source files were sha256-verified
  against the published 16831 MANIFEST pins (12/12 byte-exact, including
  engines jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...,
  k18.csv ece228430fce...). The sed roundtrip (17004 -> 16831) reproduces
  all 6 derived scripts byte-exact (6/6), and two independent staging
  runs produced byte-exact identical kits (10/10 files).
- Staging note (inherited): the lineage's build_verdict script contains a
  literal U+FFFD byte artifact inside the 30M-escalation note string
  (display-only; pinned by the MANIFEST sha256), carried unchanged.
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions disclosed at closure).
- k18cal START bracket PASS at 17:02:50Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- audit_17004.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-17004-battery-1650z.md (checkpoint/closure-time
updates).
Claim: research/claims/2026-12-22-1650z-17004-battery-claim.md.

## Closure (1650z, STOP_AT_WIN terminal 2/61)

- **Terminal**: STOP_FIRST_WIN 561903 at 17:12:54Z (priority 132, the
  second key in published priority order; the first key 561868 was
  already in flight when the stop marker landed and was run to
  completion as the disclosed in-flight completion, per the 16246
  convention).
- **WIN child 561903** (serves 17004 + 18134): gate 4/4 fresh-cold
  node-exact WIN(1) @15M (6,401,251 nodes, legal 98 = expected), third
  A/B pair-identical WIN(1) @15M (7,532,681 nodes). Adoption-pending
  scratch; the verdict is NOT consumed; adjudication is the chain
  owner's alone. Under the lane's STOP_AT_WIN convention a published WIN
  child closes every class it serves, so 17004 is closable and the dual
  partner 18134 (already closed 0650z) gains a second independent WIN
  witness; both are projection inputs under ifadopted_r6, not
  adjudicated verdicts.
- **LOSS 561868** (serves 17004 + 17180): gate pp1-pp4 all INDET(0)
  @15M full budget (15,000,000 nodes node-exact, 4/4), 30M battery
  b1-b4 all LOSS(2) node-exact (16,117,821), third A/B pair-identical
  LOSS(2) @30M (19,492,933), legal 96 = expected. capres=30000000.
- k18cal END bracket PASS at 17:28:01Z (manual run per the stop-at-win
  END-bypass lesson): gate pp1/pp2 node-exact `88,0,15000000,2,2794769`,
  third nodes 3,206,199 ttOverwrites=66792, clean.
- Determinism: verdict CSV 2-run byte-exact (md5
  27202be45005473b555ffd8aa3e3c0a9), merged raws 2-run byte-exact
  (raw-gate-passes c3c14182450cb0694d0736336121dbc0, raw-third
  35085da2c60e1160fdac39312ea40e36), audit 2-run byte-exact.
- Audit: 561868 PASS; 561903 flagged WIN-gate-row/WIN-third-row = the
  terminal signature (same audit-output shape as the published 18134
  closure, 0650z). 59 keys unmeasured (listed in audit-output.txt);
  **completeness is not claimed**.
- 11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed.
