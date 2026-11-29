# Declaration: n11 25th selection sixth probe k14 415102 15M reescalation (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh post-publication solver runs of this Part.  Any
parallel lane must not run the k14 reescalation until this Part's
completion log appears.  Declaration HEAD pin:
2aba4a10b451177e4fef30f0bb8ae66a1c4c3c35 (re-fetched immediately
before this push; the immediately preceding commits are this lane's
own k13 415101 15M canonical adoption kit 0362ef27 + completion log
b6dfd24d, and this lane's own k13 adoption reaudit kit c21f2a67 +
completion log 2aba4a10).

## Scope

Sixth 15M-budget exact-replay escalation probe of the 25th fresh
closure-ladder-top selection.  Probe k14 = the new worklist
probe_order 1 row after the k13 canonical LOSS-row adoption = s5
index 415102, key 1152921504615236641:0, legal 92, a cost-unknown
child of the serving class 12264 (ladder rank 1, unknown_now 28
after the k13 adoption), exactly as pinned by the published k13
adoption reaudit (worklist 64,234 -> 64,233; new worklist head s5
415102, key 1152921504615236641:0, legal 92, second row s5 415103
key 1152921504623625249:0 legal 78; reaudit kit c21f2a67,
completion log 2aba4a10; head of record a53b5863... 6,921 rows
WIN 234 / LOSS 6,687).  There is NO earlier stage-1 2M record for
k14 (fresh selection row); the fresh pairs of this Part are the
first published record for this row.  Head basis of this Part:
a53b5863... (k13 415101 15M canonical adoption kit commits eee95d36
+ 601f73f6 + 0362ef27, completion log b6dfd24d, reaudit kit
c21f2a67, completion log 2aba4a10); concurrently-owned lanes may
move the head in parallel - path-independent of this Part.

## AMENDMENT (protocol deviation, inherited from the k11/k12
reescalation declarations, disclosed before execution)

The k09/k10 reescalation template used a jsreplay replica pair
(runner sha 84585617) as the node-exact primary implementation.
That runner is NOT reconstructible in this execution environment:
it is sha-pinned in every published kit MANIFEST of this chain and
explicitly NOT republished as a tracked file in main.  This Part,
like the k11, k12 and k13 reescalations before it, replaces the jsreplay
pair with the published canonical third implementation third_impl.js
(sha 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
byte-verified on this host against the published k13 reescalation
kit script).  The division of labor in this Part:

- C++ scrutiny gate (pinned sources at commit 154f3b7a: root
  9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e,
  residual micro 5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5,
  quarantine 2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5;
  zig 0.13.0 tarball d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea;
  zig c++ -std=c++20 -O2): the node-exact 2-pass fresh cold
  determinism implementation (GATE-PASS acceptance pinned to the
  published raw).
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
  LOSS(2), nodes 4,440,435, wall_s 9 / 9, raws byte-identical
  (460945906b9db8947281096eea4c980d910e9740562be95b2105933e7855988a
  both, wall_s included).
- third_impl.js pair (sha 08ea958f, --row=k14 --stones=5 --legal=92
  --lo=1152921504615236641 --hi=0 --cap=400000000 --wallcap=260
  --memo-power=22, two independent fresh runs; a third scratch
  pass was also taken and agrees on every node-level field):
  LOSS(2), nodes 5,168,826, expansions 2,897,660,
  ttOverwrites 1,064,701, quads 95,670, wall_s 16.45 / 16.27
  (third pass 16.79), legalDerived 92 == legalIn, reason clean.
- 2-implementation LOSS agreement on the result; k14 resolved at
  nodes 4,440,435 (C++ gate) = 29.6% of the 15M budget (chain so
  far: k01 36.4% @50M-budget lane, k02 53.6%, k03 17.3%, k04
  99.0%, k05 73.1%, k06 16.9%, k07 31.3%, k08 14.9%, k09 15.8%
  first LOSS, k10 25.2% second LOSS, k11 21.9% third LOSS, k12
  15.8% fourth LOSS, k13 23.8% fifth LOSS); recorded as an
  experiment fact, not a prediction about any later row.

## Sixth consecutive worklist-head LOSS

k01-k08 all resolved WIN(1) and were adopted as WIN rows.  k09
was the FIRST worklist-head row of this chain to resolve LOSS(2),
k10 the SECOND, k11 the THIRD, k12 the FOURTH, k13 the FIFTH, and
k14 is the SIXTH consecutive worklist-head row to resolve LOSS(2)
at the 15M budget.  This is an experiment fact about ONE s5 position; it is
NOT a verdict for the serving class 12264, NOT a win-hit, and NOT
a coverage event: a resolved LOSS child removes one unknown from
the census without excluding any owner class (LOSS rows do not
drive owner-class exclusion in the update8/refresh machinery).
WIN-stop did NOT fire (it is WIN-specific); the k14 LOSS row's
canonical adoption effects (census unknown/loss-known deltas,
serving-class 12264 unknown_now 28 -> 27 expectation, ladder
membership, the MEASURED owner union of s5 415102 to be recomputed
at the frozen graph - see the k11 reaudit ERRATUM for the precedent
of inherited owner-union wording) MUST be pre-measured fresh at the
then-current head before any adoption declaration.

## Pre-registered expected values (SSOT = the fresh runs)

- Fresh C++ gate pair post-publication: LOSS(2), nodes 4,440,435,
  node-identical pair, raws byte-identical to the scratch pair
  (46094590), GATE-PASS 92,15000000,2,4440435.
- Fresh third_impl pair post-publication: LOSS(2), nodes
  5,168,826, expansions 2,897,660, ttOverwrites 1,064,701, quads
  95,670, identical passes on all node-level fields (wall_s may
  differ).

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
