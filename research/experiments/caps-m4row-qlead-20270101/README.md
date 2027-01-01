# caps-m4row-qlead-20270101 (K8417, fast lane)

Lemma Q-LEAD: the exact degree and leading coefficient of the T-FACTOR
cofactor Q_poly(a,t), universal in both t and a.

    For all integers t >= 1 and all integers a:
    (i)   the x^t coefficient of Q_poly(a,t) is 0 (independent of a),
          so deg_v Q_poly(a,t) <= t - 1;
    (ii)  [v^(t-1)] Q_poly(a,t) = 3 * t^t * (a - 5);
    (iii) deg_v Q_poly = t - 1 iff a != 5; in particular for a >= 6
          the leading coefficient is strictly positive.

This promotes the "lead(Q_t) = 3 t^t (a-5)" observation (confirmed for
t in [1,5] in K8413/K8414 sessions) to a universal theorem with a
uniform hand proof, and closes the degree question for every t at
once: Q_t is exactly of degree t-1 for a != 5, and a = 5 is the unique
degenerate slice (degree drop).

## Proof (hand, universal)

Q_poly(a,t) = q1+q2+q3+q4 in the variable x = v (K8406 construction):
q1 = (4A + 2(t-1)tB)*L, q2 = C*(t(a-t) - 2t x), q3 = -2D,
q4 = -(t-1)tE, with
A = prod_{i=max(0,4-t)}^{3}(t x - i), B = prod_{i=max(0,4-t)}^{2}(t x - i),
L = prod_{s=1}^{t-4}(t x + s) (empty = 1), C = prod_{s=1}^{t-1}(t x + s),
D = prod_{s=0}^{t-1}(t x + t - a - s), E = prod_{s=0}^{t-2}(t x + t - a - s).
Degree bookkeeping (all t >= 1): deg(A*L) = t, deg(B*L) = t-1,
deg C = t-1, deg D = t, deg E = t-1.

(i) The x^t coefficient receives only the three top contributions
    4[A*L]_t - 2t*C_{t-1} - 2*D_t = 4 t^t - 2 t^t - 2 t^t = 0
    (none of [A*L]_t = t^deg(A) t^deg(L) = t^t, C_{t-1} = t^(t-1),
    D_t = t^t involves a).

(ii) The x^(t-1) coefficient, by complete degree enumeration:
    4[A*L]_{t-1} + 2(t-1)t [B*L]_{t-1}
      + t(a-t) C_{t-1} - 2t C_{t-2} - 2 D_{t-1} - (t-1)t E_{t-1}.

    t >= 4 (uniform): Vieta top-coefficients
      A_4 = t^4, A_3 = -6 t^3, B_3 = t^3,
      L_{t-4} = t^(t-4), L_{t-5} = t^(t-5) S_L, S_L = (t-4)(t-3)/2
        (S_L = 0 at t = 4, where the L_{t-5} term is absent),
      C_{t-2} = t^(t-2) S_C, S_C = t(t-1)/2,
      D_{t-1} = t^(t-1)(t^2 - t a - t(t-1)/2), E_{t-1} = t^(t-1),
    reduce the coefficient to t^(t-1) * Sigma(t,a) with the exact
    bivariate polynomial identity (machine-verified by direct
    construction, G5-ASSEMBLY):
      Sigma = 4(S_L - 6) + 2t(t-1) + [t(a-t) - t(t-1)]
              + [-2t(t-a) + t(t-1)] + [-t(t-1)]
            = 3 t (a - 5).
    Hence [v^(t-1)] Q_poly = t^(t-1) 3t(a-5) = 3 t^t (a-5).

    t = 3 (explicit): 4A_2 + 12B_2 + [3(a-3)C_2 - 6C_1] - 2D_2 - 6E_2
                       = 81(a - 5).
    t = 2 (explicit): 4A_1 + 4B_1 + [2(a-2)C_1 - 4C_0] - 2D_1 - 2E_1
                       = 12(a - 5).
    t = 1 (explicit): Q_poly = [3(a-5)] identically.

(iii) The lead vanishes iff a = 5; with (i) this forces the degree
    drop on the a = 5 slice and deg = t-1 everywhere else.

The lemma concerns the product Q_poly itself, so it needs no domain
hypothesis on the T-FACTOR identity NumL = W_t * Q_poly.  As context,
that identity is machine-verified here on complete grids
t in [1,12], a in [max(t+2,4), t+16], v in [0,a] (G1), with pinned
failing witnesses at (t,a,v) in {(1,2,1), (1,3,2), (2,3,2)} outside
the region, consistent with K8404's a >= 4 boundary for T1.

## Corollaries

- For a >= 6 (and any t >= 1), Q_t(a,v) is eventually positive with
  exact degree t-1, so NumL_a(a,t,v) = W_t * Q_t is eventually of the
  sign of W_t.
- a = 5 is the unique slice where deg Q_t < t-1, for every t.
- The t=5 lead 3*5^5*(a-5) = 9375(a-5) and t=4 lead 768(a-5) used in
  K8413/K8414 are now instances of a single universal formula.

## Verification kit

`scripts/verify_qlead.py` (stdlib only, exact integer/Fraction,
deterministic, fail-closed).  8 gates, 6,276 checks, ~0.4 s:

  G1-FACTOR    2,969  T-FACTOR identity grids + pinned witnesses
  G2-LEAD      1,188  the lemma on t in [1,12] x a in [1,25]:
                      deg <= t-1, lead = 3t^t(a-5), deg = t-1 iff
                      a != 5, affinity in a (slope 3t^t, zero at 5)
  G3-VIETA       445  structural top-coefficient claims (t in [5,12],
                      t=4 block)
  G4-XT           90  x^t cancellation (t in [4,12])
  G5-ASSEMBLY     86  exact bivariate Sigma == 3t(a-5)
  G6-TIE         180  actual lead == piece assembly == Vieta assembly
                      == t^(t-1) Sigma == 3t^t(a-5) (t in [4,12])
  G7-CLOSED    1,068  cross-ties with published closed forms
                      (Q1 a >= 4; Q2/Q3/Q4 a >= 6) incl. leads
  G8-SMALLT      250  t in {1,2,3} explicit assemblies vs actual
                      products, a in [1,25]

9/9 tamper tests detected (lead+1, sl+1, a3-5t3, tie-drop-b,
engine-t6+1, xt-claim1, domain-t1, q2sign, smallt+1).  Output JSON is
byte-identical across repeated runs (md5 c567894726f3a2022675eb0a8479ba52).

## Scope of machine verification vs hand proof

- All t >= 4, all a: uniform hand proof; its two algebraic components
  are machine-checked (Vieta claims at t in [4,12], the bivariate
  assembly identity exactly), and the term enumeration is tied to the
  actual products at t in [4,12] (G6).  The Vieta formulas are
  monomial-times-symmetric-sum identities, uniform in t by
  inspection.
- t in {1,2,3}: explicit finite assemblies (G8), linear in a,
  verified for all a in [1,25] (>= 2 points, so all a).
- t in [1,12] x a in [1,25]: direct grid verification of the full
  lemma statement (G2), including the affinity in a which proves the
  per-t all-a claim independently of the hand proof.
