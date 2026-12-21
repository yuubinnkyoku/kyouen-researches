# 2026-11-29 n11 k20 415108 15M reescalation COMPLETE

Completion log of the 25th fresh closure-ladder-top selection's
twelfth probe reescalation Part (declared single-owner
publish-then-execute; declaration commit 7104b6be, canonical copy
research/log/2026-11-29-n11-k20-415108-15m-reescalation-declaration.md;
kit commit ab996b8f, 18 files under
research/experiments/n11-twentyfifth-remainder-k20-415108-15m-reescalation-20261129/,
fetch-back 18/18 byte-exact at full length against
MANIFEST-sha256.txt, and the in-kit DECLARATION.md verified
byte-identical to the canonical declaration copy).

## Result (all MEASURED, fail-closed)

- **k20 (s5 index 415108, key 1152921513196782625:0, legal 87,
  cost-unknown child of the serving class 12264 per the published
  k19 adoption reaudit completion log 6162b3a5) resolves LOSS(2)
  at nodes 4,024,566 = 26.8% of the 15M exact-replay budget.**
  This is the TWELFTH consecutive worklist-head row of the k01-k20
  chain to resolve LOSS(2) (k09 first, k10 second, k11 third,
  k12 fourth, k13 fifth, k14 sixth, k15 seventh, k16 eighth,
  k17 ninth, k18 tenth, k19 eleventh, k20 twelfth).  WIN-stop did
  NOT fire (it is WIN-specific).  Head basis: eb147098...
  (6,927 rows WIN 234 / LOSS 6,693, the k19 415107 15M head of
  record).
- Fresh post-publication C++ gate pair (pinned gate sources at
  commit 154f3b7a: root 9193f5b6, residual micro 5976935d,
  quarantine 2e36d694; zig 0.13.0 tarball d45312e6 sha-verified;
  zig c++ -std=c++20 -O2; binary rebuilt on this host, sha
  fced3f82, host-dependent bookkeeping): p1 = p2 = LOSS(2)
  nodes 4,024,566, wall_s 7/7, node-identical AND byte-identical
  (raw sha f59ff9a0f91f0a853a4de6e36e7c02ff22f152e561d1055fd1cbe734f5eaff95),
  and byte-identical to the disclosed pre-declaration scratch pair
  (ZERO deviation on (legal, budget, result, nodes) AND on wall_s
  across all 4 cold passes; no wall_s-straddling in this Part,
  disclosed).  GATE-PASS 87,15000000,2,4024566
  (scripts/gate_runner.sh, FAIL-closed, machine-adapted from the
  published k19 kit runner).
- Gate-binary calibration on this host BEFORE the k20 scratch: the
  rebuilt binary reproduces the published k18 raw byte-exactly
  (k18 input, budget 15M, replay row 88,15000000,2,2794769,
  raw 04975a19 byte-identical on this host including wall_s).
- Second-implementation corroboration (AMENDMENT, inherited from
  the k11-k19 reescalation declarations, disclosed before
  execution): the published canonical third implementation
  third_impl.js (sha 08ea958f, republished in scripts/) agrees on
  the result.  Fresh post-publication pair: p1 = p2 = LOSS(2),
  nodes 4,680,570, expansions 2,580,036, ttOverwrites 688,975,
  quads 95,670, wall_s 13.99/13.99, legalDerived 87 == legalIn,
  reason clean - identical passes on all node-level fields and
  identical to the disclosed scratch passes (scratch wall_s
  14.28/14.33; all node-level fields identical).
- There is NO earlier stage-1 2M record for k20 (fresh selection
  row); this Part is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8%, k10 25.2%, k11 21.9%, k12 15.8%, k13
  23.8%, k14 29.6%, k15 13.6%, k16 25.4%, k17 20.4%, k18 18.6%,
  k19 17.0%, **k20 26.8% (twelfth consecutive LOSS)**.

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT a
win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The k20
LOSS row's canonical adoption effects (census deltas, serving
class 12264 unknown_now 22 -> 21 expectation, ladder membership,
the MEASURED owner union of s5 415108 to be recomputed at the
frozen graph per the k11 reaudit ERRATUM precedent) MUST be
pre-measured fresh at the then-current head before any adoption
declaration.

## Next

Next = the k20 adoption premeasure (k19 premeasure 2efe38c6
template, SCEN head basis eb147098 + the k20 LOSS row), then the
canonical LOSS-row adoption, then the adoption reaudit (k19
reaudit kit parts 5d8e9c47/fdc6329d/4dd4da88 template).  The next
escalation row after a k20 adoption would be the new worklist
head per that reaudit's worklist 64,227 -> 64,226 expectation.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners included): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.
