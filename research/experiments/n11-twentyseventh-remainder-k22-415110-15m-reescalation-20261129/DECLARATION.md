# Declaration: n11 27th selection fourteenth probe k22 415110 15M reescalation (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh post-publication solver runs of this Part.  Any
parallel lane must not run the k22 reescalation until this Part's
completion log appears.  Declaration HEAD pin:
d40f4d141bc8eba9dded41b2905f53ab25756297 (re-fetched immediately
before this push; the immediately preceding lane commits are the
parallel ag2q finite-geometry fast lane's K1429 item 7b6c8ef6 and
fixes 06ad1d37, d40f4d14, subject-disjoint from this Part; this
lane's own k21 chain record (reescalation kit ad0ec85e, completion
log bc2b757e, adoption premeasure 751f6449, independent
verification log e4fe0242) sits further back).

## Scope

Fourteenth 15M-budget exact-replay escalation probe of the 27th
fresh closure-ladder-top selection.  Probe k22 = the new worklist
probe_order 1 row after the k21 canonical LOSS-row adoption = s5
index 415110, key 1152921573326324769:0, legal 76, a cost-unknown
child of the serving class 12264 (ladder rank 1, unknown_now 20
after the k21 adoption), exactly as pinned by the published k21
adoption premeasure 751f6449 (worklist 64,226 -> 64,225; new
worklist head s5 415110, key 1152921573326324769:0, legal 76,
serving class 12264, class_unknown_now 20, second row s5 415111
key 1152939096792892449:0 legal 87, third row s5 415112 key
1153062242095203361:0 legal 88).  The k21 adoption Part itself
(declaration, kit, completion log) belongs to the k21 premeasure
owner per the single-owner rule and is NOT part of this Part.
There is NO earlier stage-1 2M record for k22 (fresh selection
row); the fresh pairs of this Part are the first published record
for this row.  Head basis of this Part: the k21 SCEN candidate
head of record 30db3ff3... (6,929 rows WIN 234 / LOSS 6,695) as
measured by the published k21 premeasure; concurrently-owned
lanes may move the head in parallel - path-independent of this
Part.

## AMENDMENT (protocol deviation, inherited from the k11/k12/k13/k14/k15/k16/k17/k18/k19/k20/k21
reescalation declarations, disclosed before execution)

The k09/k10 reescalation template used a jsreplay replica pair
(runner sha 84585617) as the node-exact primary implementation.
That runner is NOT reconstructible in this execution environment:
it is sha-pinned in every published kit MANIFEST of this chain and
explicitly NOT republished as a tracked file in main.  This Part,
like the k11 through k21 reescalations before it, replaces the
jsreplay pair with the published canonical third implementation
third_impl.js (sha 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
byte-verified on this host against the published k21 reescalation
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

- C++ scrutiny gate pair (gate binary rebuilt on this host from
  the pinned gate sources at commit 154f3b7a, zig 0.13.0
  d45312e6, zig c++ -std=c++20 -O2, host binary sha
  b2ff3fdf54930b5a5c68f0ca6ada4c18a97cd2ffa21a6c1feb9932f6b74f5fec;
  --n=11 --memo=22 --only=5 --exact-order=count, fresh cold
  process per pass, budget 15,000,000): p1 = p2 = LOSS(2), nodes
  2,829,839, wall_s 5 / 5, node-identical pair; the two raws are
  byte-identical including the wall_s bookkeeping field (raw sha
  p1 = p2 =
  2fc73076db3de4d7972992ae4435114b0c45fd0e99bef3f95c8315779d1262a7;
  disclosed, node fields are the acceptance surface).
- third_impl.js pair (sha 08ea958f, --row=k22 --stones=5 --legal=76
  --lo=1152921573326324769 --hi=0 --cap=400000000
  --wallcap=260 --memo-power=22, two independent fresh runs):
  LOSS(2), nodes 3,249,001, expansions 1,852,014,
  ttOverwrites 76,502, quads 95,670, wall_s 9.96 / 10.16
  (wall_s bookkeeping differs between the passes; all node-level
  fields identical), legalDerived 76 == legalIn, reason clean.
- 2-implementation LOSS agreement on the result; k22 resolved at
  nodes 2,829,839 (C++ gate) = 18.9% of the 15M budget (chain so
  far: k01 36.4% @50M-budget lane, k02 53.6%, k03 17.3%, k04 99.0%,
  k05 73.1%, k06 16.9%, k07 31.3%, k08 14.9%, k09 15.8% first LOSS,
  k10 25.2% second LOSS, k11 21.9% third LOSS, k12 15.8% fourth
  LOSS, k13 23.8% fifth LOSS, k14 29.6% sixth LOSS, k15 13.6%
  seventh LOSS, k16 25.4% eighth LOSS, k17 20.4% ninth LOSS,
  k18 18.6% tenth LOSS, k19 17.0% eleventh LOSS, k20 26.8%
  twelfth LOSS, k21 24.1% thirteenth LOSS, k22 18.9% fourteenth
  LOSS); recorded as an experiment fact, not a prediction about
  any later row.
- Gate-binary calibration on this host BEFORE the k22 scratch: the
  rebuilt binary reproduces the published k18 raw node-exactly
  (k18 input, budget 15M, replay row 88,15000000,2,2794769,
  matching the published k18 kit raws raws-at15m-k18-p1/p2.raw
  04975a19... byte-identically on this host, including wall_s 5;
  wall_s is bookkeeping, not pinned); the same calibrated binary
  (host sha b2ff3fdf) produced the k22 scratch pairs of this Part.

## Fourteenth consecutive worklist-head LOSS (scratch reading)

k01-k08 all resolved WIN(1) and were adopted as WIN rows.  k09
was the FIRST worklist-head row of this chain to resolve LOSS(2),
k10 the SECOND, k11 the THIRD, k12 the FOURTH, k13 the FIFTH,
k14 the SIXTH, k15 the SEVENTH, k16 the EIGHTH, k17 the NINTH,
k18 the TENTH, k19 the ELEVENTH, k20 the TWELFTH, k21 the
THIRTEENTH, and the k22 scratch pairs read LOSS(2), which would
make k22 the FOURTEENTH consecutive worklist-head row to resolve
LOSS(2) at the 15M budget (the formal fresh post-publication
pairs are the SSOT).  This is an experiment fact about ONE s5
position; it is NOT a verdict for the serving class 12264, NOT a
win-hit, and NOT a coverage event: a resolved LOSS child removes
one unknown from the census without excluding any owner class
(LOSS rows do not drive owner-class exclusion in the
update8/refresh machinery).  WIN-stop did NOT fire (it is
WIN-specific); any k22 LOSS row's canonical adoption effects
(census unknown/loss-known deltas, serving-class 12264
unknown_now 20 -> 19 expectation, ladder membership, the
MEASURED owner union of s5 415110 to be recomputed at the frozen
graph - see the k11 reaudit ERRATUM for the precedent of
inherited owner-union wording) MUST be pre-measured fresh at the
then-current head before any adoption declaration.

## Pre-registered expected values (SSOT = the fresh runs)

- Fresh C++ gate pair post-publication: LOSS(2), nodes 2,829,839,
  node-identical pair on (legal, budget, result, nodes), GATE-PASS
  76,15000000,2,2829839 (wall_s bookkeeping, not pinned).
- Fresh third_impl pair post-publication: LOSS(2), nodes
  3,249,001, expansions 1,852,014, ttOverwrites 76,502, quads
  95,670, identical passes on all node-level fields (wall_s may
  differ).

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners included): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.
