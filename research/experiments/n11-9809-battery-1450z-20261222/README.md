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
staked by 1050z (1310z takeover; env reset #7 restage 1425z), rank 112 =
3610 staked by 0900z, rank 113 = 3822 staked by 1150z, rank 114 = 4596
staked by 1200z, rank 115 = 6503 closed by 1230z (STOP_AT_WIN 3/61, WIN
child 162806, closure claim 201c2d71), rank 116 = 6860 staked by 1300z,
rank 117 = 6961 staked by 1320z, rank 118 = 7486 skipped as
citation-closable (published WIN child 162791, 0900z registry), rank 119 =
9176 staked by 1230z, rank 120 = 9378 staked by 1400z, rank 121 = 9435
skipped as citation-closable (published WIN child 323727, 12914 kit, 0900z
audit), rank 122 = 9710 staked by 1430z (ck2 3/61 at 14:49Z). **This kit
is the from-scratch class-9809 battery (viable_rank 123, groups_served
3)**, the next unclaimed class needing a battery.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 16..7827, legal mean
  105.3115 (min 90, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (15th consecutive)**: the same filter
  (serves_classes CONTAINS the class, sorted by priority, `s5_index key
  legal` lines) reproduces the published keys-8825.txt byte-exact from the
  published u61 children CSV, and the class-9176 rows reproduce the
  published keys-9176.txt byte-exact (both re-verified this session against
  the published CSV).
- **Full-registry cross-check**: 1 pre-measured key among the 61 -- 339125
  (serves 9809 + 12549, priority 16) was measured LOSS(2) two-impl @15M in
  the closed 12549 battery kit (n11-12549-battery-0100z-20261220,
  published-verdict-rows.csv row); this battery provides the fresh
  re-measurement. The other 60 keys are first cold-starts under this
  lineage (0 rows in the 1,927-row published-verdict-rows.csv).
- **Dual-service 3 keys**: 339125 (serves 9809 + 12549, priority 16,
  fresh re-measurement), 240253 (serves 6860 + 9809, priority 56, first
  cold-start here; the in-flight 6860 battery (1300z) may measure it
  concurrently -- a cross-battery node-exact reproduction opportunity),
  and 132559 (serves 3717 + 9809, priority 115, first cold-start here;
  3717 is an in-flight u60-band kit per the 0900z registry). Partner
  classes 12549/6860/3717 are not consumed by this battery.

## Kit staging (machine sed from the published 9176 kit)

- Kit staged from the published 9176 kit (1230z, same-day lineage) by
  machine sed (9176 -> 9809). Before sed, all 10 fetched source files
  (engines 2, derived scripts 6, input 2) were verified byte-exact against
  the published 9176 MANIFEST-sha256 pins (sha256 match 10/10 this
  session). Engines are byte-identical, sha-pinned in-script and verified
  at staging: jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...,
  k18.csv ece228430fce... (all match the published lineage pins).
- Staging note (inherited): build_verdict_9176.py contains a literal
  U+FFFD byte artifact inside the 30M-escalation note string (display-only;
  the published 9176 MANIFEST pin e81aae83... pins it). The sed carries
  the artifact into build_verdict_9809.py unchanged (functionally
  harmless; the string is only printed as a NOTE line).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- k18cal START bracket PASS at 14:52:14Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792 (all pins match the published lineage).
- audit_9809.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-9809-battery-1450z.md (closure-time updates).
Claim: research/claims/2026-12-22-1450z-9809-battery-claim.md.
