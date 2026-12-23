# The quadratic characterization of the twin t-values (and an
# alternative route to the t_P distinctness)

Session 2115z (fast lane), 2026-12-23. K item: K3099. Two model-side lemmas about the
odd-q norm model of the point-side/line-side class systems, both proved
for every odd prime q:

  * Lemma MU: the partner-class constant mu of K3071 equals
    zeta^d = conj(m^2)/m^2, and the trace image of the norm-1 torus
    under v -> Tr(m^2 v) has fibers exactly equal to the quadric-pair
    orbits {j, d-j}. This gives an alternative proof of the
    distinctness of the t_P (R4; first proved in K3071 by the
    s + mu/s injectivity) and the closed form t_P = Tr(m^2 zeta^{i(P)})/2.
  * Lemma TWIN: with N = N(m^2) = m^2 * conj(m^2) in GF(q) (a
    NONSQUARE, proved here from R4 by counting), the twin t-values are
    exactly {t in GF(q) : chi_q(t^2 - N) = +1} and the asymmetric
    (pair) values are {chi_q(t^2 - N) = -1}. K3071 Thm 4.1 identified
    the twins only implicitly, as GF(q) \ {t_P}; this note makes the
    split explicit by a single quadratic character.

Everything is elementary (one conic-intersection count, one classical
character sum). The twin characterization is the t-level analogue of
the line-level sigma dichotomy of K3077 (Theorem SZ: twin M-pair iff
deck involution elliptic iff A^2+BC nonsquare); the zkill sigma_t
tables (q <= 31, this session extended them with the full C' DFS at
q = 29/31) cross-check sigma = -1 <=> twin against Lemma TWIN.

Session record (parallel work, NOT republished here): this session
independently derived the full line-side classification theorem CL
(interpolation polynomial of degree h-1 at the h distinct pair values
+ integer norm identity ||Fw||^2 = q||w||^2 - sigma^2 + box dichotomy),
including universal proofs of Prop 2.3 (constants) and CL3 (mixed
values on twins), and machine verification of all ingredients
(P1-P11, q <= 23 full + light at larger primes). The parallel fast
lane session 2100z published the same theorem (via power sums, Newton
identities and square rigidity, with a broader verification suite) at
20:53:49Z, about ten minutes ahead, and updated K3079 to proved. The
present kit is therefore published only for its unique content
(Lemmas MU/TWIN and their verification); its P5-P11 checks double as
an independent second implementation confirming the CL ingredients
(rho constancy, formula solutions against the original class rows,
collapse match, census, CL3) at q <= 23.

## 0. Setup

As in notes/line-collapse.md (1717z kit) and K3071: g2 a fixed
generator of K* = GF(q^2)*, zeta = g2^{q-1} (norm-1 torus, order q+1),
tau_K = g2^{(q+1)/2} (tau_K^q = -tau_K; tau_K^2 is a nonsquare of
GF(q), K3071 Lem 1.3), m2 = tau^2 tau_K^2, d = Klog(tau^2) mod (q+1)
(the quadric-pair involution is i -> d - i), and

    t_P = -(m^2/2)(s_P + mu/s_P),  s_P = -zeta^{i(P)}

per quadric pair P (K3071 Lem 2.1-2.2; the partner class d - i carries
mu/s_P). N := N_{K/GF(q)}(m^2) = m2 * conj(m2) lies in GF(q).
Tr(x) = x + conj(x) = x + x^q.

## 1. Lemma MU (mu = zeta^d; trace fibers = pair orbits)

**(a) zeta^d = conj(m2)/m2, so mu = zeta^d.** d = Klog(tau^2) mod (q+1)
gives tau^2 = g2^{d + k(q+1)}, so (tau^2)^{q-1} = zeta^d. But also
conj(m2)/m2 = tau^{2q} tau_K^{2q}/(tau^2 tau_K^2) = tau^{2(q-1)}
(because tau_K^q = -tau_K). Hence zeta^d = conj(m2)/m2. Since the two
s-values of a quadric pair are s_P = -zeta^{i(P)} and mu/s_P (K3071),
their product is mu = s_P * (mu/s_P) = zeta^d. QED

**(b) Trace is orbit-constant.** Tr(m2 zeta^{d-j})
= m2 zeta^d zeta^{-j} + conj(m2) zeta^{j-d} = Tr(m2 zeta^j), using (a)
and conj(zeta) = zeta^{-1}. QED

