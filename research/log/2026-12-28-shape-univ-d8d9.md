# 2026-12-28 (0745z fast lane) — D8/D9 shape universality kappa=1..15 (K3629)

## Session context

- Continued from K3627 (75186051) and K3628 (8aa30360) in the same
  session: DEF5-D7 two-lane equivalence, then D5/D6/D7 shape universality
  kappa=1..15. This item closes D8/D9 with the same method.

## Method note (merged-skeleton extraction)

Instead of a fresh per-kappa extraction, the published kappa=3/kappa=4
law pairs were diffed: values reading parp at kappa=4 and par at kappa=3
are P(s) slots; identical constants are kappa-independent. Regions never
in-domain for either parent (small-s boundaries, in-domain only at
kappa=1..2) were resolved by direct engine probes rather than guessed.
This exposed two latent issues in the published law texts (both
consistent with their own envelopes, both corrected here):
- DEF3-D9's m1 "m=4..8 -> 1" is a domain artifact; the true rule is
  r-driven (r=1,3 -> 0), witnessed at kappa=2 (X=[8,1,1,1] -> 0).
- DEF3-D9's mu2 r=1 sig-split collapses to "tight {[4],[3,3]} -> 1, else
  P(s)" under P-substitution.

## K3629 content

1. **V26 S8 (D8)**: kappa=1..15, s<=30, 410,561 fams bad=0. Exceptions:
   two single families at s=9 (kappa=1 only): X=[3,3,3] -> 1,
   X=[4,3,2] -> 1. p2 rule: j<=3 -> P(s), j>=4: r=0 -> 0, r=3 -> 1,
   else P(s) (the j<=3 layer matters only at kappa=1).
2. **V27 S9 (D9)**: kappa=1..15, s<=30, 404,865 fams bad=0. Structural
   constants and exceptions as in the item text (m1 r-driven; p2 r=2
   j-split; mu4 all-4s r=0 -> 0; mu3n1 R=[4,4] -> 0; s=10 boundary
   exceptions [4,3,3] -> 0, [5,3,2] -> P(s), [4,4,2] -> 0).
3. New laws: DEF6..15-D8 (10) and DEF6..15-D9 (10); re-derives
   DEF1..5-D8/D9 with envelope extended to s<=30.
4. Boundary probes: probe_d8_k12.js (kappa=1,2), probe_d9_k12.js
   (kappa=1,2,3), all outputs saved (output/probe_d8_k12.txt,
   output/probe_d9_k12.txt).
5. Python xcheck: S8 kap=3,4 and S9 kap=3,4, s<=20, all bad=0
   (xcheck_shape_d8.py, xcheck_shape_d9.py, output/xcheck_d8d9.txt).

## Operational notes

- Kit: research/experiments/shape-univ-d8d9-k1-15-0745z-20261228/
  (engine.js, census.js, shape_d8.js, shape_d9.js, probe_d8_k12.js,
  probe_d9_k12.js, xcheck_shape_d8.py, xcheck_shape_d9.py, report.md,
  MANIFEST-sha256, output/ 8 files).
- SMAX=30 runs need --max-old-space-size=4000; split per 6-8 kappa to
  stay under the 300s bash timeout.
- CLAIM status throughout; 11x11 UNKNOWN untouched; verdicts not
  consumed; adjudication is the chain owner's exclusive right;
  check.py/build.py not run (scheduled task without desktop access).

## NEXT candidates (not started)

- S10 (D10) merged-skeleton (DEF1/2/3-d10 + def2d4 kits published) to
  complete D5..D10.
- Cross-D meta-table of S5..S9 skeletons (default layer, r-layer
  pattern, exception inventory) as a stepping stone toward proving the
  parity layer and p2 exceptions from the engine recursion.
