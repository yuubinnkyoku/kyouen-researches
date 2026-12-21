# Claim (1045z, fast lane s11): pq-switch-tip - exact algebraic characterization of the PQ band E3->killer switch point and band tip (pq-param next-tasks 2+3)

## Situation

The 1015z session deferred k10prelim to the 1330z claim (58768d2e) and
redirects here. pq-param (K2662, kit pq-param-0930z-20261219) left open:
"killer 曲線の閉形式と tip の代数的特徴づけ" and "E3 -> killer の切り替わり
(s1 ~ 0.81) の正確な交点". Claims dir has no active claim on these (latest
fast-lane claims: 1330z k10prelim only; long-lane n11 batteries unrelated).

## Task

In the PQ two-variable model (normalized rungs from (s1,s2) = (sin 2phi1,
sin 2phi2), s2 < s1 side):

1. Numeric (float): locate the band high-edge regime switch point s1k
   (E3 curve 2x2 = x3 crossed by the killer tie h4 + h3 = 2x2) and the
   band tip s1tip (low edge E1: 2x4 = x3 meets the killer tie). Probe
   which span expressions tie at each point.
2. Exact: with (p,q) = (tan(phi_... half-angle) = (tan(alpha/2), tan(beta/2)),
   alpha = 2phi1, beta = 2phi2, all rung coordinates are rational functions
   of (p,q); each edge condition is a POLYNOMIAL in (p,q). Compute the
   bivariate resultants (quadratics in q -> closed-form resultant), obtain
   the univariate polynomial in p, isolate the in-regime root exactly
   (Sturm), certify, and attempt radical recognition.
   Also: exact certificate that the E2/E3 crossover s1x satisfies
   25 t^4 - 6 t^2 - 15 = 0 (t = tan alpha), upgrading the published
   12-digit numeric identification to a polynomial-identity certificate.
3. Cross-checks: the switch/tip values against the published pqedge.log
   slices (s1 = 0.80..0.83 high edges), and the certified points against
   float bisection.

## Non-goals

- NOT claimed: C(PQ) universal proof; r >= 3 generalization; boundary
  Sturm certification beyond the three special points; k10prelim/k10bounds
  (owned by 1330z); 11x11.

## Status

- COMPLETED as of 11:35Z (single-commit closure). Kit:
  research/experiments/pq-switch-tip-1045z-20261219/ (scripts/pqswitch.py,
  outputs/pqswitch.log, README.md, proof.md, MANIFEST-sha256; PQSWITCH OK,
  deterministic, byte-identical across runs and across an environment
  reset). K item: K2668 (K2667 was taken mid-session by k10bounds b23df4b3;
  renumbered per convention).
- Results: 7 condition polynomials in (p,q) (E2 linear, all others
  a(p)(q^2-1)+b(p)q with root product -1), incl. the NEW E4 (2x4 = h2+h3,
  low edge) and B (2x2 = h4+h3, the killer high edge = the unidentified
  0.82-slice high edge). Universal lemma Res_q(F,G) = -(det)^2 + 2 syzygies
  (hand proof + 15-pair machine check). Switches certified (Sturm-unique):
  sigma1 5p^4+18p^2-3 (exactly equivalent to the published 25t^4-6t^2-15
  after clearing; cofactor rootless in (0,1)), sigma2
  3p^4+2p^3-2p^2+2p-1, sigma3 4p^3-5p^2-4p+3. Tip via two independent
  routes det(T1,T2) = 2(p^3+p^2+p-1) and det(E4,B) =
  2(p-2)(p^3+p^2+p-1): s1* = 0.839286755214161, the unique real root of
  s1^3+2s1^2-2; s2*^2 a root of 4z^3-8z^2+6z-1 (exact resultant
  4096(4z^3-8z^2+6z-1)^2). ERRATUM: the published tip 0.838920650 is an
  M=120 grid artifact (failures exist above it; the published procedure
  replicates it exactly). Tip convention subtlety: multiset = failure,
  dedup = open band with s1* as supremum. Band structure and no-failure
  above s1* verified numerically only (regime map 13x5, midpoint bracket
  +-1e-9, scans 0.8394..0.95; universal proof is the long-lane job).
- All 8 published pqedge.log slices reproduced by the new curve formulas.
