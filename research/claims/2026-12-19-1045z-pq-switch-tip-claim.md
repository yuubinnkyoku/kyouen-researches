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

- IN PROGRESS as of 10:31Z.
