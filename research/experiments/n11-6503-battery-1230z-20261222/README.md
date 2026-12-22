# n11 class-6503 battery (1230z, 2026-12-22): u61-band queue item viable_rank
115 = 6503@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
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
staked by 1050z, rank 112 = 3610 staked by 0900z, rank 113 = 3822 staked by
1150z, rank 114 = 4596 staked by 1200z. **This kit is the from-scratch
class-6503 battery (viable_rank 115, groups_served 3)**, the next unclaimed
class at claim time (verified against the full claims listing; claim
a1facd59).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 173..97941, legal mean
  104.7377 (min 86, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (10th consecutive)**: the same filter
  (serves_classes CONTAINS the class, sorted by priority, `s5_index key
  legal` lines) reproduces the published keys-8825.txt byte-exact from the
  published u61 children CSV.
- **Full-registry cross-check**: 0 of the 61 s5_indices appear in the
  published 1,927-row published-verdict-rows.csv (0900z registry kit) --
  all 61 keys are first cold-starts under this lineage.
- **Dual-service 3 keys**: 223836 (serves 6503 + 13080, priority 173),
  221623 (serves 6503 + 7486, priority 179), 162806 (serves 4364 + 6503,
  priority 182). None pre-measured; this battery provides all three first
  cold-starts. Partner classes 13080/7486/4364 are u60-band classes
  (13080 and 4364 measured in their own closed batteries; 7486 is
  citation-closable per the 0900z registry but its key 221623 was not
  among its measured rows).

## Kit staging (machine sed from the closed 8825 kit)

- Kit staged from the published closed 8825 kit (0900z) by machine sed
  (8825 -> 6503). Engines are byte-identical, sha-pinned in-script and
  verified at staging against the published 8825 MANIFEST pins:
  jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...,
  k18.csv ece228430fce... (all match the published lineage pins).
- Staging note: the closed 8825 kit's build_verdict_8825.py contains a
  literal U+FFFD byte artifact inside the 60M-escalation note string
  ("thirj<U+FFFD>INDET-at-30M-escalated-60M-supp", display-only; sha256
  a65ad49b... pins it). The connector fetch path mangles it; the byte was
  recovered by sha256 brute-force against the published MANIFEST pin and
  the staged 8825 original verified byte-exact before sed. The sed carries
  the artifact into build_verdict_6503.py unchanged (functionally
  harmless; the string is only printed as a NOTE line).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- k18cal START bracket PASS at 12:34:43Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792 (all pins match the published lineage).
- audit_6503.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-6503-battery-1230z.md (closure-time updates).
Claim: research/claims/2026-12-22-1230z-6503-battery-claim.md.
