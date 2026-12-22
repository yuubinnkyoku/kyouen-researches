# n11 class-23763 battery (1750z, 2026-12-22): u61-band queue item viable_rank
131 = 23763@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane) - CLOSED (STOP_AT_WIN terminal 9/61 at 18:22:04Z, WIN child 753380)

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
citation-closable), rank 125 = 14568 (closed by the 1550z session,
STOP_AT_WIN terminal 2/61, WIN child 392668, adoption-pending), rank
126 = 16246 closed (1550z, STOP_AT_WIN terminal 4/61, WIN children
547560/528105/547566), rank 127 = 16831 staked by the 1550z session
(in flight; 4 keys measured all LOSS(2), incorporated read-only by the
1650z registry addendum-3), rank 128 = 17004 closed (1650z session,
STOP_AT_WIN terminal 2/61, WIN child 561903), rank 129 = 17044 closed
(1720z session, STOP_AT_WIN terminal 2/61, WIN child 556350,
dual-service 17044 + 26776, adoption-pending), rank 130 = 17180 staked
by the 1650z session (in flight; 1 pre-measured dual key 561868 LOSS(2)
via the 17004 battery), rank 132 = 26782 skipped as citation-closable
(adjudication pending). **This kit is the from-scratch class-23763
battery (viable_rank 131, groups_served 3)**, the next unclaimed class
needing a battery (claim 2026-12-22-1750z-23763-battery-claim.md).

Session-context disclosure (1750z): this session's first list_commits
sweep (tip 8b4f76bd66, 17:32:02Z at check time) found no new stale-tree
push (no clobber #4; the bf1854c933 lineage remains restored and audited
per the 1620z/1700z sessions). Observed and disclosed: two parallel
sessions both published a "registry addendum-3" kit (1650z at 17:39:12Z
incorporating the 16246/14568/17004 closure CSVs + 16831 in-flight raws;
1720z at 17:44:16Z incorporating the 17044 closure verdict CSV) -- the
addendum numbering overlaps but the kit directories are distinct and
no file conflicts; both are read-only incorporations. The staging source
below (the published 17004 kit) was fetched fresh and sha256-verified
12/12 against its published MANIFEST pins before sed.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 136..7216, legal mean
  101.8361 (min 82, max 111), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter re-verified this session** (continuing the
  streak counted 23rd/24th by the 17180 stake): the same filter
  (serves_classes CONTAINS the class token, CSV priority order,
  `s5_index key legal` lines) reproduces the published keys-17004.txt
  and keys-17044.txt byte-exact (both re-verified this session against
  the sha256-pinned children CSV), and the class-23763 rows produce
  this kit's keys-23763.txt.
- **Full-registry cross-check (combined registry union, 2,019 unique
  kids = 1,927-row 0900z published-verdict-rows.csv + 66-row 1450z
  addendum + 57-row 1500z addendum2 + 12213/16246/14568/17004/17044
  closure verdict CSVs + the 1650z/1720z addendum-3 outputs including
  the 16831 in-flight raws)**: **2 pre-measured keys** among the 61 --
  716705 (LOSS(2) two-impl @15M, gate 5,261,667 / third 6,086,268,
  measured by the 22150 battery kit n11-22150-battery-1310z-20261220)
  and 739699 (LOSS(2) two-impl @15M, gate 2,830,771 / third 3,187,004,
  measured by the 22886 battery kit n11-22886-battery-0300z-20261220).
  The other 59 keys are first cold-starts under this lineage. Per the
  9809 precedent the 2 pre-measured dual keys are re-measured fresh
  first (cross-host node-exact reproduction expected against the
  published rows), then the battery continues down the priority order.
- **Dual-service 5 keys** (the first five priorities of this class):
  684015 (serves 21286 + 23763, priority 136, first cold-start),
  716705 (serves 22150 + 23763, priority 137, pre-measured LOSS(2)),
  739699 (serves 22886 + 23763, priority 138, pre-measured LOSS(2)),
  753380 (serves 23426 + 23763, priority 139, first cold-start),
  549345 (serves 16310 + 23763, priority 140, first cold-start).
  Partner status per the published per-class-summary-r6-u61.csv:
  23426 (viable_rank 13), 16310 (rank 42), 22886 (rank 44), 22150
  (rank 65), 21286 (rank 82) are earlier-band classes with published
  batteries; no partner carries a WIN row for these dual keys in the
  combined registry, so 23763 is not citation-closable and needs this
  battery. No other 23763 key serves another class.

