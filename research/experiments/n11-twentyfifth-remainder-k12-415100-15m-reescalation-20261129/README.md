# n11 25th selection fourth probe k12 415100 15M reescalation 2026-11-29

Kit of the 25th fresh closure-ladder-top selection's fourth probe
reescalation, declared single-owner publish-then-execute
(declaration commit dc4347ed, kit DECLARATION
research/experiments/n11-twentyfifth-remainder-k12-415100-15m-reescalation-20261129/DECLARATION.md,
HEAD pin 6c135cf2), escalating the new worklist probe_order 1
row k12 (s5 index 415100, key 1152921504606852129:0, legal 78,
cost-unknown child of the serving class 12264 per the published
k11 adoption reaudit kit 2c261504, completion log d7e36ac8) at the
15M exact-replay budget on head basis dd36b1df... (6,919/234/6,685,
the k11 415099 15M head of record).

## Result (all MEASURED, fail-closed)

- **k12 resolves LOSS(2) at nodes 2,367,729 = 15.8% of the 15M
  budget.  This is the FOURTH consecutive worklist-head row of the
  chain to resolve LOSS (k09, k10, k11, k12); WIN-stop did NOT fire
  (it is WIN-specific).**  Fresh post-publication C++ gate pair
  (pinned gate sources at commit 154f3b7a: root 9193f5b6, residual
  micro 5976935d, quarantine 2e36d694; zig 0.13.0 tarball d45312e6;
  zig c++ -std=c++20 -O2; binary rebuilt on this host, sha
  451ab641, byte-identical to the standing host binary; fresh cold
  process per pass, --n=11 --memo=22 --only=5 --exact-order=count):
  p1 = p2 = LOSS(2) nodes 2,367,729 (wall_s 4/4), node-identical,
  raws byte-identical (e317c1e0...) and byte-identical to the
  disclosed scratch pair - ZERO deviation on (legal, budget,
  result, nodes).  GATE-PASS 78,15000000,2,2367729
  (scripts/gate_runner.sh, FAIL-closed, machine-adapted from the
  published k11 kit runner 0caa4260 with a byte-identical body).
- **Second-implementation corroboration (AMENDMENT, see
  DECLARATION): the published canonical third implementation
  third_impl.js (sha 08ea958f, republished in scripts/ for
  self-containment, byte-verified against the published k11
  reescalation kit script) agrees on the result.**  Fresh
  post-publication pair (--row=k12 --stones=5 --legal=78
  --lo=1152921504606852129 --hi=0 --cap=400000000 --wallcap=260
  --memo-power=22): p1 = p2 = LOSS(2), nodes 2,697,131,
  expansions 1,618,196, ttOverwrites 15,303, quads 95,670,
  wall_s 8.25 / 8.26, legalDerived 78 == legalIn, reason clean -
  identical passes on all node-level fields, and identical to the
  disclosed scratch pair (wall_s differs only: scratch 8.38/8.35).
  The jsreplay replica runner (sha 84585617) of the k09/k10
  template is NOT republished anywhere in main and was NOT
  reconstructible in this environment; the node-exact determinism
  role is carried by the C++ gate pair, and the
  independent-implementation role by third_impl.js.  Disclosed as
  an amendment before execution (inherited from the k11
  reescalation declaration).
- There is NO earlier stage-1 2M record for k12 (fresh selection
  row); this kit is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second LOSS), k11
  21.9% (third LOSS), **k12 15.8% (fourth consecutive LOSS)**.

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT
a win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The
k12 LOSS row's canonical adoption effects (census deltas,
serving-class 12264 unknown_now 30 -> 29 expectation, ladder
membership, and the MEASURED owner union of s5 415100 to be
recomputed at the frozen graph - see the k11 reaudit ERRATUM for
the precedent) MUST be pre-measured fresh at the then-current head
before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
