# n11 class-3822 battery (1150z, 2026-12-22): u61-band viable_rank 113 -- next
unclaimed fail-closed queue item after 8825 (closed 0900z), 13547 (1050z
in-flight) and 3610 (0900z in-flight), 61-key STOP_AT_WIN battery under the
n11 lane protocol (long-lane)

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
extends the frozen r6 extraction to unknown_now <= 61: 138 classes, 29 new at
exactly 61. Consumption in published viable_rank order: rank 110 = 8825
closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954, closure claim 055351bd),
rank 111 = 13547 staked by 1050z (claim 662eed36, kit 1cefb8c8, ck1 62ca6c5b),
rank 112 = 3610 staked by 0900z (claim ef07a5e3a, kit 391657961, ck0 45718e280).
**This kit stakes viable_rank 113 = 3822@61 (groups_served 3)**, the next
unclaimed class in published rank order, as a from-scratch STOP_AT_WIN
battery. Citation-closable classes 26782/7486/9435 (u61) and
31765/26779/29201/12253 (u62) remain adjudication-pending and are not
skipped here.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 114..7841, legal mean
  105.5902 (min 90, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key.
- **Extraction filter verified**: the same filter (serves_classes CONTAINS
  the class, sorted by priority, `s5_index key legal` lines) reproduces the
  published keys-8825.txt byte-exact from the published u61 children CSV
  (re-verified this session against the published blob, LF line endings).
- **Dual-service 2 keys**: 137746 (priority 114, first key, serves
  3822 + 9906) and 137785 (priority 122, second key, serves 3822 + 6961).
  137746 is pre-measured: published LOSS(2) two-impl in the closed 9906
  battery kit (n11-9906-battery-0410z-20261221: gate 3,392,319 / third
  3,930,241 @15M, registry row); this battery provides the fresh
  re-measurement (cross-check reference, not a pin). 137785's partner class
  6961 is u61 viable_rank 117, unclaimed; first cold-start for this key.

## Kit staging (machine sed from the closed 8825 kit)

- Kit staged from the published closed 8825 kit (0900z) by machine sed
  (8825 -> 3822). Engines are byte-identical, sha-pinned in-script and
  verified at staging against the published 8825 MANIFEST pins:
  jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...,
  k18.csv ece228430fce... (all match the published lineage pins; the six
  sed'd shell/python scripts were verified against the 8825 MANIFEST pins
  before sed).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- audit_3822.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-3822-battery-1150z.md (closure-time updates).
Claim: research/claims/2026-12-22-1150z-3822-battery-claim.md.