**(c) Trace fibers have size <= 2.** If Tr(m2 u) = Tr(m2 u') =
Tr(m2 u'') for three distinct torus elements, then m2(u-u') and
m2(u-u'') are trace-zero, i.e. on the anti-line tau_K GF(q); so u', u''
lie on the affine line u + c GF(q), c = m2^{-1} tau_K. The torus is
the nondegenerate conic {N(x) = x^{1+q} = 1} of K = GF(q)^2 (N(a+b
tau_K) = a^2 - b^2 tau_K^2 is nonsingular: N(x) = 0 iff x = 0), and on
that line the norm is 1 + lam Tr(u conj(c)) + lam^2 N(c), a genuine
quadratic in lam (N(c) != 0), with at most 2 roots. QED

By (b)+(c) the fiber of j is exactly the orbit {j, d-j}: the pair
representatives parametrize the fibers. Therefore

    t_P = Tr(m2 zeta^{i(P)})/2

(the trace form of the K3071 formula, by (a): -(m^2/2)(s_P + mu/s_P)
= (m^2 zeta^i + conj(m^2) zeta^{-i})/2), and the h values t_P are
distinct. This is R4; K3071 proves the same distinctness via
s + mu/s = s' + mu/s' iff s' in {s, mu/s}, and (a) identifies mu.

## 2. Lemma TWIN (quadratic characterization of the twins)

Let theta(x) = x^2 - N in GF(q).

**(a) chi_q(theta(x)) = -1 => x is an asymmetric value.** The roots of
v^2 - 2xv + N = 0 are v = x +- s, s^2 = theta(x). If theta(x) is a
nonsquare then s = tau_K c, c in GF(q)*, conj(s) = -s, and
N(v) = (x+s)(x-s) = x^2 - s^2 = N for both roots, with Tr(v) = 2x; so
v = m2 u with u = v/m2 in the torus, and x = t_P for the pair of u's
orbit (Lemma MU). QED

**(b) N is a nonsquare.** The classical Jacobi sum of K3071,
sum_t chi(t-a)chi(t-b) = -1 (a != b), gives sum_x chi(x^2 - c) = -1
for every c != 0, so #{x : chi(x^2 - c) = -1} = (q+1)/2 = h when c is
a nonsquare (chi(x^2 - c) = 0 then has no solution) and (q-1)/2 when c
is a square (two solutions). If N were a square, both x = +-sqrt(N)
would satisfy theta(x) = 0 and x in T (take v = x: N(v) = x^2 = N,
Tr(v) = 2x), so |T| >= h + 2, contradicting the distinctness of the
h values t_P (Lemma MU / K3071). QED

**(c) chi_q(theta(x)) = +1 => x is a twin value.** If x were
asymmetric, x = t_P with some v, N(v) = N, Tr(v) = 2x; the roots of
v^2 - 2xv + N are then v and N/v, both with norm N, and the
discriminant 4 theta(x) would be a square, forcing v in GF(q), i.e.
N = N(v) = v^2 a square - contradiction with (b). QED

By (a) the h asymmetric values exhaust {chi = -1} (both sets have h
elements), so the twins are exactly {chi_q(t^2 - N) = +1}. QED

**Remarks.**

  * The twin set is thus explicitly parametrized: e.g. at q = 29
    (d = 3) the twins are the 14 values with chi(t^2 - N) = +1,
    matching the zkill sigma_t table (sigma = -1) and the twin
    exclusion of the C' DFS pair universe (indices {2, 3} there).
  * K3077 Theorem SZ characterizes the twin M-pairs by the elliptic
    deck involution (A^2 + BC nonsquare, per line, with the normalized
    basis); Lemma TWIN is the corresponding statement on the t-value
    of the pair, with the single universal quantity N = N(m^2).
    Combining the two would say chi_q(A^2 + BC) is determined by
    chi_q(t^2 - N) for the pair's lines; the exact square-class
    relation is not proved here and is left as a watch item.
  * Lemma TWIN gives a square-free proof that the twin count is
    (q-1)/2 and the asymmetric count h, independent of the K3071
    counting argument.

## 3. Verification (scripts/verify_cl_theorem.py)

Per prime, the relevant checks of this kit:
  P1  zeta^d = conj(m2)/m2               (Lemma MU(a); mu = zeta^d)
  P2  Tr(m2 zeta^j) = Tr(m2 zeta^{d-j})  (Lemma MU(b))
  P3  fibers = orbits {j, d-j}; t_P distinct; tP = Tr(m2 zeta^i)/2
      against the model's t_P (Lemma MU)
  P4  N in GF(q), N nonsquare, T = {chi = -1}, twins = {chi = +1}
      (Lemma TWIN; the counts (q+1)/2 / (q-1)/2 included)
  P11 spot checks of the interpolation identity f(t) = S(t) mod q and
      the integer norm identity ||Fw||^2 = q||w||^2 - sigma^2 used by
      the (parallel, published) CL proof
The remaining checks P5-P10 re-verify the published CL theorem's
ingredients with this independent implementation: P5/P6 rho constancy
(K3071 eps closed form; 2100z Lemma R), P7 the formula solutions
against the ORIGINAL class-row system for every twin and
configuration, P8 the collapse-enumerated valid y = trivial + formula
(q <= 23), P9 the census {1,1,2(q-1),1,1}, P10 CL3 mod 2.

Results: q in {3,5,7,11,13,17,19} full PASS
(outputs/verify_cl_full.json), q = 23 full PASS
(outputs/verify_cl_q23.log), q in {29,37} light PASS
(P1-P7, P11; outputs/verify_cl_light.json) - see README for the exact
runs. The zkill sigma_t cross-check (sigma = -1 <=> twin) holds at
q in {29,31} with the full C' DFS (see the 2115z C' claim and the
oddq-zkill-2015z kit outputs).
