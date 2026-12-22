# n11 class-16831 battery (1550z, 2026-12-22): u61-band queue item viable_rank
127 = 16831@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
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
citation-closable), rank 125 = 14568 staked by a parallel 1550z session
(819497c3, in flight; this session staged the same class independently,
yielded per the 9809 precedent, and verified the two stagings byte-exact
on all 10 non-README/claim files), rank 126 = 16246 **closed by this
session** (STOP_AT_WIN terminal 4/61 at 16:06:50Z; WIN children 547560 /
528105 / 547566, closure ck1-ck3 45a9f7d5/4c4b448a/d782a269). **This kit
is the from-scratch class-16831 battery (viable_rank 127, groups_served
3)**, the next unclaimed class needing a battery (claim
2026-12-22-1550z-16831-battery-claim.md).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 26..7805, legal mean
  104.4098 (min 90, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (19th consecutive)**: the same filter
  (serves_classes CONTAINS the class token, CSV priority order, `s5_index
  key legal` lines) reproduces the published keys-8825.txt byte-exact,
  and the class-16831 rows produce this kit's keys-16831.txt.
- **Full-registry cross-check (2,054-row registry = 1,927-row 0900z
  published-verdict-rows.csv + 66-row 1450z addendum + 57-row 12213
  closure verdict CSV + 4-row 16246 closure verdict CSV)**: 0
  pre-measured keys among the 61 -- all 61 keys are first cold-starts
  under this lineage.
- **Dual-service 2 keys**: 559751 (serves 16831 + 32892, priority 26),
  495097 (serves 16831 + 33072, priority 96) -- both first cold-starts
  (0 registry rows). 32892 is a u61-band class (viable_rank 136, not yet
  staked); 33072 is a u58-band class. No other 16831 key serves another
  class.

## Kit staging (machine sed from the published 16246 kit)

- Kit staged from the published 16246 kit (1550z, same-session lineage)
  by machine sed (16246 -> 16831). Before sed, the 10 non-README/claim
  files (6 derived scripts + jsreplay.js + third_impl.js + input/k18.csv
  + input/keys-16246.txt) were verified as the published ck0 blobs (the
  16246 ck0 fetch-back was 16/16 blob-SHA byte-exact this session). The
  sed roundtrip (16831 -> 16246) reproduces all 6 derived scripts
  byte-exact, and two independent staging runs produced byte-exact
  identical kits. Engines sha-pinned byte-exact (jsreplay.js
  845856175d3c..., third_impl.js 08ea958ff59c..., k18.csv
  ece228430fce...).
- Staging note (inherited): the lineage's build_verdict script contains a
  literal U+FFFD byte artifact inside the 30M-escalation note string
  (display-only; pinned by the MANIFEST sha256), carried unchanged.
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions disclosed at closure).
- k18cal START bracket PASS at 16:27:01Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- audit_16831.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-16831-battery-1550z.md (checkpoint/closure-time
updates).
Claim: research/claims/2026-12-22-1550z-16831-battery-claim.md.
