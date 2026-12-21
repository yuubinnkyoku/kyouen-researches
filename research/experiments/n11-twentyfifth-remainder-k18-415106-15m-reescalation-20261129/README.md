# n11 25th selection tenth probe k18 415106 15M reescalation 2026-11-29

Kit of the 25th fresh closure-ladder-top selection's tenth probe
reescalation, declared single-owner publish-then-execute
(declaration commit 0dfd47f9, canonical copy at
research/log/2026-11-29-n11-k18-415106-15m-reescalation-declaration.md,
kit DECLARATION
research/experiments/n11-twentyfifth-remainder-k18-415106-15m-reescalation-20261129/DECLARATION.md
byte-identical to that canonical copy), escalating the new worklist
probe_order 1 row k18 (s5 index 415106, key 1152921504606848033:268435456,
legal 88, cost-unknown child of the serving class 12264 per the
published k17 adoption reaudit completion log 86883d63) at the 15M
exact-replay budget on head basis 5d4106a5...
(6,925/234/6,691, the k17 415105 15M head of record).

## Result (all MEASURED, fail-closed)

- **k18 resolves LOSS(2) at nodes 2,794,769 = 18.6% of the 15M
  budget.  This is the TENTH consecutive worklist-head row of the
  chain to resolve LOSS (k09, k10, k11, k12, k13, k14, k15, k16,
  k17, k18); WIN-stop did NOT fire (it is WIN-specific).**  Fresh
  post-publication C++ gate pair (pinned gate sources at commit
  154f3b7a: root 9193f5b6, residual micro 5976935d, quarantine
  2e36d694; zig 0.13.0 tarball d45312e6; zig c++ -std=c++20 -O2;
  binary rebuilt on this host, sha facd5eb8, host-dependent
  bookkeeping; fresh cold process per pass, --n=11 --memo=22
  --only=5 --exact-order=count): p1 = p2 = LOSS(2) nodes
  2,794,769 (wall_s 5/5), node-identical, raws byte-identical
  (04975a19ee7eca543a90d9f24e384f44cf2325e9ed48b3d0fbccd39581a98e12)
  and byte-identical to the disclosed scratch pair p1 = p2 - ZERO
  deviation on (legal, budget, result, nodes) and on the full raw
  bytes.  4 cold passes total on this host (scratch p1/p2, formal
  fresh gate pair p1/p2 via gate_runner.sh), all byte-identical
  04975a19.
  GATE-PASS 88,15000000,2,2794769 (scripts/gate_runner.sh,
  FAIL-closed, machine-adapted from the published k17 kit runner
  with the k18 evidence in the comment block).
- **Gate-binary calibration on this host BEFORE the k18 scratch:
  the rebuilt binary reproduces the published k17 raw node-exactly**
  (k17 input, budget 15M, replay row 88,15000000,2,3052694,
  matching the published k17 kit raws raws-at15m-k17-p1/p2.raw
  f9fbc1cc... on (legal, budget, result, nodes); this host's wall_s
  is 5 against the published 6 - wall_s is bookkeeping, not
  pinned).
- **Second-implementation corroboration (AMENDMENT, see
  DECLARATION): the published canonical third implementation
  third_impl.js (sha 08ea958f, republished in scripts/ for
  self-containment, byte-verified against the published k17
  reescalation kit script) agrees on the result.**  Fresh
  post-publication pair (--row=k18 --stones=5 --legal=88
  --lo=1152921504606848033 --hi=268435456 --cap=400000000
  --wallcap=260 --memo-power=22): p1 = p2 = LOSS(2), nodes
  3,206,199, expansions 1,825,665, ttOverwrites 66,792, quads
  95,670, wall_s 9.86 / 10.23, legalDerived 88 == legalIn, reason
  clean - identical passes on all node-level fields, and identical
  to the disclosed scratch passes (scratch wall_s 9.62 / 9.54, all
  node-level fields identical).  The jsreplay replica runner
  (sha 84585617) of the k09/k10 template is NOT republished
  anywhere in main and was NOT reconstructible in this environment;
  the node-exact determinism role is carried by the C++ gate pair,
  and the independent-implementation role by third_impl.js.
  Disclosed as an amendment before execution (inherited from the
  k11-k17 reescalation declarations).
- There is NO earlier stage-1 2M record for k18 (fresh selection
  row); this kit is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS), k11
  21.9% (third LOSS), k12 15.8% (fourth LOSS), k13 23.8% (fifth
  LOSS), k14 29.6% (sixth LOSS), k15 13.6% (seventh LOSS), k16
  25.4% (eighth LOSS), k17 20.4% (ninth LOSS), **k18 18.6% (tenth
  consecutive LOSS)**.

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT a
win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The
k18 LOSS row's canonical adoption effects (census deltas,
serving-class 12264 unknown_now 24 -> 23 expectation, ladder
membership, and the MEASURED owner union of s5 415106 to be
recomputed at the frozen graph - see the k11 reaudit ERRATUM for
the precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
