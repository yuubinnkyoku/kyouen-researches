# 2027-01-01 0820z fast lane (continued): Lemma Q-LEAD (K8417)

## Context

Continuing the 0820z fast-lane session after publishing K8413
(T4-EXACT, commit 72159926) and K8414 (T5-EXACT, commit f51d9a48,
fetch-back 6/6 match).  Both K8414's Q5 closed form and K8413's Q4
closed form exhibited lead coefficient 3*t^t*(a-5), and the summary
listed "lead(Q_t) = 3t^t(a-5) for general t" as the next small
independent task.  This session executed it.

## What was done

1. Reproduced the K8406 Q_poly product construction exactly and
   re-established the correct evaluation convention (Q_poly is a
   polynomial in v; peval(Qp, v), NOT peval(Qp, t*v)) against the
   published kit verify_t5exact.py G-gate.  An early exploration
   script (t5explore.py) had used the tv convention in its fitting
   step; the published Q5C closed form is unaffected (it was
   cross-validated against the v convention in the K8414 kit).
2. Verified the lead conjecture numerically: t in [1,12] x a in
   [1,25], zero violations; also deg <= t-1 everywhere and
   deg = t-1 iff a != 5.
3. Derived the uniform hand proof for t >= 4:
   - degree bookkeeping deg(A*L)=t, deg(B*L)=t-1, deg C=t-1,
     deg D=t, deg E=t-1 (all t >= 1);
   - x^t cancellation 4t^t - 2t^t - 2t^t = 0 (a-independent);
   - x^{t-1} assembly with Vieta top-coefficients reducing to
     t^{t-1} * Sigma, Sigma = 3t(a-5) exact bivariate identity;
   - explicit finite assemblies for t in {1,2,3}:
     t=3: 81(a-5), t=2: 12(a-5), t=1: 3(a-5).
   Two sign errors in the hand derivation were caught by the kit
   gates during development (the bivariate p4 piece must be
   -(t^2+t)+2ta, not -(t^2-t)+2ta; an early wrong reading of
   B_2 as -3t^3 instead of -3t^2 was also caught) - the G5/G6
   tie structure did its job.
4. Mapped the T-FACTOR identity domain as context: holds on
   t in [1,12], a in [max(t+2,4), t+16], v in [0,a] complete
   grids; pinned failing witnesses (1,2,1), (1,3,2), (2,3,2).
   Note: an earlier exploration script computed "failures" with
   the wrong (tv) evaluation convention; with the correct
   convention the small-a failure set is sparser.  K8406's title
   domain "a >= 2, 1 <= t <= a-1" is not fully consistent with
   the observed failures at (t,a) in {(1,2),(1,3),(2,3)}; the
   K8406 kit's own grid ranges should be re-checked in a future
   session before making any claim (observation only, unverified).
5. Built the verification kit verify_qlead.py: 8 gates, 6,276
   checks, ~0.4 s, deterministic (md5 c567894726f3a2022675eb0a8479ba52,
   4 identical runs), 9/9 tampers detected
   (lead+1, sl+1, a3-5t3, tie-drop-b, engine-t6+1, xt-claim1,
   domain-t1, q2sign, smallt+1).

## Result

Lemma Q-LEAD (K8417): for all integers t >= 1 and all integers a,
the x^t coefficient of Q_poly(a,t) is 0 and
[v^{t-1}] Q_poly(a,t) = 3 t^t (a-5); deg = t-1 iff a != 5.
This closes the degree/lead question for the T-FACTOR cofactor
universally and turns the K8413/K8414 lead observations into a
single formula.

## Next tasks (for the next run)

- k=6 EXACT (d_6(0)|(a,v) complete zero set): Q6 closed form from
  the K8406 product (lead 3*6^6*(a-5) = 139968(a-5) now guaranteed
  by K8417); check the a=7,8 slices for KMAP-observed violations;
  expected to need explicit per-a polynomials for small a and a
  PAIR-65 analogue for the outer regime.
- Re-check K8406 kit grid ranges vs its title domain "a >= 2"
  (see item 4 above; observation only).
