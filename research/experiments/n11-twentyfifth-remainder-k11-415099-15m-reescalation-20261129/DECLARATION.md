# Declaration: n11 25th selection third probe k11 415099 15M reescalation (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh post-publication solver runs of this Part.  Any
parallel lane must not run the k11 reescalation until this Part's
completion log appears.  Declaration HEAD pin:
07ccccf989fa16d06557cedf1395e567ece0c599 (re-fetched immediately
before this push; the fast-lane ag2q primepower declaration is
path-independent of this Part).

## Scope

Third 15M-budget exact-replay escalation probe of the 25th fresh
closure-ladder-top selection.  Probe k11 = the new worklist
probe_order 1 row after the k10 canonical LOSS-row adoption = s5
index 415099, key 1152921504606856225:0, legal 91, a cost-unknown
child of the serving class 12264 (ladder rank 1, unknown_now 31
after the k10 adoption), exactly as pinned by the published k10
adoption reaudit (worklist 64,237 -> 64,236; new worklist head s5
415099, key 1152921504606856225:0, legal 91; reaudit kit fef94632,
completion log a166d087).  There is NO earlier stage-1 2M record
for k11 (fresh selection row); the fresh pairs of this Part are the
first published record for this row.  Head basis of this Part:
4dced109... (6,918 rows WIN 234 / LOSS 6,684, k10 415098 15M
canonical adoption kit 57b1a7fa, completion log b7373876);
concurrently-owned lanes may move the head in parallel -
path-independent of this Part.

## AMENDMENT (protocol deviation, disclosed before execution)

The k09/k10 reescalation template used a jsreplay replica pair
(runner sha 84585617) as the node-exact primary implementation.
That runner is NOT reconstructible in this execution environment:
it is sha-pinned in every published kit MANIFEST of this chain and
explicitly NOT republished as a tracked file in main (verified
against the k05/k06/k07/k08/k09/k10 kit MANIFESTs, each stating
NOT republished here, and against the main file index).  This Part
therefore replaces the jsreplay pair with the published canonical
third implementation third_impl.js (sha 08ea958f, byte-verified on
this host against the published k07 thirdimpl kit script and
republished inside this Part's kit for self-containment).  The
division of labor in this Part:

- C++ scrutiny gate (pinned sources at commit 154f3b7a: root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694; zig 0.13.0
  tarball d45312e6; zig c++ -std=c++20 -O2): the node-exact
  2-pass fresh cold determinism implementation (GATE-PASS
  acceptance pinned to the published raw).
- third_impl.js: the independent second implementation,
  result-level corroboration (its node counts differ from the C++
  df-pn gate by design; identical passes required on (result,
  nodes, expansions, ttOverwrites, quads)).

Both were run as pre-declaration scratch pairs and both are
re-run fresh post-publication.  If a later lane republishes the
jsreplay runner, this amendment should be superseded.

## Pre-declaration scratch (disclosed)

- C++ scrutiny gate pair (gate binary built from the pinned gate
  sources at commit 154f3b7a, zig 0.13.0 d45312e6, zig c++
  -std=c++20 -O2; --n=11 --memo=22 --only=5 --exact-order=count,
  fresh cold process per pass, budget 15,000,000): p1 = p2 =
  LOSS(2), nodes 3,288,564, wall_s 6 / 6, raws byte-identical
  (af90905e... both, wall_s included).
- third_impl.js pair (sha 08ea958f, --row=k11 --stones=5 --legal=91
  --lo=1152921504606856225 --hi=0 --cap=400000000 --wallcap=260
  --memo-power=22, two independent fresh runs): p1 = p2 =
  LOSS(2), nodes 3,811,931, expansions 2,131,491,
  ttOverwrites 211,267, quads 95,670, wall_s 11.40 / 11.41,
  legalDerived 91 == legalIn, reason clean.
- 2-implementation LOSS agreement on the result; k11 resolved at
  nodes 3,288,564 (C++ gate) = 21.9% of the 15M budget (chain so
  far: k01 36.4% @50M-budget lane, k02 53.6%, k03 17.3%, k04 99.0%,
  k05 73.1%, k06 16.9%, k07 31.3%, k08 14.9%, k09 15.8% first LOSS,
  k10 25.2% second LOSS); recorded as an experiment fact, not a
  prediction about any later row.

## Third consecutive worklist-head LOSS

k01-k08 all resolved WIN(1) and were adopted as WIN rows.  k09 was
the FIRST worklist-head row of this chain to resolve LOSS(2), k10
the SECOND, k11 is the THIRD consecutive worklist-head row to
resolve LOSS(2) at the 15M budget.  This is an experiment fact about
ONE s5 position; it is NOT a verdict for the serving class 12264,
NOT a win-hit, and NOT a coverage event: a resolved LOSS child
removes one unknown from the census without excluding any owner
class (LOSS rows do not drive owner-class exclusion in the
update8/refresh machinery).  WIN-stop did NOT fire (it is
WIN-specific); the k11 LOSS row's canonical adoption effects
(census unknown/loss-known deltas, serving-class 12264 unknown_now
31 -> 30 expectation, ladder membership) MUST be pre-measured fresh
at the then-current head before any adoption declaration.

## Pre-registered expected values (SSOT = the fresh runs)

- Fresh C++ gate pair post-publication: LOSS(2), nodes 3,288,564,
  node-identical pair, raws byte-identical to the scratch pair
  (af90905e), GATE-PASS 91,15000000,2,3288564.
- Fresh third_impl pair post-publication: LOSS(2), nodes 3,811,931,
  expansions 2,131,491, ttOverwrites 211,267, quads 95,670,
  identical passes on all node-level fields (wall_s may differ).

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
