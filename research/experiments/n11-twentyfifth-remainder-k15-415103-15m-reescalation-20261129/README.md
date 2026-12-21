# n11 25th selection seventh probe k15 415103 15M reescalation 2026-11-29

Kit of the 25th fresh closure-ladder-top selection's seventh probe
reescalation, declared single-owner publish-then-execute
(declaration commit 1786518f, canonical copy at
research/declarations/n11-twentyfifth-remainder-k15-415103-15m-reescalation-20261129.md,
kit DECLARATION
research/experiments/n11-twentyfifth-remainder-k15-415103-15m-reescalation-20261129/DECLARATION.md,
HEAD pin 6cc949b0), escalating the new worklist probe_order 1
row k15 (s5 index 415103, key 1152921504623625249:0, legal 78,
cost-unknown child of the serving class 12264 per the published
k14 adoption reaudit kit 4d58ff6c, completion log 2c57dcdf) at the
15M exact-replay budget on head basis 2aa66d04... (6,922/234/6,688,
the k14 415102 15M head of record).

## Result (all MEASURED, fail-closed)

- **k15 resolves LOSS(2) at nodes 2,042,919 = 13.6% of the 15M
  budget.  This is the SEVENTH consecutive worklist-head row of the
  chain to resolve LOSS (k09, k10, k11, k12, k13, k14, k15);
  WIN-stop did NOT fire (it is WIN-specific).**  Fresh
  post-publication C++ gate pair (pinned gate sources at commit
  154f3b7a: root 9193f5b6, residual micro 5976935d, quarantine
  2e36d694; zig 0.13.0 tarball d45312e6; zig c++ -std=c++20 -O2;
  binary rebuilt on this host, sha 2a36a50b, host-dependent
  bookkeeping; fresh cold process per pass, --n=11 --memo=22
  --only=5 --exact-order=count): p1 = p2 = LOSS(2) nodes 2,042,919
  (wall_s 4/4), node-identical, raws byte-identical
  (e12483edb86f63d2df29488b127f46539c387ab2cf3ca2c94c39062ba9b5901b)
  and byte-identical to the disclosed scratch pair - ZERO
  deviation on (legal, budget, result, nodes).  4 cold passes
  total on this host (scratch p1/p2, formal fresh gate pair
  p1/p2 via gate_runner.sh), ALL byte-identical e12483ed.
  GATE-PASS 78,15000000,2,2042919 (scripts/gate_runner.sh,
  FAIL-closed, machine-adapted from the published k14 kit runner
  011dc188 with a byte-identical body).
- **Gate-binary calibration on this host BEFORE the k15 scratch:
  the rebuilt binary reproduces the published k14 raw exactly**
  (k14 input, budget 15M, GATE-PASS 92,15000000,2,4440435, raws
  byte-identical
  460945906b9db8947281096eea4c980d910e9740562be95b2105933e7855988a
  on both passes, matching the published k14 kit raws raws-at15m-k14-p1/p2.raw).
- **Second-implementation corroboration (AMENDMENT, see
  DECLARATION): the published canonical third implementation
  third_impl.js (sha 08ea958f, republished in scripts/ for
  self-containment, byte-verified against the published k14
  reescalation kit script) agrees on the result.**  Fresh
  post-publication pair (--row=k15 --stones=5 --legal=78
  --lo=1152921504623625249 --hi=0 --cap=400000000 --wallcap=260
  --memo-power=22): p1 = p2 = LOSS(2), nodes 2,308,800,
  expansions 1,417,116, ttOverwrites 3,855, quads 95,670,
  wall_s 7.82 / 7.72, legalDerived 78 == legalIn, reason clean -
  identical passes on all node-level fields, and identical to the
  disclosed scratch passes (scratch wall_s 7.75 / 7.76, third
  scratch pass 7.67, all node-level fields identical).  The
  jsreplay replica runner (sha 84585617) of the k09/k10 template
  is NOT republished anywhere in main and was NOT reconstructible
  in this environment; the node-exact determinism role is carried
  by the C++ gate pair, and the independent-implementation role
  by third_impl.js.  Disclosed as an amendment before execution
  (inherited from the k11-k14 reescalation declarations).
- There is NO earlier stage-1 2M record for k15 (fresh selection
  row); this kit is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS), k11
  21.9% (third LOSS), k12 15.8% (fourth LOSS), k13 23.8% (fifth
  LOSS), k14 29.6% (sixth LOSS), **k15 13.6% (seventh consecutive
  LOSS)**.

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT
a win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The
k15 LOSS row's canonical adoption effects (census deltas,
serving-class 12264 unknown_now 27 -> 26 expectation, ladder
membership, and the MEASURED owner union of s5 415103 to be
recomputed at the frozen graph - see the k11 reaudit ERRATUM for
the precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
