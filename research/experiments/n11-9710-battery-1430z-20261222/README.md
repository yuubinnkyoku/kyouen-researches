# n11 class-9710 battery (1430z, 2026-12-22): u61-band queue item viable_rank
122 = 9710@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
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
162806, closure claim 201c2d71), rank 116 = 6860 staked by 1300z (16/61 at
14:32Z), rank 117 = 6961 staked by 1320z, rank 118 = 7486 skipped as
citation-closable (published WIN child 162791, 0900z registry), rank 119 =
9176 staked by 1230z (in flight, ck5 14/61 at 14:04Z), rank 120 = 9378 staked
by 1400z (2/61 at 14:27Z), rank 121 = 9435 skipped as citation-closable
(published WIN child 323727, 12914 kit, 0900z audit). **This kit is the
from-scratch class-9710 battery (viable_rank 122, groups_served 3)**, the
next unclaimed class needing a battery.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 17..7826, legal mean
  105.1311 (min 88, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (14th consecutive)**: the same filter
  (serves_classes CONTAINS the class, sorted by priority, `s5_index key
  legal` lines) reproduces the published keys-8825.txt byte-exact from the
  published u61 children CSV (re-verified this session against the
  published CSV and the published keys-8825.txt).
- **Full-registry cross-check**: 1 pre-measured key among the 61 --
  334586 (serves 9710 + 12249, priority 157) was measured LOSS(2) two-impl
  @15M in the closed 12249 battery kit (n11-12249-battery-1140z-20261219,
  published-verdict-rows.csv row: gate 2 @1973032 nodes, third 2 @2242308
  nodes, pair-identical); this battery provides the fresh re-measurement.
  The other 60 keys are first cold-starts under this lineage (0 rows in the
  1,927-row published-verdict-rows.csv).
- **Dual-service 3 keys**: 223873 (serves 6532 + 9710, priority 17, first
  cold-start), 127130 (serves 3610 + 9710, priority 116, first
  cold-start), 334586 (serves 9710 + 12249, priority 157, first fresh
  re-measurement). Partner classes 6532/3610/12249 are band classes (6532
  closed in its own battery; 3610 staked by 0900z; 12249 measured in its
  own closed battery).

## Kit staging (machine sed from the published 9176 kit)

- Kit staged from the published 9176 kit (1230z, same-day lineage) by
  machine sed (9176 -> 9710). Before sed, all 6 derived scripts were
  verified byte-exact against the published 9176 MANIFEST pins
  (measure_one e7494bae..., k18cal 68ddb094..., merge_raw 0571701f...,
  parallel_slice 74fc016b..., audit 997554a1..., build_verdict e81aae83...),
  and the two engines are byte-identical, sha-pinned in-script and verified
  at staging: jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...,
  k18.csv ece228430fce... (all match the published lineage pins).
- Staging note (inherited, disclosed in the 9176 kit): the sed carries the
  literal U+FFFD byte artifact inside build_verdict's 30M-escalation note
  string unchanged from the published 9176 file (display-only;
  functionally harmless; the string is only printed as a NOTE line).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- k18cal START bracket PASS at 14:39:11Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792 (all pins match the published lineage).
- audit_9710.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-9710-battery-1430z.md (closure-time updates).
Claim: research/claims/2026-12-22-1430z-9710-battery-claim.md.
