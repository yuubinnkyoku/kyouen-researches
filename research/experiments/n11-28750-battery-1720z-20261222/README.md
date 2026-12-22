# n11 class-28750 battery (1720z, 2026-12-22): u61-band queue item viable_rank
133 = 28750@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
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
via the 17004 battery), rank 131 = 23763 staked by the 1750z session
(in flight; independently xchecked by the 1720z session the same day,
6/6 PASS: MANIFEST 12/12 RAW pins, keys 61/61 re-derived byte-exact,
k18cal START pins, pre-measured keys verified at source, registry
cross-check 2/61), rank 132 = 26782 skipped as citation-closable
(adjudication pending). **This kit is the from-scratch class-28750
battery (viable_rank 133, groups_served 3)**, the next unclaimed class
needing a battery (claim 2026-12-22-1720z-28750-battery-claim.md).

Session-context disclosure (1720z): this session closed the 17044
battery (ck0 3cb1e90f, ck1 4e5ddba0, ck2 da606dc6, all fetch-back
verified), published the 1720z registry addendum-3 (f4d7ab6710),
reconciled the dual addendum-3 publication with the 1650z session
(log/claim f558c7fbfa: merged machine-checked baseline 2,064
(kid,kit_class) pairs / 2,019 unique kids / 94 WIN rows, next
addendum = addendum-4), yielded the 17180 stake to the 1650z session
(9809 precedent), and published the 23763 stake xcheck (6fc40edb29).
Env reset #10 wiped all local work mid-session after the
reconciliation publication; this staging was rebuilt entirely from
published sources (no local-only state).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 24..7810, legal mean
  102.0984 (min 82, max 111), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter re-verified this session** (continuing the
  streak counted 23rd/24th by the 17180 stake): the same filter
  (serves_classes CONTAINS the class token, CSV priority order,
  `s5_index key legal` lines) reproduces the published keys-23763.txt
  byte-exact (verified twice this session: once in the 1750z stake
  xcheck by independent JS re-derivation, once by local awk against
  the blob-sha-verified children CSV bd0c99a16a01...), and the
  class-28750 rows produce this kit's keys-28750.txt (awk and
  independent JS implementations agree byte-exact, sha256
  04492a1d2f1121af2cbf7fa000b735557ecc2f94354e97f53b29a4a33806157a).
- **Full-registry cross-check (combined registry union, 2,019 unique
  kids = 1,927-row 0900z published-verdict-rows.csv + 66-row 1450z
  addendum + 57-row 1500z addendum2 + 12213/16246/14568/17004/17044
  closure verdict CSVs + the 1650z/1720z addendum-3 outputs including
  the 16831 in-flight raws)**: **1 pre-measured key** among the 61 --
  855096 (LOSS(2) two-impl @15M, gate 2,526,106 / third 2,881,227,
  measured by the 28003 battery kit n11-28003-battery-1035z-20261221).
  The other 60 keys are first cold-starts under this lineage. Per the
  9809 precedent the pre-measured dual key is re-measured fresh first
  (cross-host node-exact reproduction expected against the published
  row), then the battery continues down the priority order.
- **Dual-service 4 keys**: 561715 (serves 16982 + 28750, priority 24,
  first cold-start), 855096 (serves 28003 + 28750, priority 25,
  pre-measured LOSS(2)), 873840 (serves 28750 + 29231, priority 32,
  first cold-start), 873751 (serves 28750 + 29046, priority 44, first
  cold-start). Partner status per the published
  per-class-summary-r6-u61.csv: 29046 (viable_rank 14), 16982 (rank
  81), 28003 (rank 84), 29231 (rank 108) are earlier-band classes
  (28003's battery is published and is the source of the 855096
  pre-measurement); no partner carries a WIN row for these dual keys
  in the combined registry, so 28750 is not citation-closable and
  needs this battery. No other 28750 key serves another class.

## Kit staging (machine sed from the published 23763 kit)

- Kit staged from the published 23763 kit (1750z) by machine sed
  (23763 -> 28750). Before sed, all 12 published MANIFEST pins were
  re-verified this session during the stake xcheck (12/12 byte-exact
  RAW, including engines jsreplay.js 845856175d3c..., third_impl.js
  08ea958ff59c..., k18.csv ece228430fce...); 11 of the 12 are used as
  staging sources (keys-23763.txt is replaced by the fresh 28750
  extraction). The sed roundtrip (28750 -> 23763) reproduces all 6
  derived scripts byte-exact (6/6), and two independent staging runs
  produced byte-exact identical kits (10/10 files).
- Staging note (inherited): the lineage's build_verdict script contains
  a literal U+FFFD byte artifact inside the 30M-escalation note string
  (display-only; pinned by the MANIFEST sha256), carried unchanged.
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions disclosed at closure).
- k18cal START bracket PASS at 18:01:14Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- audit_28750.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-28750-battery-stake-1720z.md (checkpoint/closure-time
updates).
Claim: research/claims/2026-12-22-1720z-28750-battery-claim.md.

## Closure (1720z, same session)

- **STOP_AT_WIN terminal 3/61**: STOP_FIRST_WIN 873840 at 18:11:59Z
  (the 3rd measured key; keys measured before it: 561715 LOSS(2),
  855096 LOSS(2) fresh re-measurement node-exact against the
  published 28003 battery row). **WIN child 873840** (dual-service
  28750 + 29231): gate result=1 nodes 5,852,387 @15M 4/4 fresh-cold
  node-exact; third A/B pair-identical nodes 6,727,698 result=1,
  clean. Verdict form WIN(1), adoption-pending scratch.
- Post-stop in-flight completions (disclosed): **873751 WIN(1)**
  (dual-service 28750 + 29046; gate 12,109,804 4/4 node-exact, third
  A/B pair-identical 14,368,816, clean; its own STOP_FIRST_WIN marker
  at 18:20:30Z is the second marker line, the terminal remains
  873840) and **395857 LOSS(2)** (gate 3,242,664, third A/B
  pair-identical 3,740,496, clean).
- Battery totals: 5 keys measured (3 pre-terminal + 2 post-stop),
  2 WIN(1) + 3 LOSS(2), 0 gate/third mismatches, 0 pair mismatches,
  0 legal mismatches, 0 escalations (all resolved @15M).
- k18cal END bracket PASS 18:21:29Z (gate 2,794,769 2x node-exact,
  third 3,206,199 ttHits 1,825,665 ttOverwrites=66,792 clean).
- Closure audit (audit_28750_closure.py, WIN-aware 16246-lineage
  variant of the staged audit): **9/9 PASS, 0 FAIL** (5 done keys
  gate 4/4 fresh-cold node-exact + third pair-identical + legal
  match; terminal marker structure; k18cal START/END pins).
- Verdict CSV: output/costchild-verdict-28750.csv (5 rows, CRLF,
  build_verdict_28750.py, 0 mismatches).
- **Dual-service disclosure**: the WIN on 873840 also serves class
  29231 (in-flight kit with another session) and the WIN on 873751
  also serves class 29046 (earlier-band); both are read-only facts
  for those lanes, incorporation is theirs. Under ifadopted_r6,
  28750 has WIN children (873840 first) and is a projection input;
  not citation-closable before, it is now WIN-child-bearing.
- REMAINING 56 keys unmeasured (battery terminal); completeness over
  the full 61 is NOT claimed.
- **11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed.**
