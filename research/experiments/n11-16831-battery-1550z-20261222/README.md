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
at exactly 61. Queue consumption in published viable_rank order: rank 110 =
8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954), rank 111 = 13547
staked by 1050z (1310z takeover; env reset #7 restage 1425z), rank 112 = 3610
staked by 0900z, rank 113 = 3822 staked by 1150z, rank 114 = 4596 staked by
1200z, rank 115 = 6503 closed by 1230z (STOP_AT_WIN 3/61, WIN child 162806),
rank 116 = 6860 staked by 1300z (in flight), rank 117 = 6961 staked by 1320z
(in flight), rank 118 = 7486 skipped as citation-closable (published WIN child
162791, 4364 kit, 0900z registry), rank 119 = 9176 staked by 1230z (in
flight), rank 120 = 9378 staked by 1400z (in flight), rank 121 = 9435
skipped as citation-closable (published WIN child 323727, 12914 kit, 0900z
audit), rank 122 = 9710 staked by 1430z (in flight), rank 123 = 9809 staked
by 1450z (parallel session, in flight), rank 124 = 12200 staked by 1450z (in
flight), rank 125 = 14568 closed by this session 1550z (STOP_AT_WIN 2/61,
WIN child 392668, closure claim 2026-12-22-1550z-14568-closure.md), rank
126 = 16246 staked by the parallel 1550z session (in flight, ck0 15:58:30Z).
**This kit is the from-scratch class-16831 battery (viable_rank 127,
groups_served 3)**, the next unclaimed class needing a battery (claim
2026-12-22-1550z-16831-battery-claim.md).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 26..7805, legal mean
  104.4098 (min 90, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (18th consecutive)**: the same filter
  (serves_classes CONTAINS the class token, CSV priority order, `s5_index
  key legal` lines) reproduces the published keys-8825.txt, keys-12200.txt
  and keys-14568.txt byte-exact from the published u61 children CSV
  (re-verified this session: keys-12200.txt sha256 fa63f964... matches the
  published 12200 MANIFEST pin; keys-14568.txt sha256 f315b819... matches
  the published 14568 MANIFEST pin), and the class-16831 rows produce this
  kit's keys-16831.txt (sha256
  e88ab1a494e7091d1b7652df4fb6e260efa4bca97722070476dfa70355ee999c).
- **Full-registry cross-check (2,050-row registry = 1,927-row 0900z
  published-verdict-rows.csv + 66-row 1450z addendum + 57-row 1500z
  addendum-2)**: 0 pre-measured keys among the 61 -- all 61 keys are first
  cold-starts under this lineage (0 rows in the combined registry).
- **Dual-service 2 keys**: 559751 (serves 16831 + 32892, priority 26 --
  the both-new dual pair 16831+32892 of the 0900z band scan), 495097
  (serves 16831 + 33072, priority 96) -- both first cold-starts (0 rows in
  the combined registry). Partner status at staging: 32892 has no battery
  yet (u61 new class, rank 136), 33072 has a closed battery with 3
  published registry rows (495097 not among its measured keys). No other
  16831 key serves another class.

## Kit staging (machine sed from the closed 14568 kit)

- Kit staged from the closed class-14568 kit (1550z, same-session lineage,
  itself sed-staged from the published 12200 kit with the roundtrip
  disclosed, and fetch-back verified byte-exact on main after the
  stale-tree incident repair) by machine sed (14568 -> 16831). The sed
  roundtrip diff is 0 other changed lines on all 6 derived scripts
  (reverse sed reproduces the 14568 scripts byte-exact); the engines are
  byte-identical, sha-pinned in-script and verified at staging:
  jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c..., k18.csv
  ece228430fce... (all match the published lineage pins).
- Staging note (inherited, disclosed since the 9176/9809 kits): the
  lineage's build_verdict script contains a literal U+FFFD byte artifact
  inside the 30M-escalation note string (display-only; pinned by the
  MANIFEST sha256). The sed carries it into build_verdict_16831.py
  unchanged (functionally harmless; the string is only printed as a NOTE
  line).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- Host note (1550z lesson): this host caps a single bash call at 300 s,
  so slices run as repeated resume calls (per-key files are resume-safe).
- k18cal START bracket PASS at 16:21:08Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792, per the 1450z lesson) ttOverwrites=66792,
  clean (all pins match the published lineage).
- audit_16831.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-16831-battery-1550z.md (checkpoint/closure-time
updates).
Claim: research/claims/2026-12-22-1550z-16831-battery-claim.md.
