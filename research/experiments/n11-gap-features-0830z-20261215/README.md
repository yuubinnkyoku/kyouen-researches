# n11-gap-features-0830z-20261215 (GAPFEATURES, K2392 kit)

Renumbering note: developed as provisional K2391; the
fast lane published K2391 ACH-ASCENT (b98d00fb3d,
08:27:13Z) first, so per the 0330z/0455z precedent this
kit is K2392.  Only the script docstring changed; the
logs and JSON contain no K number and are byte-identical
to the provisional runs (re-verified with 3 fresh runs).

Long lane 0830z session, 2026-12-15.  Closes K2390
next-task (c) by reusing the K2390 kit (split_hybrid.py) parts
A..I verbatim (all published pins reproduce, including the
part-I ext4 menus and oracles) and adding part J.  Same census
as K2370/K2378/K2381/K2384/K2387/K2388/K2389/K2390: 229
synthetic positions, identical generators and LCG constants,
568,836 pairs, 126,518 level-1-UNRESOLVED, 34,847 BOTH / 62,989
ONE / 28,682 NONE route pairs.

## What this kit measures (part J)

The per-(dm2, d2bucket) ext4 menu (2,554,209) leaves 147,563
units to the per-pair tight oracle (2,406,646) and 234,155 to
the published early-brute oracle (2,320,054).  Part J measures
how much of that gap finer A-PRIORI grouping recovers, using
features that are pure O(1) functions of the pair (dx, dy)
(memoized per d-class; the btest stage computes them already,
and for brute-all groups they are memoized lookups counted as 0
units - disclosed):

- g = gcd(|dx|, |dy|) (pair geometry),
- wk = sign+magnitude bucket of T_hi^lat, the GEN-THIGH lattice
  band half-width (W_THRESH grid [-8,-4,-2,-1,-1/2,-1/4,0,
  1/4,1/2,1,2,4,8]; on this census every pair falls in buckets
  0..6, i.e. T_hi^lat <= 0),
- nbd = number of binders (1 or 2; tie vs non-tie of s*),
- exact d2,
- dcls = the sign-canonical displacement class (dx, dy) - the
  FINEST possible a-priori pair key: walk probes and bchecks
  are translation invariant given (dx, dy) (probes are counted
  for every list entry, on-board or not; only evals touch D),
  so the dcls residual against the per-pair oracle is exactly
  the D-content heterogeneity that NO a-priori pair feature can
  see - it is what the coordinator's runtime certificate-
  candidate selection observes.

Group keys (all a-priori, all with the full part-I ext4
candidate set per route):

| key  | definition                    | groups | median | total     |
|------|-------------------------------|--------|--------|-----------|
| db   | (dm2, d2bucket)  [PIN]        | 77     | 1,265  | 2,554,209 |
| dbg  | db + g                        | 300    | 68     | 2,522,184 |
| dbw  | db + wk                       | 205    | 212    | 2,544,252 |
| dbgw | db + g + wk                   | 377    | 65     | 2,521,029 |
| dbd  | (dm2, d2 exact)               | 590    | 81     | 2,517,084 |
| full | (dm2, d2, g, wk, nbd)          | 637    | 77     | 2,515,795 |
| dcls | (dm2, sign-canonical (dx,dy)) | 2,143  | 26     | 2,509,448 |

- **dcls 2,509,448 = 4.86% of naive = NEW BEST SOUND
  CONFIGURATION** on this census (every candidate strategy is
  sound on every pair, so any per-group selection is sound;
  the table is a census fit - 2,143 groups with median size 26
  is heavy overfitting territory, disclosed; on real df-pn
  positions the fit shifts).
- Gaps to the tight oracle (2,406,646): db 147,563 / dbg
  115,538 / dbw 137,606 / dbgw 114,383 / dbd 110,438 / full
  109,149 / dcls 102,802.  A-priori pair features recover at
  most 44,761 = 30.3% of the db gap; the remaining 102,802
  (69.7%) is D-content heterogeneity.
