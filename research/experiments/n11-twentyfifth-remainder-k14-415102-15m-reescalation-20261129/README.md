# n11 25th selection sixth probe k14 415102 15M reescalation 2026-11-29

Kit of the 25th fresh closure-ladder-top selection's sixth probe
reescalation, declared single-owner publish-then-execute
(declaration commit 87f0b47b, canonical copy relocated by commit
f06249a4 to research/log/2026-11-29-n11-k14-415102-15m-reescalation-declaration.md,
kit DECLARATION
research/experiments/n11-twentyfifth-remainder-k14-415102-15m-reescalation-20261129/DECLARATION.md,
HEAD pin 2aba4a10), escalating the new worklist probe_order 1
row k14 (s5 index 415102, key 1152921504615236641:0, legal 92,
cost-unknown child of the serving class 12264 per the published
k13 adoption reaudit kit c21f2a67, completion log 2aba4a10) at the
15M exact-replay budget on head basis a53b5863... (6,921/234/6,687,
the k13 415101 15M head of record).

## Result (all MEASURED, fail-closed)

- **k14 resolves LOSS(2) at nodes 4,440,435 = 29.6% of the 15M
  budget.  This is the SIXTH consecutive worklist-head row of the
  chain to resolve LOSS (k09, k10, k11, k12, k13, k14); WIN-stop did
  NOT fire (it is WIN-specific).**  Fresh post-publication C++
  gate pair (pinned gate sources at commit 154f3b7a: root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694; zig
  0.13.0 tarball d45312e6; zig c++ -std=c++20 -O2; binary
  rebuilt on this host, sha 1529307f, host-dependent bookkeeping;
  fresh cold process per pass, --n=11 --memo=22 --only=5
  --exact-order=count): p1 = p2 = LOSS(2) nodes 4,440,435
  (wall_s 9/9), node-identical, raws byte-identical
  (460945906b9db8947281096eea4c980d910e9740562be95b2105933e7855988a)
  and byte-identical to the disclosed scratch pair - ZERO
  deviation on (legal, budget, result, nodes).  4 cold passes
  total on this host (scratch p1/p2, formal fresh gate pair
  p1/p2 via gate_runner.sh), ALL byte-identical 46094590.
  GATE-PASS 92,15000000,2,4440435 (scripts/gate_runner.sh,
  FAIL-closed, machine-adapted from the published k13 kit runner
  554a0f75 with a byte-identical body).
- **Second-implementation corroboration (AMENDMENT, see
  DECLARATION): the published canonical third implementation
  third_impl.js (sha 08ea958f, republished in scripts/ for
  self-containment, byte-verified against the published k13
  reescalation kit script) agrees on the result.**  Fresh
  post-publication pair (--row=k14 --stones=5 --legal=92
  --lo=1152921504615236641 --hi=0 --cap=400000000 --wallcap=260
  --memo-power=22): p1 = p2 = LOSS(2), nodes 5,168,826,
  expansions 2,897,660, ttOverwrites 1,064,701, quads 95,670,
  wall_s 16.31 / 16.61, legalDerived 92 == legalIn, reason clean -
  identical passes on all node-level fields, and identical to the
  disclosed scratch passes (scratch wall_s 16.45 / 16.27, third
  scratch pass 16.79, all node-level fields identical).  The
  jsreplay replica runner (sha 84585617) of the k09/k10 template
  is NOT republished anywhere in main and was NOT reconstructible
  in this environment; the node-exact determinism role is carried
  by the C++ gate pair, and the independent-implementation role
  by third_impl.js.  Disclosed as an amendment before execution
  (inherited from the k11/k12/k13 reescalation declarations).
- There is NO earlier stage-1 2M record for k14 (fresh selection
  row); this kit is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS),
  k11 21.9% (third LOSS), k12 15.8% (fourth LOSS), k13 23.8%
  (fifth LOSS), **k14 29.6% (sixth consecutive LOSS)**.

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT
a win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The
k14 LOSS row's canonical adoption effects (census deltas,
serving-class 12264 unknown_now 28 -> 27 expectation, ladder
membership, and the MEASURED owner union of s5 415102 to be
recomputed at the frozen graph - see the k11 reaudit ERRATUM for
the precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
