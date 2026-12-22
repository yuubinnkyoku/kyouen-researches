# n11 class-14568 battery (1550z, 2026-12-22): u61-band queue item viable_rank
125 = 14568@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane) -- **STATUS: COMPLETE (STOP_AT_WIN terminal 2/61, WIN
child 392668, same-session closure; see the Closure section below)**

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
at exactly 61. Queue consumption in published viable_rank order: rank 110 =
8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954), rank 111 = 13547
staked by 1050z (1310z takeover; env reset #7 restage 1425z), rank 112 = 3610
staked by 0900z, rank 113 = 3822 staked by 1150z, rank 114 = 4596 staked by
1200z, rank 115 = 6503 closed by 1230z (STOP_AT_WIN 3/61, WIN child 162806,
closure claim 201c2d71), rank 116 = 6860 staked by 1300z (in flight), rank
117 = 6961 staked by 1320z (in flight), rank 118 = 7486 skipped as
citation-closable (published WIN child 162791, 4364 kit, 0900z registry),
rank 119 = 9176 staked by 1230z (in flight), rank 120 = 9378 staked by 1400z
(in flight), rank 121 = 9435 skipped as citation-closable (published WIN child
323727, 12914 kit, 0900z audit), rank 122 = 9710 staked by 1430z (in flight),
rank 123 = 9809 staked by 1450z (parallel session, in flight), rank 124 =
12200 staked by 1450z (in flight, ck0 15:38:29Z). **This kit is the
from-scratch class-14568 battery (viable_rank 125, groups_served 3)**, the
next unclaimed class needing a battery (claim
2026-12-22-1550z-14568-battery-claim.md).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 156..7817, legal mean
  101.3115 (min 76, max 111), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (17th consecutive)**: the same filter
  (serves_classes CONTAINS the class token, CSV priority order, `s5_index
  key legal` lines) reproduces the published keys-8825.txt AND the published
  keys-12200.txt byte-exact from the published u61 children CSV (re-verified
  this session against the published CSV fetched fresh at 15:50Z; the
  keys-12200.txt sha256 fa63f964d54b3a35... also matches the published 12200
  MANIFEST pin), and the class-14568 rows produce this kit's keys-14568.txt
  (sha256 f315b8197ae7b825d1d020a1d0630ad10b4d276de9a5e8505f106f4259c47a4d).
- **Full-registry cross-check (2,050-row registry = 1,927-row 0900z
  published-verdict-rows.csv + 66-row 1450z addendum + 57-row 1500z
  addendum-2)**: 0 pre-measured keys among the 61 -- all 61 keys are first
  cold-starts under this lineage (0 rows in the combined registry).
- **Dual-service 6 keys**: 474840 (serves 13811 + 14568, priority 156),
  392668 (serves 11172 + 14568, priority 158), 83423 (serves 1924 + 14568,
  priority 159), 299499 (serves 8316 + 14568, priority 162), 195972 (serves
  5231 + 14568, priority 167), 145120 (serves 6271 + 14568, priority 172)
  -- all six first cold-starts (0 rows in the combined registry). Partner
  status at staging: all six partner classes have closed batteries with
  published verdict rows in the registry (13811: 5 rows, 11172: 6, 1924:
  24, 8316: 3, 5231: 22, 6271: 2) and none of the six dual keys appears
  among any partner's measured keys. No other 14568 key serves another
  class.

## Kit staging (machine sed from the published 12200 kit)

- Kit staged from the published 12200 kit (1450z, same-day lineage, itself
  sed-staged from the published 9809 kit with the roundtrip disclosed) by
  machine sed (12200 -> 14568). Before sed, the 9 non-README/claim files
  (6 derived scripts + jsreplay.js + third_impl.js + input/k18.csv) were
  verified byte-exact against the published 12200 MANIFEST pins (the
  published README/claim carry the managing session's checkpoint updates
  and are rewritten here anyway). The sed roundtrip diff is 0 other changed
  lines on all 6 derived scripts (reverse sed reproduces the published
  12200 scripts byte-exact); the engines are byte-identical, sha-pinned
  in-script and verified at staging: jsreplay.js 845856175d3c...,
  third_impl.js 08ea958ff59c..., k18.csv ece228430fce... (all match the
  published lineage pins).
- Staging note (inherited, disclosed in the 9176/9809/12200 kits): the
  lineage's build_verdict script contains a literal U+FFFD byte artifact
  inside the 30M-escalation note string (display-only; pinned by the
  MANIFEST sha256). The sed carries it into build_verdict_14568.py
  unchanged (functionally harmless; the string is only printed as a NOTE
  line).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- k18cal START bracket PASS at 15:52:51Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769` (wall 14 s each), third nodes 3,206,199
  ttHits 1,825,665 (host value; environment-sensitive field -- pin
  judgment is nodes 3,206,199 + ttOverwrites=66,792, per the 1450z lesson)
  ttOverwrites=66792, clean (all pins match the published lineage).
- audit_14568.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Closure (1550z, same session): STOP_AT_WIN terminal 2/61, WIN child 392668

- slice1 launched 15:55:52Z (budget 2800, maxpar 2, STOP_AT_WIN=1). This
  host caps a single slice call at 300 s, so the slice call was stopped at
  300 s and both in-flight keys were completed by resume calls of
  measure_one_14568.sh (resume-safe per-key files; no env reset occurred,
  all raws stayed on disk throughout).
- **392668 (dual-service 11172 + 14568, priority 158, legal 98) = WIN(1)
  two-impl @15M**: gate 4/4 fresh-cold node-exact 11,207,327 (result 1),
  third A/B pair-identical WIN(1) 13,273,523/13,273,523
  (ttOverwrites=9,079,219). STOP_FIRST_WIN 392668 at 16:02:12Z.
- **474840 (dual-service 13811 + 14568, priority 156, legal 94) = LOSS(2)
  two-impl @15M**, launched pre-stop and run to completion per
  convention: gate 4/4 fresh-cold node-exact 14,786,907 (result 2), third
  A/B @15M INDET at cap (runlimit:cap, 15,000,001) -> A30/B30 @30M
  escalation pair-identical LOSS(2) 17,365,703/17,365,703 (the known
  third-INDET-at-cap escalation pattern, same as 916578 in 31157 /
  158684+402353 in 12213).
- k18cal END bracket PASS at 16:12:55Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 ttOverwrites=66,792; second third row
  wall 10.22 s).
- merge_raw: 8 gate rows / 6 third rows. build_verdict: 2 rows, 0
  mismatch, deterministic md5 across 2 runs (raw CRLF
  aac3c29b7cd97240096676e1219f489b, LF b08e9eb36eb58b075c8df3ced840d518).
- Closure audit (audit_14568_closure.py, adapted from
  audit_12213_closure.py): 2/2 PASS, TERMINAL-SIGNATURE OK (exactly 1 WIN
  = stop-first-win key 392668). The lineage audit (audit_14568.py) reports
  2 FAILs, both expected signatures: 392668 WIN-gate-row/WIN-third-row
  (WIN terminal, the lineage audit predates WIN-terminal handling) and
  474840 third-result-vs-gate(0 vs 2) (third-INDET-at-cap escalation
  key, the known expected signature class; the lineage audit does not do
  the escalation substitution).
- REMAINING 59 keys unmeasured (STOP_AT_WIN terminal; completeness not
  claimed).
- **392668 WIN(1) is adoption-pending scratch, not an adjudicated
  verdict.** Per the 1500z xcheck convention it should get a second-host
  fresh-cold node-exact reproduction (xcheck) before being treated as
  registry evidence. Bonus fact: 392668 is dual-service, so the same row
  is a published WIN-child row for class 11172 as well (11172's own
  battery closed earlier with 6 rows, 392668 not among its measured
  keys).

## Session log

research/log/2026-12-22-14568-battery-1550z.md (checkpoint/closure-time
updates).
Claim: research/claims/2026-12-22-1550z-14568-battery-claim.md (status:
COMPLETE).
