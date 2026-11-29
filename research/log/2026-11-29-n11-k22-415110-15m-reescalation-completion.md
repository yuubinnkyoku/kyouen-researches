# Completion: n11 27th selection fourteenth probe k22 415110 15M reescalation

Completion log of the single-owner publish-then-execute k22
reescalation Part declared in commit fc8d7448 (canonical copy
research/log/2026-11-29-n11-k22-415110-15m-reescalation-declaration.md;
kit DECLARATION.md byte-identical).  Kit:
research/experiments/n11-twentyseventh-remainder-k22-415110-15m-reescalation-20261129/
(18 files, MANIFEST-sha256.txt over the 17 evidence files).

## Result

- **k22 (s5 index 415110, key 1152921573326324769:0, legal 76,
  serving class 12264, class_unknown_now 20, the new worklist head
  pinned by the published k21 adoption premeasure 751f6449)
  resolves LOSS(2) at nodes 2,829,839 = 18.9% of the 15M
  exact-replay budget.  This is the FOURTEENTH consecutive
  worklist-head row of the k01-k22 chain to resolve LOSS(2);
  WIN-stop did NOT fire (WIN-specific).**
- Fresh post-publication C++ scrutiny gate pair (gate binary
  rebuilt from the pinned gate sources at commit 154f3b7a (root
  9193f5b6, residual micro 5976935d, quarantine 2e36d694) with zig
  0.13.0 d45312e6, 'zig c++ -std=c++20 -O2', host binary sha
  b2ff3fdf; calibrated BEFORE the k22 scratch against the
  published k18 raw byte-exactly, replay row 88,15000000,2,2794769
  matching raws-at15m-k18-p1/p2.raw 04975a19 byte-identically on
  this host including wall_s 5): p1 = p2 = LOSS(2), nodes
  2,829,839, wall_s 5/5, node-identical and byte-identical pair
  (raw sha
  2fc73076db3de4d7972992ae4435114b0c45fd0e99bef3f95c8315779d1262a7),
  byte-identical to the disclosed pre-declaration scratch pair -
  ZERO deviation on (legal, budget, result, nodes) and on the
  wall_s bookkeeping field across all 4 cold passes.  GATE-PASS
  76,15000000,2,2829839 (scripts/gate_runner.sh, FAIL-closed).
- Second-implementation corroboration (AMENDMENT inherited from
  k11-k21, disclosed before execution): third_impl.js (sha
  08ea958f, published canonical, republished in scripts/) fresh
  pair: p1 = p2 = LOSS(2), nodes 3,249,001, expansions 1,852,014,
  ttOverwrites 76,502, quads 95,670, wall_s 10.15/10.41 (bookkeeping
  differs; all node-level fields identical), legalDerived 76 ==
  legalIn, reason clean; identical on all node-level fields to the
  disclosed scratch passes.  The jsreplay replica runner (sha
  84585617) remains unreconstructible in this environment; the
  node-exact determinism role is carried by the C++ gate pair.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2%, k11 21.9%, k12
  15.8%, k13 23.8%, k14 29.6%, k15 13.6%, k16 25.4%, k17 20.4%,
  k18 18.6%, k19 17.0%, k20 26.8%, k21 24.1%, **k22 18.9%
  (fourteenth consecutive LOSS)**.
- Disclosures: the head basis of this Part is the k21 SCEN
  candidate head of record 30db3ff3 (6,929/234/6,695) per the
  published k21 adoption premeasure 751f6449; the k21 adoption
  Part (declaration, kit, completion log) belongs to the k21
  premeasure owner per the single-owner rule and was NOT yet
  published at this Part's declaration HEAD pin d40f4d14.  The
  published k21 kit gate_runner.sh comment block retains a
  k20-era key wording in its first line; the k22 runner is
  machine-adapted with the correct k22 key (comment-only
  difference, computation region byte-identical).

## Next

- k21 adoption Part (declaration, kit, completion log) and its
  reaudit belong to the k21 premeasure owner; a parallel lane must
  not duplicate it.
- After the k21 adoption is published, the k22 LOSS row's
  canonical adoption effects (census deltas, serving-class 12264
  unknown_now 20 -> 19 expectation, ladder membership, the
  MEASURED owner union of s5 415110 recomputed at the frozen graph
  per the k11 reaudit ERRATUM precedent) MUST be pre-measured
  fresh at the then-current head before any k22 adoption
  declaration.
- The next escalation after a k22 adoption would be the new
  worklist head s5 415111 (key 1152939096792892449:0, legal 87)
  per the k21 premeasure worklist ordering.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners included): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.
