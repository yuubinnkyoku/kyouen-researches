# n11 25th selection ninth probe k17 415105 15M reescalation 2026-11-29

Kit of the 25th fresh closure-ladder-top selection's ninth probe
reescalation, declared single-owner publish-then-execute
(declaration commit 98663118, canonical copy at
research/log/2026-11-29-n11-k17-415105-15m-reescalation-declaration.md,
kit DECLARATION
research/experiments/n11-twentyfifth-remainder-k17-415105-15m-reescalation-20261129/DECLARATION.md
byte-identical to that canonical copy), escalating the new worklist
probe_order 1 row k17 (s5 index 415105, key 1152921504606848033:8192,
legal 88, cost-unknown child of the serving class 12264 per the
published k16 adoption reaudit completion log 57e4b7b4) at the 15M
exact-replay budget on head basis a0aeb868...
(6,924/234/6,690, the k16 415104 15M head of record).

## Result (all MEASURED, fail-closed)

- **k17 resolves LOSS(2) at nodes 3,052,694 = 20.4% of the 15M
  budget.  This is the NINTH consecutive worklist-head row of the
  chain to resolve LOSS (k09, k10, k11, k12, k13, k14, k15, k16,
  k17); WIN-stop did NOT fire (it is WIN-specific).**  Fresh
  post-publication C++ gate pair (pinned gate sources at commit
  154f3b7a: root 9193f5b6, residual micro 5976935d, quarantine
  2e36d694; zig 0.13.0 tarball d45312e6; zig c++ -std=c++20 -O2;
  binary rebuilt on this host, sha 63bc69a4, host-dependent
  bookkeeping; fresh cold process per pass, --n=11 --memo=22
  --only=5 --exact-order=count): p1 = p2 = LOSS(2) nodes
  3,052,694 (wall_s 6/6), node-identical, raws byte-identical
  (f9fbc1cc3be8f525b79f233f369b5814f07edf60d2f5108b26175f81e759378d)
  and byte-identical to the disclosed scratch pair p1 = p2 - ZERO
  deviation on (legal, budget, result, nodes) and on the full raw
  bytes.  4 cold passes total on this host (scratch p1/p2, formal
  fresh gate pair p1/p2 via gate_runner.sh), all byte-identical
  f9fbc1cc (like k15's chain, k16's wall_s-straddling scratch pair
  did not recur).
  GATE-PASS 88,15000000,2,3052694 (scripts/gate_runner.sh,
  FAIL-closed, machine-adapted from the published k16 kit runner
  with the k17 evidence in the comment block).
- **Gate-binary calibration on this host BEFORE the k17 scratch:
  the rebuilt binary reproduces the published k16 raw exactly**
  (k16 input, budget 15M, GATE-PASS 85,15000000,2,3816042, raw
  byte-identical
  63b0b011759e0f85076b88565a5bf205c87dd9945e3ff805fff0cfa4dbf77a4b
  including the wall_s 8 field, matching the published k16 kit raws
  raws-at15m-k16-p1/p2.raw).
- **Second-implementation corroboration (AMENDMENT, see
  DECLARATION): the published canonical third implementation
  third_impl.js (sha 08ea958f, republished in scripts/ for
  self-containment, byte-verified against the published k16
  reescalation kit script) agrees on the result.**  Fresh
  post-publication pair (--row=k17 --stones=5 --legal=88
  --lo=1152921504606848033 --hi=8192 --cap=400000000 --wallcap=260
  --memo-power=22): p1 = p2 = LOSS(2), nodes 3,513,901,
  expansions 1,980,524, ttOverwrites 127,587, quads 95,670,
  wall_s 11.54 / 11.61, legalDerived 88 == legalIn, reason clean -
  identical passes on all node-level fields, and identical to the
  disclosed scratch passes (scratch wall_s 11.49 / 11.59, third
  scratch pass 11.57, all node-level fields identical).  The
  jsreplay replica runner (sha 84585617) of the k09/k10 template
  is NOT republished anywhere in main and was NOT reconstructible
  in this environment; the node-exact determinism role is carried
  by the C++ gate pair, and the independent-implementation role
  by third_impl.js.  Disclosed as an amendment before execution
  (inherited from the k11-k16 reescalation declarations).
- There is NO earlier stage-1 2M record for k17 (fresh selection
  row); this kit is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS), k11
  21.9% (third LOSS), k12 15.8% (fourth LOSS), k13 23.8% (fifth
  LOSS), k14 29.6% (sixth LOSS), k15 13.6% (seventh LOSS), k16
  25.4% (eighth LOSS), **k17 20.4% (ninth consecutive LOSS)**.

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT
a win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The
k17 LOSS row's canonical adoption effects (census deltas,
serving-class 12264 unknown_now 25 -> 24 expectation, ladder
membership, and the MEASURED owner union of s5 415105 to be
recomputed at the frozen graph - see the k11 reaudit ERRATUM for
the precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
