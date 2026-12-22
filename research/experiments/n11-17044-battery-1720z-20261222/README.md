# n11 class-17044 battery (1720z, 2026-12-22): u61-band queue item viable_rank
129 = 17044@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane)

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
re-measurement under way), rank 128 = 17004 staked by the 1650z session
(in flight). **This kit is the from-scratch class-17044 battery
(viable_rank 129, groups_served 3)**, the next unclaimed class
needing a battery (claim 2026-12-22-1720z-17044-battery-claim.md).

Session-context disclosure (1720z): this session began immediately after
the 1620z session's restore of the second stale-tree clobber lineage
(bb302028c3 detected by the 1630z session; bf1854c933 removed the e37 kit
PROOF.md and 16246 closure evidence, restored by 1620z ck1-ck3 at
17:19:30-17:20:17Z). Before staking, this session checked the tip
(71efd5f568, 17:20:17Z) with the first list_commits sweep per the resume
protocol: no new stale-tree push detected. The staging source (the
published 17004 kit) was fetched fresh and sha256-verified 12/12 against
its published MANIFEST pins before sed.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 130..7230, legal mean
  105.6393 (min 90, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (22nd consecutive)**: the same filter
  (serves_classes CONTAINS the class token, CSV priority order, `s5_index
  key legal` lines) reproduces the published keys-8825.txt, keys-16831.txt
  and keys-17004.txt byte-exact (all three re-verified this session), and
  the class-17044 rows produce this kit's keys-17044.txt.
- **Full-registry cross-check (2,113-row combined registry = 1,927-row
  0900z published-verdict-rows.csv + 66-row 1450z addendum + 57-row 1500z
  addendum2 + 57-row 12213 closure verdict CSV + 4-row 16246 closure
  verdict CSV + 2-row 14568 closure verdict CSV; 2,011 unique kids)**: 0
  pre-measured keys among the 61 -- all 61 keys are first cold-starts
  under this lineage.
- **Dual-service 6 keys**: 1154047404513690624:549755813896 (serves
  17044 + 26782, priority 130), 1161928703861719040:65600 (serves
  17044 + 26776, priority 141), 1161928703862767616:64 (serves
  17044 + 25487, priority 142), 1161928704935460864:64 (serves
  17044 + 26060, priority 144), 1161929803373346816:64 (serves
  17044 + 26516, priority 145), 1163054603768561664:64 (serves
  15831 + 17044, priority 147) -- all six first cold-starts (0 registry
  rows, verified this session). Partner status per the published
  per-class-summary-r6-u61.csv: 26782 is a u61-band class (viable_rank
  132, citation-closable, adjudication pending, skipped by the queue);
  26776 (viable_rank 20, u56 band), 25487 (rank 19, u56), 26060
  (rank 45, u57), 26516 (rank 107, u60), 15831 (rank 41, u57) are
  earlier-band classes; their cross-band dual keys carry 0 rows in the
  2,113-row combined registry, consistent with this session's cross-check.
  No other 17044 key serves another class.

## Kit staging (machine sed from the published 17004 kit)

- Kit staged from the published 17004 kit (1650z) by machine sed
  (17004 -> 17044). Before sed, all 12 non-README/claim source files were
  sha256-verified against the published 17004 MANIFEST pins (12/12
  byte-exact, including engines jsreplay.js 845856175d3c...,
  third_impl.js 08ea958ff59c..., k18.csv ece228430fce...). The sed
  roundtrip (17044 -> 17004) reproduces all 6 derived scripts byte-exact
  (6/6), and two independent staging runs produced byte-exact identical
  kits (10/10 files).
- Staging note (inherited): the lineage's build_verdict script contains a
  literal U+FFFD byte artifact inside the 30M-escalation note string
  (display-only; pinned by the MANIFEST sha256), carried unchanged.
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions disclosed at closure).
- k18cal START bracket PASS at 17:25:42Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- audit_17044.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Closure (1720z, same session)

**COMPLETE: STOP_AT_WIN terminal 2/61, WIN child 556350 (adoption-pending
scratch; adjudication is the chain owner's alone).**

- Slice 1 (parallel_slice_17044.sh 200 2) launched keys 495295 (priority
  130) and 556350 (priority 141) at 17:28:16Z; the session's 295s tool
  timeout stopped the call mid-run (workers killed; per-key raws are
  resume-safe, no data loss). Completion runs (same engines/pins/
  invocation, disclosed in output/completion-console-1720z.txt):
  556350 finished 17:33:44Z (STOP_FIRST_WIN), 495295 finished 17:36:42Z
  as a disclosed post-stop in-flight completion (launched 17:28:16Z,
  before the stop marker).
- **WIN child 556350 = 1161928703861719040:65600 (dual-service: serves
  17044 + 26776)**: gate 4/4 fresh-cold node-exact 5,021,573 @15M
  (result=1), third A/B pair-identical 5,834,486 @15M
  (result=1, two-impl). Under ifadopted_r6 this is a projection input,
  not an adjudicated verdict.
- LOSS(2) 495295 = 1154047404513690624:549755813896 (dual-service:
  serves 17044 + 26782): gate 4/4 node-exact 9,513,026 @15M, third A/B
  pair-identical 11,622,139 @15M (two-impl).
- k18cal END bracket PASS 17:38:03Z (gate node-exact 2,794,769 both
  passes, third 3,206,199 ttOv=66,792 clean). Closure audit
  (audit_17044_closure.py, closure-time file outside the ck0 MANIFEST,
  8825/16246 convention; 2-run byte-exact): **34/34 PASS** (output/
  audit-17044-closure.txt). Verdict CSV output/costchild-verdict-17044.csv
  (2 rows, CRLF, 0 gate-vs-third mismatches). 59 keys unmeasured;
  **completeness is NOT claimed.**
- 11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed.

## Session log

research/log/2026-12-22-17044-battery-1720z.md (checkpoint/closure-time
updates).
Claim: research/claims/2026-12-22-1720z-17044-battery-claim.md.
