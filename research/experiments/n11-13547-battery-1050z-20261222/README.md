# n11 class-13547 battery (1050z, 2026-12-22): the second u61-band class -- 8825
(viable_rank 110) closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954), next
unclaimed fail-closed queue item viable_rank 111 = 13547@61 (groups_served 4),
61-key STOP_AT_WIN battery under the n11 lane protocol (long-lane)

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
exactly 61. The band head 8825@61 (viable_rank 110) was staked and closed by
the 0900z session (STOP_AT_WIN terminal 7/61, WIN child 309954, cross-battery
dual re-measurement 313367 included). The next unclaimed queue item is
**viable_rank 111 = 13547@61 (groups_served 4)**, verified unclaimed against
the claims listing this session. This kit is the from-scratch class-13547
battery.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 3627..7131, legal
  mean 106.59 (min 90, max 113), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key, **0 dual-service keys** (all 61 keys serve 13547 only;
  unlike the 8825 battery there is no cross-class partner re-measurement
  embedded in this battery).
- **Extraction filter verified**: the same filter (serves_classes
  CONTAINS the class token, sorted by priority, `s5_index key legal` lines)
  reproduces the published keys-8825.txt byte-exact from the published
  u61 children CSV (9th consecutive lineage verification; token-membership
  semantics on the space-separated serves_classes field).

## Kit staging (machine sed from the closed 8825 kit)

- Kit staged from the published closed 8825 kit (0900z) by machine sed
  (8825 -> 13547). The slice-end count is /61 unchanged (this class also
  has 61 keys). Engines are byte-identical, sha-pinned in-script and
  verified at staging: jsreplay.js 845856175d3c..., third_impl.js
  08ea958ff59c..., k18.csv ece228430fce... (all match the published
  lineage pins).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- audit_13547.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-13547-battery-1050z.md (closure-time updates).
Claim: research/claims/2026-12-22-1050z-13547-battery-claim.md.