## Kit staging (machine sed from the published 17004 kit)

- Kit staged from the published 17004 kit (1650z) by machine sed
  (17004 -> 23763). Before sed, all 12 non-README/claim source files
  were sha256-verified against the published 17004 MANIFEST pins
  (12/12 byte-exact, including engines jsreplay.js 845856175d3c...,
  third_impl.js 08ea958ff59c..., k18.csv ece228430fce...). The sed
  roundtrip (23763 -> 17004) reproduces all 6 derived scripts
  byte-exact (6/6), and two independent staging runs produced
  byte-exact identical kits (10/10 files).
- Staging note (inherited): the lineage's build_verdict script contains
  a literal U+FFFD byte artifact inside the 30M-escalation note string
  (display-only; pinned by the MANIFEST sha256), carried unchanged.
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions disclosed at closure).
- k18cal START bracket PASS at 17:46:23Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- audit_23763.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Closure (1750z, same session)

**COMPLETE: STOP_AT_WIN terminal 9/61, WIN child 753380 (adoption-pending
scratch; adjudication is the chain owner's alone).**

- Battery slices (parallel_slice_23763.sh, maxpar 2, 240s budgets,
  resume-safe across 295s tool-timeout stops) measured 9 keys in
  published priority order: 684015 (p136, LOSS(2)), 716705 (p137,
  LOSS(2)), 739699 (p138, LOSS(2)), **753380 (p139, WIN(1) --
  STOP_FIRST_WIN 18:22:04Z)**, 549345 (p140, LOSS(2)), 760112, 760113,
  760114, 760060 (LOSS(2), priorities after 140).
- **WIN child 753380 = 1157426204014280704:65536 (dual-service: serves
  23426 + 23763)**: gate 4/4 fresh-cold node-exact 11,628,652 @15M
  (result=1), third A/B pair-identical 13,711,509 @15M (result=1,
  two-impl). Under ifadopted_r6 this is a projection input, not an
  adjudicated verdict.
- 8 LOSS(2) two-impl keys, all @15M, 0 gate-vs-third mismatches:
  684015 (gate 6,934,319 / third 8,029,707), 716705 (5,261,667 /
  6,086,268), 739699 (2,830,771 / 3,187,004), 549345 (4,344,658 /
  4,984,420), 760060 (4,719,947 / 5,518,985), 760112 (6,868,009 /
  7,987,982), 760113 (6,169,658 / 7,229,148), 760114 (3,143,734 /
  3,634,464).
- **Cross-host reproduction of both pre-measured dual keys**: 716705
  reproduces the published 22150 battery row node-exact (gate
  5,261,667 / third 6,086,268) and 739699 reproduces the published
  22886 battery row node-exact (gate 2,830,771 / third 3,187,004) --
  fresh cold-start on this host, two independent earlier hosts.
- **Post-stop in-flight completions disclosed**: 760113 (done
  18:24:35Z) and 760060 (done 18:25:56Z) were launched by slice calls
  before the STOP_FIRST_WIN marker (18:22:04Z) and completed after it;
  760060 finished in a dedicated completion run (output/
  completion-console-1750z.txt). No key was launched after the stop
  marker.
- k18cal END bracket PASS 18:26:38Z (gate node-exact 2,794,769 both
  passes, third 3,206,199 ttOv=66,792 clean). Closure audit
  (audit_23763_closure.py, closure-time file outside the ck0 MANIFEST,
  8825/16246/17044 convention; 2-run byte-exact): **118/118 PASS**
  (output/audit-23763-closure.txt). Verdict CSV
  output/costchild-verdict-23763.csv (9 rows, CRLF, 0 gate-vs-third
  mismatches). 52 keys unmeasured; **completeness is NOT claimed.**
- 11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed.

## Session log

research/log/2026-12-22-23763-battery-1750z.md (checkpoint/closure-time
updates).
Claim: research/claims/2026-12-22-1750z-23763-battery-claim.md.
