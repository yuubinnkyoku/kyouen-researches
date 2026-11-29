# Declaration: n11 25th selection ninth probe k17 415105 15M reescalation (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh post-publication solver runs of this Part.  Any
parallel lane must not run the k17 reescalation until this Part's
completion log appears.  Declaration HEAD pin:
57e4b7b4b0db5a7587b2c7eb9c5e59e243fbdbc7 (re-fetched immediately
before this push; the immediately preceding lane commits are this
lane's own k16 415104 15M adoption reaudit kit parts af9a15d7,
e685bdeb, 59e1bcb4, bd4384ee, 8c1e97d4, 53b41901, 5d4a3254 +
completion log 57e4b7b4).

## Scope

Ninth 15M-budget exact-replay escalation probe of the 25th fresh
closure-ladder-top selection.  Probe k17 = the new worklist
probe_order 1 row after the k16 canonical LOSS-row adoption = s5
index 415105, key 1152921504606848033:8192, legal 88, a cost-unknown
child of the serving class 12264 (ladder rank 1, unknown_now 25
after the k16 adoption), exactly as pinned by the published k16
adoption reaudit (worklist 64,231 -> 64,230; new worklist head s5
415105, key 1152921504606848033:8192, legal 88, second row s5 415106
key 1152921504606848033:268435456 legal 88, third row s5 415107 key
1152921504606848033:4 legal 87; reaudit completion log 57e4b7b4;
head of record a0aeb868... 6,924 rows WIN 234 / LOSS 6,690).  There
is NO earlier stage-1 2M record for k17 (fresh selection row); the
fresh pairs of this Part are the first published record for this
row.  Head basis of this Part: a0aeb868... (k16 415104 15M canonical
LOSS-row adoption declaration 8e1a7e1e, kit 4373d013, completion
log 2317c929, adoption reaudit kit parts af9a15d7, e685bdeb,
59e1bcb4, bd4384ee, 8c1e97d4, 53b41901, 5d4a3254, reaudit
completion log 57e4b7b4); concurrently-owned lanes may move the
head in parallel - path-independent of this Part.

## AMENDMENT (protocol deviation, inherited from the k11/k12/k13/k14/k15/k16
reescalation declarations, disclosed before execution)

The k09/k10 reescalation template used a jsreplay replica pair
(runner sha 84585617) as the node-exact primary implementation.
That runner is NOT reconstructible in this execution environment:
it is sha-pinned in every published kit MANIFEST of this chain and
explicitly NOT republished as a tracked file in main.  This Part,
like the k11, k12, k13, k14, k15 and k16 reescalations before it,
replaces the jsreplay pair with the published canonical third
implementation third_impl.js (sha 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
byte-verified on this host against the published k16 reescalation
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
  sources at commit 154f3b7a, zig 0.13.0 d45312e6, zig c++ -std=c++20
  -O2; --n=11 --memo=22 --only=5 --exact-order=count, fresh cold
  process per pass, budget 15,000,000): p1 = p2 = LOSS(2), nodes
  3,052,694, wall_s 6 / 6, node-identical pair; the two raws are
  byte-identical including the wall_s bookkeeping field (raw sha
  p1 = p2 =
  f9fbc1cc3be8f525b79f233f369b5814f07edf60d2f5108b26175f81e759378d;
  like k15's scratch pair, unlike k16's wall_s-straddling pair -
  disclosed, node fields are the acceptance surface).
- third_impl.js pair (sha 08ea958f, --row=k17 --stones=5 --legal=88
  --lo=1152921504606848033 --hi=8192 --cap=400000000 --wallcap=260
  --memo-power=22, two independent fresh runs; a third scratch
  pass was also taken and agrees on every node-level field):
  LOSS(2), nodes 3,513,901, expansions 1,980,524,
  ttOverwrites 127,587, quads 95,670, wall_s 11.49 / 11.59
  (third pass 11.57), legalDerived 88 == legalIn, reason clean.
- 2-implementation LOSS agreement on the result; k17 resolved at
  nodes 3,052,694 (C++ gate) = 20.4% of the 15M budget (chain so
  far: k01 36.4% @50M-budget lane, k02 53.6%, k03 17.3%, k04 99.0%,
  k05 73.1%, k06 16.9%, k07 31.3%, k08 14.9%, k09 15.8% first LOSS,
  k10 25.2% second LOSS, k11 21.9% third LOSS, k12 15.8% fourth
  LOSS, k13 23.8% fifth LOSS, k14 29.6% sixth LOSS, k15 13.6%
  seventh LOSS, k16 25.4% eighth LOSS, k17 20.4% ninth LOSS);
  recorded as an experiment fact, not a prediction about any later
  row.
- Gate-binary calibration on this host BEFORE the k17 scratch: the
  rebuilt binary reproduces the published k16 raw exactly (k16
  input, budget 15M, GATE-PASS 85,15000000,2,3816042, raw
  byte-identical
  63b0b011759e0f85076b88565a5bf205c87dd9945e3ff805fff0cfa4dbf77a4b
  including the wall_s 8 field, matching the published k16 kit
  raws raws-at15m-k16-p1/p2.raw).

## Ninth consecutive worklist-head LOSS

k01-k08 all resolved WIN(1) and were adopted as WIN rows.  k09
was the FIRST worklist-head row of this chain to resolve LOSS(2),
k10 the SECOND, k11 the THIRD, k12 the FOURTH, k13 the FIFTH,
k14 the SIXTH, k15 the SEVENTH, k16 the EIGHTH, and k17 is the
NINTH consecutive worklist-head row to resolve LOSS(2) at the 15M
budget.  This is an experiment fact about ONE s5 position; it is
NOT a verdict for the serving class 12264, NOT a win-hit, and NOT
a coverage event: a resolved LOSS child removes one unknown from
the census without excluding any owner class (LOSS rows do not
drive owner-class exclusion in the update8/refresh machinery).
WIN-stop did NOT fire (it is WIN-specific); the k17 LOSS row's
canonical adoption effects (census unknown/loss-known deltas,
serving-class 12264 unknown_now 25 -> 24 expectation, ladder
membership, the MEASURED owner union of s5 415105 to be recomputed
at the frozen graph - see the k11 reaudit ERRATUM for the precedent
of inherited owner-union wording) MUST be pre-measured fresh at the
then-current head before any adoption declaration.

## Pre-registered expected values (SSOT = the fresh runs)

- Fresh C++ gate pair post-publication: LOSS(2), nodes 3,052,694,
  node-identical pair on (legal, budget, result, nodes), GATE-PASS
  88,15000000,2,3052694 (wall_s bookkeeping, not pinned).
- Fresh third_impl pair post-publication: LOSS(2), nodes
  3,513,901, expansions 1,980,524, ttOverwrites 127,587, quads
  95,670, identical passes on all node-level fields (wall_s may
  differ).

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and 34269 included): UNKNOWN.  Nodes and
wall_s are bookkeeping, never verdicts.
