# n11 class-3610 battery (0900z, 2026-12-22): second u61-band class of this session -- u60 band
exhausted (109/109 claimed), 8825 closed (rank 110, STOP_AT_WIN 7/61 WIN child 309954),
13547 staked by 1050z (rank 111); next unclaimed fail-closed queue item
viable_rank 112 = 3610@61 (groups_served 3), 61-key STOP_AT_WIN battery under
the n11 lane protocol (long-lane)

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
at exactly 61. Consumption order is viable_rank: 8825 (rank 110) was closed
by this session (STOP_AT_WIN 7/61, WIN child 309954, closure claim 055351bd);
13547 (rank 111) is staked and kitted by the 1050z session (claim 662eed36,
kit 1cefb8c8). The citation-closable classes 26782/7486/9435 (u61
winchild-citation audit kit 005b1370) and 31765/26779/29201/12253 (u62,
published-winchild registry kit febeb298) are adjudication-pending and are
not skipped. This kit is the from-scratch class-3610 battery
(viable_rank 112, groups_served 3).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 110..7837, legal
  mean 105.3443 (min 90, max 113), 0 duplicate s5_index, 0 duplicate
  key, 0 winchild key (contains_1500z_winchild_key = 0 in the bandscan).
- **Extraction filter verified**: the same filter (serves_classes
  CONTAINS the class, sorted by priority, `s5_index key legal` lines)
  reproduces the published keys-8825.txt byte-exact from the published
  u61 children CSV (re-verified this session; contains-semantics is
  required for dual-service keys).
- **Dual-service 3 keys**: 127163 (serves 3610 + 6532, priority 110,
  first key), 127130 (3610 + 9710), 127134 (3610 + 12249). Partner
  classes 6532 (u60 rank 101) and 12249 (u57 band) are claimed/closed
  elsewhere; 9710 is a new@61 class (viable_rank 122).
- **Pre-measured 1 key: 127134** (serves 3610 + 12249). The closed
  12249 battery kit (n11-12249-battery-1140z-20261219) published it as
  verdict 2 (LOSS) two-impl @15M: gate 3,752,154 / third 4,321,316.
  This battery re-measures it fresh-cold; the published row is a
  cross-check reference, not a pin.

## Kit staging (machine sed from the closed 8825 kit)

- Kit staged from the published closed 8825 kit (0900z, this session)
  by machine sed (8825 -> 3610). Engines are byte-identical,
  sha-pinned in-script and verified at staging: jsreplay.js
  845856175d3c..., third_impl.js 08ea958ff59c..., k18.csv
  ece228430fce... (all match the published lineage pins).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes
  @15M; 4/4 INDET -> 30M battery b1..b4; third A/B pair at the
  resolving cap; third INDET at cap -> A30/B30 @30M escalation;
  STOP_AT_WIN honored by the launch loop (post-stop in-flight
  completions are disclosed at closure per convention).
- audit_3610.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Status

- OPEN at publication (claim staked, kit published, measurement in
  flight). Checkpoints (raw slices) are published as keys complete;
  closure follows the 8825 pattern (verdict CSV + merged raws +
  k18cal END + audit + closure claim + session log).
