# 2026-11-29 n11 k21 415109 15M reescalation COMPLETE

Completion log of the 26th fresh closure-ladder-top selection's
thirteenth probe reescalation Part (declared single-owner
publish-then-execute; declaration commit 02812027, canonical copy
research/log/2026-11-29-n11-k21-415109-15m-reescalation-declaration.md;
kit commit ad0ec85e, 18 files under
research/experiments/n11-twentysixth-remainder-k21-415109-15m-reescalation-20261129/,
fetch-back 18/18 byte-exact at full length against
MANIFEST-sha256.txt, and the in-kit DECLARATION.md verified
byte-identical to the canonical declaration copy).

## Result (all MEASURED, fail-closed)

- **k21 (s5 index 415109, key 1152921538966586401:0, legal 85,
  cost-unknown child of the serving class 12264 per the published
  k20 adoption reaudit completion log 30bdd8c9) resolves LOSS(2)
  at nodes 3,618,190 = 24.1% of the 15M exact-replay budget.**
  This is the THIRTEENTH consecutive worklist-head row of the
  k01-k21 chain to resolve LOSS(2) (k09 first, k10 second, k11
  third, k12 fourth, k13 fifth, k14 sixth, k15 seventh, k16
  eighth, k17 ninth, k18 tenth, k19 eleventh, k20 twelfth, k21
  thirteenth).  WIN-stop did NOT fire (it is WIN-specific).  Head
  basis: a6dfdd15... (6,928 rows WIN 234 / LOSS 6,694, the k20
  415108 15M head of record).
- Fresh post-publication C++ gate pair (pinned gate sources at
  commit 154f3b7a: root 9193f5b6, residual micro 5976935d,
  quarantine 2e36d694; zig 0.13.0 tarball d45312e6 sha-verified;
  zig c++ -std=c++20 -O2; the SAME calibrated host binary sha
  fced3f82 that produced the published k20 chain record, NOT
  rebuilt for this Part, host-dependent bookkeeping): p1 = p2 =
  LOSS(2) nodes 3,618,190, wall_s 6/6, node-identical AND
  byte-identical (raw sha
  6a81cec4c873542e9f17ca1ca6dcc746f9fb61a7dbcb8d9008760b7a3ab786ee),
  and byte-identical to the disclosed pre-declaration scratch pair
  (ZERO deviation on (legal, budget, result, nodes) AND on wall_s
  across all 4 cold passes; no wall_s-straddling in this Part,
  disclosed).  GATE-PASS 85,15000000,2,3618190
  (scripts/gate_runner.sh, FAIL-closed, machine-adapted from the
  published k20 kit runner).
- Gate-binary calibration lineage on this host: the binary was
  rebuilt and calibrated against the published k18 raw
  byte-exactly BEFORE the k20 scratch (k18 input, budget 15M,
  replay row 88,15000000,2,2794769, raw 04975a19 byte-identical
  on this host including wall_s) and then produced the published
  k20 chain record (GATE-PASS 87,15000000,2,4024566, raws
  f59ff9a0) without any rebuild between k20 and k21.
- Second-implementation corroboration (AMENDMENT, inherited from
  the k11-k20 reescalation declarations, disclosed before
  execution): the published canonical third implementation
  third_impl.js (sha 08ea958f, republished in scripts/) agrees on
  the result.  Fresh post-publication pair: p1 = p2 = LOSS(2),
  nodes 4,189,312, expansions 2,321,692, ttOverwrites 380,667,
  quads 95,670, wall_s 12.49/12.31, legalDerived 85 == legalIn,
  reason clean - identical passes on all node-level fields and
  identical to the disclosed scratch passes (scratch wall_s
  12.31/12.28; all node-level fields identical).
- There is NO earlier stage-1 2M record for k21 (fresh selection
  row); this Part is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8%, k10 25.2%, k11 21.9%, k12 15.8%, k13
  23.8%, k14 29.6%, k15 13.6%, k16 25.4%, k17 20.4%, k18 18.6%,
  k19 17.0%, k20 26.8%, **k21 24.1% (thirteenth consecutive
  LOSS)**.

## LOSS-row semantics (no verdict consumed)

A resolved LOSS child is an experiment fact about ONE s5
position.  It is NOT a verdict for the serving class 12264, NOT a
win-hit, and NOT a coverage event: LOSS rows do not drive
owner-class exclusion in the update8/refresh machinery.  The k21
LOSS row's canonical adoption effects (census deltas, serving
class 12264 unknown_now 21 -> 20 expectation, ladder membership,
the MEASURED owner union of s5 415109 to be recomputed at the
frozen graph per the k11 reaudit ERRATUM precedent) MUST be
pre-measured fresh at the then-current head before any adoption
declaration.

## Next

Next = the k21 adoption premeasure (k20 premeasure 9834c621
template, SCEN head basis a6dfdd15 + the k21 LOSS row), then the
canonical LOSS-row adoption, then the adoption reaudit (k20
reaudit kit parts bdcbc2b3/071bfc64/a134e669 template).  The next
escalation row after a k21 adoption would be the new worklist
head per that reaudit's worklist 64,226 -> 64,225 expectation
(expected new head s5 415110, key 1152921573326324769:0, legal
76, per the k20 reaudit worklist ordering; to be re-pinned by
the k21 premeasure/reaudit).

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners included): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.
