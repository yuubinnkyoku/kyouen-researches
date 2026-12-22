# n11 class-9809 battery (1450z, 2026-12-22): u61-band queue item viable_rank
123 = 9809@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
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
staked by 1050z (1310z takeover; env reset #7 restage 1425z, 9/61), rank 112 =
3610 staked by 0900z, rank 113 = 3822 staked by 1150z, rank 114 = 4596 staked
by 1200z, rank 115 = 6503 closed by 1230z (STOP_AT_WIN 3/61, WIN child
162806, closure claim 201c2d71), rank 116 = 6860 staked by 1300z (in flight,
ck6 14:32Z), rank 117 = 6961 staked by 1320z (in flight, ck7 14:39Z), rank
118 = 7486 skipped as citation-closable (published WIN child 162791, 4364
kit, 0900z registry), rank 119 = 9176 staked by 1230z (in flight, ck5 14/61
at 14:04Z), rank 120 = 9378 staked by 1400z (in flight, ck4 at 14:45Z), rank
121 = 9435 skipped as citation-closable (published WIN child 323727, 12914
kit, 0900z audit), rank 122 = 9710 staked by 1430z (in flight, ck2 at
14:49Z). **This kit is the from-scratch class-9809 battery (viable_rank
123, groups_served 3)**, the next unclaimed class needing a battery (claim
2026-12-22-1450z-9809-battery-claim.md). 9809 is one half of the both-new
dual pair 6860+9809 from the 0900z band scan (6860 = rank 116, in flight).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 16..7113, legal mean
  105.3115 (min 90, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (15th consecutive)**: the same filter
  (serves_classes CONTAINS the class token, CSV priority order, `s5_index
  key legal` lines) reproduces the published keys-8825.txt byte-exact from
  the published u61 children CSV (re-verified this session against the
  published CSV and keys-8825.txt), and the class-9809 rows produce this
  kit's keys-9809.txt.
- **Full-registry cross-check (1,927-row published-verdict-rows.csv,
  0900z registry)**: 1 pre-measured key among the 61 -- 339125 (serves
  9809 + 12549, priority 16) was measured LOSS(2) two-impl @15M in the
  closed 12549 battery kit (registry row: gate 3,578,737 / third
  4,172,884 pair-identical); this battery provides the fresh
  re-measurement. The other 60 keys have 0 rows in the registry.
- **In-flight pre-measurements (published kit raws, not yet in the
  registry)**: 240253 (serves 6860 + 9809, priority 56) was measured
  LOSS(2) @15M in the in-flight 6860 kit (gate 4x node-exact 2,838,618,
  third A/B pair-identical 3,276,505/1,781,429, done 13:23:32Z), and
  132559 (serves 3717 + 9809, priority 115) was measured LOSS(2) @15M in
  the 3717 kit raws (gate 3,697,012, third A/B pair-identical
  4,292,067/2,354,141, done 01:23:09Z). This battery provides fresh
  re-measurements for both.
- **Dual-service 3 keys**: 339125 (9809 + 12549), 240253 (6860 + 9809),
  132559 (3717 + 9809) -- all three pre-measured as above; fresh
  re-measurements here. No other 9809 key serves another class.

## Kit staging (machine sed from the published 9176 kit)

- Kit staged from the published 9176 kit (1230z, same-day lineage) by
  machine sed (9176 -> 9809). Before sed, all 6 derived scripts were
  verified byte-exact against the published 9176 MANIFEST pins
  (sha256 match 10/10 files incl. README/claim), and the sed diff was
  verified to contain only 9176->9809 token substitutions (0 other
  changed lines on all 6 scripts). Engines are byte-identical,
  sha-pinned in-script and verified at staging: jsreplay.js
  845856175d3c..., third_impl.js 08ea958ff59c..., k18.csv
  ece228430fce... (all match the published lineage pins).
- Staging note (inherited, disclosed in the 9176 kit): the lineage's
  build_verdict script contains a literal U+FFFD byte artifact inside
  the 30M-escalation note string (display-only; pinned by the MANIFEST
  sha256). The sed carries it into build_verdict_9809.py unchanged
  (functionally harmless; the string is only printed as a NOTE line).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- k18cal START bracket PASS at 14:51:31Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792 (all pins match the published lineage).
- audit_9809.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-9809-battery-1450z.md (closure-time updates).
Claim: research/claims/2026-12-22-1450z-9809-battery-claim.md.
