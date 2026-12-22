# n11 class-9378 battery (1400z, 2026-12-22): u61-band queue item viable_rank
120 = 9378@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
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
staked by 1050z (1310z takeover), rank 112 = 3610 staked by 0900z, rank 113 =
3822 staked by 1150z, rank 114 = 4596 staked by 1200z, rank 115 = 6503 closed
by 1230z (STOP_AT_WIN 3/61, WIN child 162806, closure claim 201c2d71), rank
116 = 6860 staked by 1300z, rank 117 = 6961 staked by 1320z, rank 118 = 7486
skipped as citation-closable (published WIN child 162791, 0900z registry),
rank 119 = 9176 staked by 1230z. **This kit is the from-scratch class-9378
battery (viable_rank 120, groups_served 3)**, the next unclaimed class
needing a battery (verified against the full claims listing at stake time;
rank 121 = 9435 is projected citation-closable per the 0900z audit, WIN child
323727, pending chain-owner adjudication).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 187..7855, legal mean
  103.8852 (min 86, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (13th consecutive)**: the same filter
  (serves_classes CONTAINS the class, sorted by priority, `s5_index key
  legal` lines) reproduces the published keys-8825.txt byte-exact from the
  published u61 children CSV (LF line endings confirmed by git blob SHA
  match this session: remote blob 3e9ec01f... = LF variant).
- **Full-registry cross-check**: 0 of the 61 s5_indices appear in the
  published 1,927-row published-verdict-rows.csv (0900z registry kit) --
  all 61 keys are first cold-starts under this lineage.
- **Dual-service 4 keys**: 323220 (serves 9378 + 13469, priority 187),
  323230 (serves 9378 + 10814, priority 188), 287045 (serves 7948 + 9378,
  priority 190), 199260 (serves 6419 + 9378, priority 193). None
  pre-measured; this battery provides all four first cold-starts. Partner
  classes 13469/10814/7948/6419 are band classes (7948 measured in its own
  closed battery; 13469/10814/6419 not yet measured in this lineage).
  Consistency note: 287045 is the key the 0900z winchild-citation audit
  flagged as a substring false positive (content hit, no exact verdict row,
  UNMEASURED) -- consistent with its first cold-start here.

## Kit staging (machine sed from the published 9176 kit)

- Kit staged from the published 9176 kit (1230z, same-day lineage) by
  machine sed (9176 -> 9378). Before sed, all 6 fetched derived scripts
  were verified byte-exact against the published 9176 MANIFEST pins
  (audit 997554a1..., build_verdict e81aae83..., k18cal 68ddb094...,
  measure_one e7494bae..., merge_raw 0571701f..., parallel_slice
  74fc016b...). Engines are byte-identical, sha-pinned in-script and
  verified at staging: jsreplay.js 845856175d3c..., third_impl.js
  08ea958ff59c..., k18.csv ece228430fce... (all match the published
  lineage pins).
- Staging note: the U+FFFD byte artifact inside the 30M-escalation note
  string of build_verdict (display-only, inherited from the 8825 kit)
  survived the connector fetch (verified against the 9176 pin before sed)
  and is carried into build_verdict_9378.py unchanged. Also inherited
  unchanged: the stale "0900z class-9378 battery" comment in
  measure_one_9378.sh line 11 (comment-lineage reference carried from the
  8825 original through 6503/9176; this battery is the 1400z session).
  Both are functionally harmless.
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- k18cal START bracket PASS at 14:19:34Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792 (all pins match the published lineage).
- audit_9378.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-9378-battery-1400z.md (closure-time updates).
Claim: research/claims/2026-12-22-1400z-9378-battery-claim.md.
