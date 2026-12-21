# Declaration: n11 25th selection tenth probe k18 415106 15M reescalation (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh post-publication solver runs of this Part.  Any
parallel lane must not run the k18 reescalation until this Part's
completion log appears.  Declaration HEAD pin:
7652e83bd639d4a583b0bcbec4be78c0d6ce0908 (re-fetched immediately
before this push; the immediately preceding lane commits are the
ag2q finite-geometry fast lane's own K1422/K1423 completion items
58d11c6a, fdcdc0e0, 238fda4e and the K1424 completion 7652e83b -
subject-disjoint from this Part; this lane's own preceding commits
are the k17 415105 15M adoption reaudit kit parts 1ad90396,
57229000, 0b32eee8, 426cb884 + completion log 86883d63).

## Scope

Tenth 15M-budget exact-replay escalation probe of the 25th fresh
closure-ladder-top selection.  Probe k18 = the new worklist
probe_order 1 row after the k17 canonical LOSS-row adoption = s5
index 415106, key 1152921504606848033:268435456, legal 88, a
cost-unknown child of the serving class 12264 (ladder rank 1,
unknown_now 24 after the k17 adoption), exactly as pinned by the
published k17 adoption reaudit (worklist 64,230 -> 64,229; new
worklist head s5 415106, key 1152921504606848033:268435456, legal
88, second row s5 415107 key 1152921504606848033:4 legal 87, third
row s5 415108 key 1152921513196782625:0 legal 87; reaudit
completion log 86883d63; head of record 5d4106a5... 6,925 rows
WIN 234 / LOSS 6,691).  There is NO earlier stage-1 2M record for
k18 (fresh selection row); the fresh pairs of this Part are the
first published record for this row.  Head basis of this Part:
5d4106a5... (k17 415105 15M canonical LOSS-row adoption declaration
9e338e18, kit 3107e06d, independent-verification log d8397d1e,
completion log 5f534dad, adoption reaudit kit parts 1ad90396,
57229000, 0b32eee8, 426cb884, reaudit completion log 86883d63);
concurrently-owned lanes may move the head in parallel -
path-independent of this Part.

## AMENDMENT (protocol deviation, inherited from the k11/k12/k13/k14/k15/k16/k17
reescalation declarations, disclosed before execution)

The k09/k10 reescalation template used a jsreplay replica pair
(runner sha 84585617) as the node-exact primary implementation.
That runner is NOT reconstructible in this execution environment:
it is sha-pinned in every published kit MANIFEST of this chain and
explicitly NOT republished as a tracked file in main.  This Part,
like the k11 through k17 reescalations before it, replaces the
jsreplay pair with the published canonical third implementation
third_impl.js (sha 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
byte-verified on this host against the published k17 reescalation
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
  2,794,769, wall_s 5 / 5, node-identical pair; the two raws are
  byte-identical including the wall_s bookkeeping field (raw sha
  p1 = p2 =
  04975a19ee7eca543a90d9f24e384f44cf2325e9ed48b3d0fbccd39581a98e12;
  disclosed, node fields are the acceptance surface).
- third_impl.js pair (sha 08ea958f, --row=k18 --stones=5 --legal=88
  --lo=1152921504606848033 --hi=268435456 --cap=400000000
  --wallcap=260 --memo-power=22, two independent fresh runs):
  LOSS(2), nodes 3,206,199, expansions 1,825,665,
  ttOverwrites 66,792, quads 95,670, wall_s 9.62 / 9.54
  (wall_s bookkeeping differs between the passes; all node-level
  fields identical), legalDerived 88 == legalIn, reason clean.
- 2-implementation LOSS agreement on the result; k18 resolved at
  nodes 2,794,769 (C++ gate) = 18.6% of the 15M budget (chain so
  far: k01 36.4% @50M-budget lane, k02 53.6%, k03 17.3%, k04 99.0%,
  k05 73.1%, k06 16.9%, k07 31.3%, k08 14.9%, k09 15.8% first LOSS,
  k10 25.2% second LOSS, k11 21.9% third LOSS, k12 15.8% fourth
  LOSS, k13 23.8% fifth LOSS, k14 29.6% sixth LOSS, k15 13.6%
  seventh LOSS, k16 25.4% eighth LOSS, k17 20.4% ninth LOSS,
  k18 18.6% tenth LOSS); recorded as an experiment fact, not a
  prediction about any later row.
- Gate-binary calibration on this host BEFORE the k18 scratch: the
  rebuilt binary reproduces the published k17 raw node-exactly
  (k17 input, budget 15M, replay row 88,15000000,2,3052694,
  matching the published k17 kit raws raws-at15m-k17-p1/p2.raw
  f9fbc1cc... on (legal, budget, result, nodes); this host's
  wall_s is 5 against the published 6 - wall_s is bookkeeping,
  not pinned).

## Tenth consecutive worklist-head LOSS

k01-k08 all resolved WIN(1) and were adopted as WIN rows.  k09
was the FIRST worklist-head row of this chain to resolve LOSS(2),
k10 the SECOND, k11 the THIRD, k12 the FOURTH, k13 the FIFTH,
k14 the SIXTH, k15 the SEVENTH, k16 the EIGHTH, k17 the NINTH,
and k18 is the TENTH consecutive worklist-head row to resolve
LOSS(2) at the 15M budget.  This is an experiment fact about ONE
s5 position; it is NOT a verdict for the serving class 12264,
NOT a win-hit, and NOT a coverage event: a resolved LOSS child
removes one unknown from the census without excluding any owner
class (LOSS rows do not drive owner-class exclusion in the
update8/refresh machinery).  WIN-stop did NOT fire (it is
WIN-specific); the k18 LOSS row's canonical adoption effects
(census unknown/loss-known deltas, serving-class 12264
unknown_now 24 -> 23 expectation, ladder membership, the
MEASURED owner union of s5 415106 to be recomputed at the frozen
graph - see the k11 reaudit ERRATUM for the precedent of
inherited owner-union wording) MUST be pre-measured fresh at the
then-current head before any adoption declaration.

## Pre-registered expected values (SSOT = the fresh runs)

- Fresh C++ gate pair post-publication: LOSS(2), nodes 2,794,769,
  node-identical pair on (legal, budget, result, nodes), GATE-PASS
  88,15000000,2,2794769 (wall_s bookkeeping, not pinned).
- Fresh third_impl pair post-publication: LOSS(2), nodes
  3,206,199, expansions 1,825,665, ttOverwrites 66,792, quads
  95,670, identical passes on all node-level fields (wall_s may
  differ).

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
