# Declaration: n11 25th selection twelfth probe k20 415108 15M reescalation (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh post-publication solver runs of this Part.  Any
parallel lane must not run the k20 reescalation until this Part's
completion log appears.  Declaration HEAD pin:
6162b3a575b2aaf3a223f877292545a90159588f (re-fetched immediately
before this push; the immediately preceding lane commits are this
lane's own k19 415107 15M adoption reaudit kit parts 5d8e9c47,
fdc6329d, 4dd4da88 and the reaudit completion log 6162b3a5; the
parallel ag2q finite-geometry fast lane's K1427 items sit further
back, subject-disjoint from this Part).

## Scope

Twelfth 15M-budget exact-replay escalation probe of the 25th fresh
closure-ladder-top selection.  Probe k20 = the new worklist
probe_order 1 row after the k19 canonical LOSS-row adoption = s5
index 415108, key 1152921513196782625:0, legal 87, a cost-unknown
child of the serving class 12264 (ladder rank 1, unknown_now 22
after the k19 adoption), exactly as pinned by the published k19
adoption reaudit (worklist 64,228 -> 64,227; new worklist head s5
415108, key 1152921513196782625:0, legal 87, second row s5 415109
key 1152921538966586401:0 legal 85, third row s5 415110 key
1152921573326324769:0 legal 76; reaudit completion log 6162b3a5;
head of record eb147098... 6,927 rows WIN 234 / LOSS 6,693).
There is NO earlier stage-1 2M record for k20 (fresh selection
row); the fresh pairs of this Part are the first published record
for this row.  Head basis of this Part: eb147098... (k19 415107
15M canonical LOSS-row adoption declaration 0c19e288, premeasure
2efe38c6, kit aa2de722, full-length fix e0d8805e, completion log
4e209f9b, adoption reaudit kit parts 5d8e9c47/fdc6329d/4dd4da88,
reaudit completion log 6162b3a5); concurrently-owned lanes may
move the head in parallel - path-independent of this Part.

## AMENDMENT (protocol deviation, inherited from the k11/k12/k13/k14/k15/k16/k17/k18/k19
reescalation declarations, disclosed before execution)

The k09/k10 reescalation template used a jsreplay replica pair
(runner sha 84585617) as the node-exact primary implementation.
That runner is NOT reconstructible in this execution environment:
it is sha-pinned in every published kit MANIFEST of this chain and
explicitly NOT republished as a tracked file in main.  This Part,
like the k11 through k19 reescalations before it, replaces the
jsreplay pair with the published canonical third implementation
third_impl.js (sha 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
byte-verified on this host against the published k18 reescalation
kit script).  The division of labor in this Part:

- C++ scrutiny gate (pinned sources at commit 154f3b7a: root
  9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e,
  residual micro 5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5,
  quarantine 2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5;
  zig 0.13.0 tarball d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea;
  zig c++ -std=c++20 -O2): the node-exact 2-pass fresh cold
  determinism implementation (GATE-PASS acceptance pinned to the
  pre-declaration scratch SSOT of this Part).
- third_impl.js: the independent second implementation,
  result-level corroboration (its node counts differ from the C++
  df-pn gate by design; identical passes required on (result,
  nodes, expansions, ttOverwrites, quads)).

Both were run as pre-declaration scratch pairs and both are re-run
fresh post-publication.  If a later lane republishes the jsreplay
runner, this amendment should be superseded.

## Pre-declaration scratch (disclosed)

- C++ scrutiny gate pair (gate binary built from the pinned gate
  sources at commit 154f3b7a, zig 0.13.0 d45312e6, zig c++ -std=c++20
  -O2; --n=11 --memo=22 --only=5 --exact-order=count, fresh cold
  process per pass, budget 15,000,000): p1 = p2 = LOSS(2), nodes
  4,024,566, wall_s 7 / 7, node-identical pair; the two raws are
  byte-identical including the wall_s bookkeeping field (raw sha
  p1 = p2 =
  f59ff9a0f91f0a853a4de6e36e7c02ff22f152e561d1055fd1cbe734f5eaff95;
  disclosed, node fields are the acceptance surface).
