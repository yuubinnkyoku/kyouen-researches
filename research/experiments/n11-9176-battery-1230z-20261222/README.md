# n11 class-9176 battery (1230z, 2026-12-22): u61-band queue item viable_rank
119 = 9176@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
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
3822 staked by 1150z, rank 114 = 4596 staked by 1200z, rank 115 = 6503
closed by 1230z (STOP_AT_WIN 3/61, WIN child 162806, closure claim 201c2d71),
rank 116 = 6860 staked by 1300z, rank 117 = 6961 staked by 1320z. **Rank
118 = 7486 is skipped as citation-closable**: the 0900z published-winchild
registry found its published WIN child 162791 (4364 battery kit, WIN(1)
two-impl), projected excluded_now pending chain-owner adjudication (zero
new computation). **This kit is the from-scratch class-9176 battery
(viable_rank 119, groups_served 3)**, the next unclaimed class needing a
battery (claim c2828dcb).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 54..7113, legal mean
  104.7049 (min 80, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (11th consecutive)**: the same filter
  (serves_classes CONTAINS the class, sorted by priority, `s5_index key
  legal` lines) reproduces the published keys-8825.txt byte-exact from the
  published u61 children CSV, and the class-9176 rows reproduce this kit's
  keys-9176.txt byte-exact (both re-verified this session against the
  published CSV).
- **Full-registry cross-check**: 1 pre-measured key among the 61 --
  295056 (serves 8176 + 9176, priority 68) was measured LOSS(2) two-impl
  @15M in the closed 8176 battery kit; this battery provides the fresh
  re-measurement. The other 60 keys are first cold-starts under this
  lineage (0 rows in the 1,927-row published-verdict-rows.csv).
- **Dual-service 2 keys**: 274148 (serves 9176 + 11941, priority 54,
  first cold-start) and 295056 (serves 8176 + 9176, priority 68, first
  fresh re-measurement). Partner classes 11941/8176 are band classes
  (8176 measured in its own closed battery; 11941 staked by 0550z).

## Kit staging (machine sed from the closed 6503 kit)

- Kit staged from the published closed 6503 kit (1230z, same-day lineage)
  by machine sed (6503 -> 9176). This session staged from the published
  8825 originals via the composite sed (8825 -> 9176) and verified the
  composite byte-exact: the intermediate 8825 -> 6503 products match the
  published 6503 MANIFEST pins on all 6 derived scripts, and the 8825
  originals contain no literal "6503"/"9176" strings, so the two paths are
  identical. Engines are byte-identical, sha-pinned in-script and verified
  at staging: jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...,
  k18.csv ece228430fce... (all match the published lineage pins).
- Staging note: the closed 8825 kit's build_verdict_8825.py contains a
  literal U+FFFD byte artifact inside the 30M-escalation note string
  ("thirj<U+FFFD>INDET-at-30M-escalated-60M-supp", display-only; sha256
  a65ad49b... pins it). This session's connector fetch preserved the byte
  (verified against the pin before sed); the sed carries the artifact into
  build_verdict_9176.py unchanged (functionally harmless; the string is
  only printed as a NOTE line).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- k18cal START bracket PASS at 13:37:25Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792 (all pins match the published lineage).
- audit_9176.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-9176-battery-1230z.md (closure-time updates).
Claim: research/claims/2026-12-22-1230z-9176-battery-claim.md.