- Feature ranking: g alone recovers 32,025 (the dominant cheap
  feature); the band-width bucket wk alone only 9,957; exact d2
  37,125; the complete cheap signature (full) 38,414; dcls
  44,761.  g and wk are nearly sub-additive (dbgw recovers
  33,180).
- Best-candidate census (per-pair argmin over the ext4 set):
  all 62,989 ONE pairs take a budget variant (B=10^9, i.e. the
  full one-sided walk, on 60,801 pairs; B=0 brute on 2,188);
  NONE pairs: budget 19,638 (Bnf=10^9 on 11,937), scan16
  9,025, cap 19.  staged_k never wins per-pair.
- Residual decomposition (per-pair early-brute gap, >= 0 by
  construction, machine-checked; sums pinned per key):
  under dcls the residual 119,700 (inclusive convention, see
  below) splits one 47,512 / none 72,060 / both 128; by chosen
  family: budget 112,252, brute_all 5,987, scan16 1,190,
  staged_k 255, cap 16; by wk bucket: bucket 6 (narrowest
  bands, -1/4 < T_hi <= 0) carries 42,770; by g: g=1 carries
  75,699.  The residual concentrates exactly where closure vs
  certification depends on D content.

## BOTH-pair convention clarification (measurement note)

The published early-brute oracle (part F, inherited by the
part-I ext* oracles) charges NOTHING for BOTH pairs
(sum_oracle_eb accumulates routes one/none only), so it is a
valid but BOTH-exclusive lower bound.  The BOTH-inclusive
early-brute lower bound charges each BOTH pair min(dm2, 2) = 2
(btest + O(1) BOTH-BINDER-EMPTY certificate):
eb_ext4_incl = 2,320,054 + 2 * 34,847 = 2,389,748.  The tight
oracle is already inclusive (btests = 2 * unresolved covers all
unresolved pairs).  Gaps are reported against both conventions
("to_eb" published / "to_eb_incl" inclusive); the per-pair
decomposition sums are pinned against the inclusive one.

## Verification

- Parts A..I verbatim: all published pins reproduce (part F's
  4,719,084 checks and part I's 6,410,614 checks included).
- Part J re-runs the part-I census loop with the same walks and
  the same soundness checks (J-prefixed labels): resolution
  agreement with the merged walk for every split/hybrid/capped/
  tight walk, final-extreme equality, independent O(1)
  blocker-certificate verification, tight <= merged per pair.
- Part J pins: route counts (34,847/62,989/28,682); per-pair
  ext4 oracles re-derived independently (tight 2,406,646 /
  early-brute 2,320,054); db menu == part-I ext4 (2,554,209);
  every finer key <= db; full <= dbd; dcls <= full; per-pair
  early-brute gap >= 0; decomposition sums == route_total -
  (eb_incl - tests) for db/full/dcls.
- GAPFEATURES_OK checks=8,573,357 failures=0.  Three runs
  byte-identical (run log sha256 c4069dd6..., JSON sha256
  c8a55f8f..., stderr empty).  ~62 s/run.  stdlib only, no
  floats (int + Fraction), no randomness beyond the disclosed
  fixed-seed LCG position generators.

## Epistemic status

All measurements are proof-accounting on the same disclosed
synthetic census; nothing here consumes verdicts or decides any
position's outcome.  The 11x11 empty board remains UNKNOWN.
The per-group strategy tables (including dcls) are census-fitted
values, not universal constants; the finer the key, the heavier
the overfit (dcls: 2,143 groups, median 26 pairs).  The
structural takeaways intended for the coordinator are the
feature ranking (g first), the 30% recovery ceiling of ALL
a-priori pair features, and the concentration of the residual
in budget-strategy groups with narrow bands (wk bucket 6) and
g=1 - i.e. exactly the pairs whose walk-vs-brute crossover
depends on D content, which is what the runtime coordinator
observes.