- third_impl.js pair (sha 08ea958f, --row=k20 --stones=5 --legal=87
  --lo=1152921513196782625 --hi=0 --cap=400000000
  --wallcap=260 --memo-power=22, two independent fresh runs):
  LOSS(2), nodes 4,680,570, expansions 2,580,036,
  ttOverwrites 688,975, quads 95,670, wall_s 14.28 / 14.33
  (wall_s bookkeeping differs between the passes; all node-level
  fields identical), legalDerived 87 == legalIn, reason clean.
- 2-implementation LOSS agreement on the result; k20 resolved at
  nodes 4,024,566 (C++ gate) = 26.8% of the 15M budget (chain so
  far: k01 36.4% @50M-budget lane, k02 53.6%, k03 17.3%, k04 99.0%,
  k05 73.1%, k06 16.9%, k07 31.3%, k08 14.9%, k09 15.8% first LOSS,
  k10 25.2% second LOSS, k11 21.9% third LOSS, k12 15.8% fourth
  LOSS, k13 23.8% fifth LOSS, k14 29.6% sixth LOSS, k15 13.6%
  seventh LOSS, k16 25.4% eighth LOSS, k17 20.4% ninth LOSS,
  k18 18.6% tenth LOSS, k19 17.0% eleventh LOSS, k20 26.8%
  twelfth LOSS); recorded as an experiment fact, not a prediction
  about any later row.
- Gate-binary calibration on this host BEFORE the k20 scratch: the
  rebuilt binary reproduces the published k18 raw node-exactly
  (k18 input, budget 15M, replay row 88,15000000,2,2794769,
  matching the published k18 kit raws raws-at15m-k18-p1/p2.raw
  04975a19... byte-identically on this host, including wall_s 5;
  wall_s is bookkeeping, not pinned).

## Twelfth consecutive worklist-head LOSS

k01-k08 all resolved WIN(1) and were adopted as WIN rows.  k09
was the FIRST worklist-head row of this chain to resolve LOSS(2),
k10 the SECOND, k11 the THIRD, k12 the FOURTH, k13 the FIFTH,
k14 the SIXTH, k15 the SEVENTH, k16 the EIGHTH, k17 the NINTH,
k18 the TENTH, k19 the ELEVENTH, and k20 is the TWELFTH
consecutive worklist-head row to resolve LOSS(2) at the 15M
budget.  This is an experiment fact about ONE s5 position; it is
NOT a verdict for the serving class 12264, NOT a win-hit, and
NOT a coverage event: a resolved LOSS child removes one unknown
from the census without excluding any owner class (LOSS rows do
not drive owner-class exclusion in the update8/refresh machinery).
WIN-stop did NOT fire (it is WIN-specific); the k20 LOSS row's
canonical adoption effects (census unknown/loss-known deltas,
serving-class 12264 unknown_now 22 -> 21 expectation, ladder
membership, the MEASURED owner union of s5 415108 to be recomputed
at the frozen graph - see the k11 reaudit ERRATUM for the
precedent of inherited owner-union wording) MUST be pre-measured
fresh at the then-current head before any adoption declaration.

## Pre-registered expected values (SSOT = the fresh runs)

- Fresh C++ gate pair post-publication: LOSS(2), nodes 4,024,566,
  node-identical pair on (legal, budget, result, nodes), GATE-PASS
  87,15000000,2,4024566 (wall_s bookkeeping, not pinned).
- Fresh third_impl pair post-publication: LOSS(2), nodes
  4,680,570, expansions 2,580,036, ttOverwrites 688,975, quads
  95,670, identical passes on all node-level fields (wall_s may
  differ).

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners included): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.
