# n11 25th selection fifth probe k13 415101 15M reescalation 2026-11-29

Kit of the 25th fresh closure-ladder-top selection's fifth probe
reescalation, declared single-owner publish-then-execute
(declaration commit 99adbc35, kit DECLARATION
research/experiments/n11-twentyfifth-remainder-k13-415101-15m-reescalation-20261129/DECLARATION.md,
HEAD pin 412c81a1), escalating the new worklist probe_order 1
row k13 (s5 index 415101, key 1152921504611042337:0, legal 87,
cost-unknown child of the serving class 12264 per the published
k12 adoption reaudit kit 5b6307d9, completion log c0180efd) at the
15M exact-replay budget on head basis ad76f552... (6,920/234/6,686,
the k12 415100 15M head of record).

## Result (all MEASURED, fail-closed)

- **k13 resolves LOSS(2) at nodes 3,565,863 = 23.8% of the 15M
  budget.  This is the FIFTH consecutive worklist-head row of the
  chain to resolve LOSS (k09, k10, k11, k12, k13); WIN-stop did
  NOT fire (it is WIN-specific).**  Fresh post-publication C++
  gate pair (pinned gate sources at commit 154f3b7a: root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694; zig
  0.13.0 tarball d45312e6; zig c++ -std=c++20 -O2; binary
  rebuilt on this host, sha 1529307f, host-dependent bookkeeping;
  fresh cold process per pass, --n=11 --memo=22 --only=5
  --exact-order=count): p1 = p2 = LOSS(2) nodes 3,565,863
  (wall_s 7/7), node-identical, raws byte-identical (dddafcc2...)
  and byte-identical to the disclosed scratch pair - ZERO
  deviation on (legal, budget, result, nodes).  4 cold passes
  total on this host (scratch p1/p2, formal fresh gate pair
  p1/p2 via gate_runner.sh), ALL byte-identical dddafcc2.
  GATE-PASS 87,15000000,2,3565863 (scripts/gate_runner.sh,
  FAIL-closed, machine-adapted from the published k12 kit runner
  e1bf44b4 with a byte-identical body).
- **Second-implementation corroboration (AMENDMENT, see
  DECLARATION): the published canonical third implementation
  third_impl.js (sha 08ea958f, republished in scripts/ for
  self-containment, byte-verified against the published k12
  reescalation kit script) agrees on the result.**  Fresh
  post-publication pair (--row=k13 --stones=5 --legal=87
  --lo=1152921504611042337 --hi=0 --cap=400000000 --wallcap=260
  --memo-power=22): p1 = p2 = LOSS(2), nodes 4,131,156,
  expansions 2,271,027, ttOverwrites 355,215, quads 95,670,
  wall_s 12.91 / 12.65, legalDerived 87 == legalIn, reason clean -
  identical passes on all node-level fields, and identical to the
  disclosed scratch passes (scratch wall_s 12.47 / 12.70, third
  scratch pass 12.50, all node-level fields identical).  The
  jsreplay replica runner (sha 84585617) of the k09/k10 template
  is NOT republished anywhere in main and was NOT reconstructible
  in this environment; the node-exact determinism role is carried
  by the C++ gate pair, and the independent-implementation role
  by third_impl.js.  Disclosed as an amendment before execution
  (inherited from the k11/k12 reescalation declarations).
- There is NO earlier stage-1 2M record for k13 (fresh selection
  row); this kit is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS),
  k11 21.9% (third LOSS), k12 15.8% (fourth LOSS), **k13 23.8%
  (fifth consecutive LOSS)**.

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT
a win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The
k13 LOSS row's canonical adoption effects (census deltas,
serving-class 12264 unknown_now 29 -> 28 expectation, ladder
membership, and the MEASURED owner union of s5 415101 to be
recomputed at the frozen graph - see the k11 reaudit ERRATUM for
the precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
