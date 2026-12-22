# n11 class-8825 battery (0900z, 2026-12-22): the first u61-band class -- u60 band
exhausted (109/109 claimed, 31157 closed), next unclaimed fail-closed queue item
viable_rank 110 = 8825@61 (groups_served 4), 61-key STOP_AT_WIN battery under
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

The published u60 band scan (0040z kit) is fully claimed: all 109 class
indices verified present in the claims listing, band tail 31157 closed by
0750z (STOP_AT_WIN 8/60, WIN child 907132, cross-host node-exact verified
by the 0900z xcheck kit). The u61 band scan (0900z kit,
n11-next-bracket-r6-u61-bandscan-0900z-20261222) extends the same frozen
r6 extraction to unknown_now <= 61: 138 classes, 29 new at exactly 61.
All 29 new classes verified unclaimed against the claims listing; the
queue head is **viable_rank 110 = 8825@61 (groups_served 4)**. This kit
is the from-scratch class-8825 battery.

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 39512..313425, legal
  mean 104.5574 (min 90, max 113), 0 duplicate s5_index, 0 duplicate
  key, 0 winchild key (the 1500z WIN child serves 8816 only).
- **Extraction filter verified**: the same filter (serves_classes
  CONTAINS the class, sorted by priority, `s5_index key legal` lines)
  reproduces the published keys-31157.txt byte-exact from the published
  u60 children CSV (contains-semantics is required: 31157's dual-service
  keys 916088/896882 serve 2 classes and an equals-filter drops them).
- **Dual-service 1 key: 313367 (priority 39512, first key)**, serves
  8816 + 8825. Partner 8816 is the winchild class; the 1500z 8816
  winchild measurement kit session-recorded 313367 as verdict 2 (LOSS)
  gate pp1 nodes 2,870,440 with evidence_status "session-recorded, raws
  lost, re-measurement pending". This battery provides the pending
  re-measurement (first cold-start under this lineage; the
  session-recorded node count is a cross-check reference, not a pin).

## Kit staging (machine sed from the closed 31157 kit)

- Kit staged from the published closed 31157 kit (0750z) by machine sed
  (31157 -> 8825) plus the /60 -> /61 slice-end fix (this class has 61
  keys). Engines are byte-identical, sha-pinned in-script and verified
  at staging: jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...,
  k18.csv ece228430fce... (all match the published lineage pins).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- audit_8825.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-8825-battery-0900z.md (closure-time updates).
Claim: research/claims/2026-12-22-0900z-8825-battery-claim.md.
