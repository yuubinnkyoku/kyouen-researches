# Completion: n11 25th selection eleventh probe k19 415107 15M reescalation

Completion log of the long-term 11x11 lane's k19 reescalation Part.
Declaration commit a3c53165 (canonical copy
research/log/2026-11-29-n11-k19-415107-15m-reescalation-declaration.md,
HEAD pin de0d3cf2, single-owner publish-then-execute).  Kit commit
c7329b1a: research/experiments/n11-twentyfifth-remainder-k19-415107-15m-reescalation-20261129/
(18 files, DECLARATION byte-identical to the canonical copy,
fetch-back 18/18 byte-exact at full length, FRESH-RUN-OK: a fresh
gate pair re-run from the PUBLISHED kit bytes reproduces the
published raws node-exactly and replay-row byte-identically; the
re-run's wall_s 5 differs from the published fresh pair's 4 only
in that bookkeeping field, which is not pinned).

## Result (all MEASURED, fail-closed)

- **k19 (s5 index 415107, key 1152921504606848033:4, legal 87,
  cost-unknown child of the serving class 12264, ladder rank 1
  unknown_now 23 after the k18 adoption; head basis 0efa02ca...
  6,926 rows WIN 234 / LOSS 6,692) resolves LOSS(2) at nodes
  2,543,598 = 17.0% of the 15M exact-replay budget.  This is the
  ELEVENTH consecutive worklist-head row of the k01-k19 chain to
  resolve LOSS (k09, k10, k11, k12, k13, k14, k15, k16, k17, k18,
  k19).  WIN-stop did NOT fire (it is WIN-specific).**
- Fresh post-publication C++ scrutiny gate pair (pinned gate
  sources at commit 154f3b7a: root 9193f5b6, residual micro
  5976935d, quarantine 2e36d694; zig 0.13.0 tarball d45312e6;
  zig c++ -std=c++20 -O2; binary rebuilt on this host sha e7dd2e11,
  host-dependent bookkeeping; fresh cold process per pass):
  p1 = p2 = LOSS(2) nodes 2,543,598 (wall_s 4/4), node-identical,
  raws byte-identical
  dbe1d3dd034bb1e058921e9aeddcb1c05b6bbd69d5ec7006a4470bd09398b3ce
  and node-identical to the disclosed pre-declaration scratch pair
  (scratch raws d4ffb682..., scratch wall_s 5/5) - 6 cold passes
  total on this host, all node-identical; the scratch/fresh pairs
  differ ONLY in the wall_s bookkeeping field (a wall_s-straddling
  pair like k16's, disclosed in the kit).
  GATE-PASS 87,15000000,2,2543598 (gate_runner.sh, FAIL-closed,
  machine-adapted from the published k18 kit runner).
- Gate-binary calibration BEFORE the k19 scratch: the rebuilt
  binary reproduces the published k18 raw node-exactly (k18 input,
  budget 15M, replay row 88,15000000,2,2794769, matching the
  published k18 kit raws 04975a19... on (legal, budget, result,
  nodes); this host wall_s 5 vs the published 5 - wall_s is
  bookkeeping, not pinned).
- Second-implementation corroboration (AMENDMENT, disclosed before
  execution, inherited from the k11-k18 reescalation declarations):
  the published canonical third_impl.js (sha 08ea958f, republished
  in the kit scripts/) agrees on the result.  Fresh
  post-publication pair (--row=k19 --stones=5 --legal=87
  --lo=1152921504606848033 --hi=4 --cap=400000000
  --wallcap=260 --memo-power=22): p1 = p2 = LOSS(2), nodes
  2,889,644, expansions 1,727,390, ttOverwrites 29,038, quads
  95,670, wall_s 9.00 / 8.98, legalDerived 87 == legalIn, reason
  clean - identical passes on all node-level fields and identical
  to the disclosed scratch passes (scratch wall_s 9.21 / 9.17).
  All pre-registered expected values of the declaration confirmed
  with ZERO deviation.  The jsreplay replica runner (sha 84585617)
  remains NOT republished anywhere in main; supersede this
  amendment if a later lane republishes it.
- There is NO earlier stage-1 2M record for k19 (fresh selection
  row); this Part is the first published record for this row.
- Chain resolution-cost record: k01 36.4% @50M-budget lane, k02
  53.6%, k03 17.3%, k04 99.0%, k05 73.1%, k06 16.9%, k07 31.3%,
  k08 14.9%, k09 15.8% (first LOSS), k10 25.2% (second), k11 21.9%
  (third), k12 15.8% (fourth), k13 23.8% (fifth), k14 29.6%
  (sixth), k15 13.6% (seventh), k16 25.4% (eighth), k17 20.4%
  (ninth), k18 18.6% (tenth), **k19 17.0% (ELEVENTH consecutive
  LOSS)**.
- Parallel-lane note: the parallel lane published an independent
  verification of this lane's k18 adoption reaudit (3df5a9f2,
  dual-construction) between the k19 declaration a3c53165 and the
  kit push c7329b1a - subject-disjoint from this Part, no
  interference; this lane's k19 chain is path-independent.

## LOSS-row semantics (no verdict consumed)

The k19 LOSS row is an experiment fact about ONE s5 position.  It
is NOT a verdict for the serving class 12264, NOT a win-hit, and
NOT a coverage event: LOSS rows do not drive owner-class exclusion
in the update8/refresh machinery.  The canonical adoption effects
(census unknown/loss-known deltas, serving-class 12264 unknown_now
23 -> 22 expectation, ladder membership, and the MEASURED owner
union of s5 415107 to be recomputed at the frozen graph per the
k11 reaudit ERRATUM precedent) MUST be pre-measured fresh at the
then-current head before any adoption declaration.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264 and all co-owners included): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.  Next chain step: the
k19 adoption premeasure (k18 premeasure 6b64e6d6 is the mold),
then the k19 canonical LOSS-row adoption, then its reaudit; the
worklist head after k19 adoption is expected to be s5 415108
(key 1152921513196782625:0, legal 87) per the k18 reaudit worklist
pins.
