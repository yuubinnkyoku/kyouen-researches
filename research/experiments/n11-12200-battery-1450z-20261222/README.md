# n11 class-12200 battery (1450z, 2026-12-22): u61-band queue item viable_rank
124 = 12200@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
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
1200z, rank 115 = 6503 closed by 1230z (STOP_AT_WIN 3/61, WIN child 162806,
closure claim 201c2d71), rank 116 = 6860 staked by 1300z (in flight), rank
117 = 6961 staked by 1320z (in flight), rank 118 = 7486 skipped as
citation-closable (published WIN child 162791, 4364 kit, 0900z registry),
rank 119 = 9176 staked by 1230z (in flight), rank 120 = 9378 staked by 1400z
(in flight, ck8 15:29Z), rank 121 = 9435 skipped as citation-closable
(published WIN child 323727, 12914 kit, 0900z audit), rank 122 = 9710 staked
by 1430z (in flight, ck8 15:15Z), rank 123 = 9809 staked by 1450z (parallel
session, in flight, 14/61 at 15:29Z). **This kit is the from-scratch
class-12200 battery (viable_rank 124, groups_served 3)**, the next unclaimed
class needing a battery (claim 2026-12-22-1450z-12200-battery-claim.md).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 154..7809, legal mean
  108.9508 (min 96, max 115), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (16th consecutive)**: the same filter
  (serves_classes CONTAINS the class token, CSV priority order, `s5_index
  key legal` lines) reproduces the published keys-8825.txt byte-exact from
  the published u61 children CSV (re-verified this session against the
  published CSV fetched fresh at 15:34Z and the published keys-8825.txt),
  and the class-12200 rows produce this kit's keys-12200.txt.
- **Full-registry cross-check (1,993-row registry = 1,927-row 0900z
  published-verdict-rows.csv + 66-row 1450z addendum)**: 0 pre-measured keys
  among the 61 -- all 61 keys are first cold-starts under this lineage
  (0 rows in the combined registry).
- **Dual-service 3 keys**: 414175 (serves 12200 + 12914, priority 154),
  168442 (serves 6475 + 12200, priority 169), 274188 (serves 9435 + 12200,
  priority 184) -- all three first cold-starts (0 rows in the combined
  registry). Partner status at staging: 12914 battery closed 2026-12-19
  (414175 not among its measured keys), 6475 in flight (staked 0250z,
  168442 not in its published raws at staging time), 9435 skipped as
  citation-closable (no battery). No other 12200 key serves another class.

## Kit staging (machine sed from the published 9809 kit)

- Kit staged from the published 9809 kit (1450z, same-day lineage) by
  machine sed (9809 -> 12200). Before sed, the 10 non-README/claim files
  (6 derived scripts + jsreplay.js + third_impl.js + input/k18.csv +
  input/keys-9809.txt) were verified byte-exact against the published 9809
  MANIFEST pins (the published README/claim carry the managing session's
  checkpoint updates and are rewritten here anyway). The sed roundtrip
  diff is 0 other changed lines on all 6 derived scripts; the engines are
  byte-identical, sha-pinned in-script and verified at staging: jsreplay.js
  845856175d3c..., third_impl.js 08ea958ff59c..., k18.csv ece228430fce...
  (all match the published lineage pins).
- Staging is deterministic: two independent staging runs produced
  byte-exact identical kits (all 10 staged files).
- Staging note (inherited, disclosed in the 9176/9809 kits): the lineage's
  build_verdict script contains a literal U+FFFD byte artifact inside the
  30M-escalation note string (display-only; pinned by the MANIFEST
  sha256). The sed carries it into build_verdict_12200.py unchanged
  (functionally harmless; the string is only printed as a NOTE line).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- k18cal START bracket PASS at 15:37:02Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792, per the 1450z lesson) ttOverwrites=66792,
  clean (all pins match the published lineage).
- audit_12200.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-12200-battery-1450z.md (checkpoint/closure-time
updates).
Claim: research/claims/2026-12-22-1450z-12200-battery-claim.md.
