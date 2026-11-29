# n11 25th selection eleventh probe k19 415107 15M reescalation 2026-11-29

Kit of the 25th fresh closure-ladder-top selection's eleventh probe
reescalation, declared single-owner publish-then-execute
(declaration commit a3c53165, canonical copy at
research/log/2026-11-29-n11-k19-415107-15m-reescalation-declaration.md,
kit DECLARATION
research/experiments/n11-twentyfifth-remainder-k19-415107-15m-reescalation-20261129/DECLARATION.md
byte-identical to that canonical copy), escalating the new worklist
probe_order 1 row k19 (s5 index 415107, key 1152921504606848033:4,
legal 87, cost-unknown child of the serving class 12264 per the
published k18 adoption reaudit completion log de0d3cf2) at the 15M
exact-replay budget on head basis 0efa02ca...
(6,926/234/6,692, the k18 415106 15M head of record).

## Result (all MEASURED, fail-closed)

- **k19 resolves LOSS(2) at nodes 2,543,598 = 17.0% of the 15M
  budget.  This is the ELEVENTH consecutive worklist-head row of the
  chain to resolve LOSS (k09, k10, k11, k12, k13, k14, k15, k16,
  k17, k18, k19); WIN-stop did NOT fire (it is WIN-specific).**
  Fresh post-publication C++ gate pair (pinned gate sources at
  commit 154f3b7a: root 9193f5b6, residual micro 5976935d,
  quarantine 2e36d694; zig 0.13.0 tarball d45312e6; zig c++
  -std=c++20 -O2; binary rebuilt on this host, sha e7dd2e11,
  host-dependent bookkeeping; fresh cold process per pass, --n=11
  --memo=22 --only=5 --exact-order=count): p1 = p2 = LOSS(2) nodes
  2,543,598 (wall_s 4/4), node-identical, raws byte-identical
  (dbe1d3dd034bb1e058921e9aeddcb1c05b6bbd69d5ec7006a4470bd09398b3ce)
  and node-identical to the disclosed scratch pair p1 = p2 - ZERO
  deviation on (legal, budget, result, nodes); the fresh pair and
  the scratch pair differ ONLY in the wall_s bookkeeping field
  (fresh 4/4, scratch 5/5, a wall_s-straddling pair like k16's,
  disclosed).  4 cold passes total on this host (scratch p1/p2,
  formal fresh gate pair p1/p2 via gate_runner.sh), all
  node-identical.
  GATE-PASS 87,15000000,2,2543598 (scripts/gate_runner.sh,
  FAIL-closed, machine-adapted from the published k18 kit runner
  with the k19 evidence in the comment block).
- **Gate-binary calibration on this host BEFORE the k19 scratch:
  the rebuilt binary reproduces the published k18 raw node-exactly**
  (k18 input, budget 15M, replay row 88,15000000,2,2794769,
  matching the published k18 kit raws raws-at15m-k18-p1/p2.raw
  04975a19... on (legal, budget, result, nodes); this host's wall_s
  is 5 against the published 5 - wall_s is bookkeeping, not
  pinned).
- **Second-implementation corroboration (AMENDMENT, see
  DECLARATION): the published canonical third implementation
  third_impl.js (sha 08ea958f, republished in scripts/ for
  self-containment, byte-verified against the published k18
  reescalation kit script) agrees on the result.**  Fresh
  post-publication pair (--row=k19 --stones=5 --legal=87
  --lo=1152921504606848033 --hi=4 --cap=400000000
  --wallcap=260 --memo-power=22): p1 = p2 = LOSS(2), nodes
  2,889,644, expansions 1,727,390, ttOverwrites 29,038, quads
  95,670, wall_s 9.00 / 8.98, legalDerived 87 == legalIn, reason
  clean - identical passes on all node-level fields, and identical
  to the disclosed scratch passes (scratch wall_s 9.21 / 9.17, all
  node-level fields identical).  The jsreplay replica runner
  (sha 84585617) of the k09/k10 template is NOT republished
  anywhere in main and was NOT reconstructible in this environment;
  the node-exact determinism role is carried by the C++ gate pair,
  and the independent-implementation role by third_impl.js.
  Disclosed as an amendment before execution (inherited from the
  k11-k18 reescalation declarations).
- There is NO earlier stage-1 2M record for k19 (fresh selection
  row); this kit is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS), k11
  21.9% (third LOSS), k12 15.8% (fourth LOSS), k13 23.8% (fifth
  LOSS), k14 29.6% (sixth LOSS), k15 13.6% (seventh LOSS), k16
  25.4% (eighth LOSS), k17 20.4% (ninth LOSS), k18 18.6% (tenth
  LOSS), **k19 17.0% (eleventh consecutive LOSS)**.

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT a
win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The
k19 LOSS row's canonical adoption effects (census deltas,
serving-class 12264 unknown_now 23 -> 22 expectation, ladder
membership, and the MEASURED owner union of s5 415107 to be
recomputed at the frozen graph - see the k11 reaudit ERRATUM for
the precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners included): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.
