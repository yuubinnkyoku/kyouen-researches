# The t-parametrization of non-spread lines and the universal proof of (Span)

Session {HHMM}z, 2026-12-23 (fast lane). Addendum 4 to K3051/K3052
(same model and notation as notes/oddq-norm-model.md,
notes/line-orbit-structure.md, notes/class-collapse.md and
notes/pointside-collapse.md). All statements below are proved for
every odd prime q unless marked "verified" (machine check at
q in {3,5,7,11,13,17,19,23}; scripts/t_span.py, outputs/t_span.json).

This note proves the open problem (Span) of K3067 (Thm B(ii) reduction,
Cor 16.2) for every odd prime q, by giving every non-spread isotropic
line a canonical invariant t(L) in GF(q) and computing the profile
matrix and its Gram exactly in terms of quadratic characters.

## 1. The line invariant t

Throughout, L is a non-spread isotropic line with a **normalized basis**
(u, v): m(u,v) = tau tau_K (K3051 (2.4)); m^2 = tau^2 tau_K^2 is then a
constant of the model. Recall from K3051 (2.2)-(2.3):

    G := n^{1+q} - 4 N_u N_v^q  in K,   n = n(u,v),  N_x = x^{1+q^2},
    D_c(L) = m^2 z^2 + 2 t z^{1+q} + (m^2)^q z^{2q},   z = c^{-1},
    t := Tr_{K/GF(q)}(G)/2  in GF(q).                            (1.1)

**Lemma 1.1 (t is well defined).** Any two normalized bases of L differ
by a matrix Lambda in SL_2(GF(q)) (m transforms by det Lambda, and
m = tau tau_K pins det Lambda = 1), and the discriminant D_c of the
binary form f_c on L transforms by det(Lambda)^2 = 1, so the function
z -> D(z) of (1.1) is independent of the normalized basis. The three
characters z^2, z^{1+q}, z^{2q} of K* are pairwise distinct
(2, 1+q, 2q are distinct mod q^2-1), hence linearly independent
(Artin); so the coefficient t of z^{1+q} in (1.1) is a well-defined
invariant t(L) in GF(q) of the non-spread line L. QED

**Lemma 1.2 (sigma- and M-invariance).** t(sigma L) = t(L) and
t(M L) = t(L) for M : x -> tau_K x. In particular t is constant on
the M-pair of line orbits {L, ML} and on every sigma-orbit, hence on
each non-spread M-pair of line orbits.

*Proof.* Both sigma and M are E*- or K*-multiplications preserving the
line spread structure; concretely, for a normalized basis (u,v):
sigma: m(sigma u, sigma v) = sigma^{1+q^2} m(u,v) = m(u,v)
(N_{E/K}(sigma) = 1), n(sigma u, sigma v) = n(u,v),
N(sigma u) = N(u), so G(sigma L) = G(L) and even the basis stays
normalized. M: m(tau_K u, tau_K v) = tau_K^2 m(u,v),
n(tau_K u, tau_K v) = tau_K^2 n(u,v), N(tau_K u) = tau_K^2 N(u).
The basis (tau_K u, delta tau_K v) with delta = tau_K^{-2} in GF(q)*
is normalized (m = tau tau_K again), and then
n -> delta tau_K^2 n = n, N_u -> tau_K^2 N_u,
N_v -> delta^2 tau_K^2 N_v = tau_K^{-2} N_v, so
G(ML) = n^{1+q} - 4 (tau_K^2 N_u)(tau_K^{-2} N_v)^q = G(L)
(tau_K^2 in GF(q)* is fixed by the q-Frobenius). QED

## 2. The tangent values t_P and the profile character formula

Let T_1 = {s in K* : s^{1+q} = 1}, mu = (tau^2)^{q-1} in T_1,
zeta := g2^{q-1} (a generator of T_1 of order q+1). The quadric pairs
P = {i, d-i} (d = class(tau^2), K3051 Lem 1.4) are parametrized by
T_1 modulo the fixed-point-free involution s -> mu/s: the pair with
representative class i carries the c-label u = i + (q+1)/2,
c = g2^u, and

    s_P := c^{q-1} = zeta^u  in T_1,  s_{P'} = mu/s_P for the partner
    class d-i (u' = d - i + (q+1)/2 = u + d - 2i ... concretely
    c_{d-i} = tau^2/c mod GF(q)*, so s_{d-i} = mu/s_P).

**Definition.** For each quadric pair P:

    t_P := -(m^2/2)(s_P + mu/s_P)  in GF(q),
    eps_P := chi_q(2) * s_P^{(q+1)/2}  in {+-1}.                 (2.1)

t_P lies in GF(q) because conjugating gives
-(m^2 mu/2)(1/s_P + s_P/mu)·... = -(m^2/2)(mu/s_P + s_P) = t_P
(using (m^2)^q = m^2 mu, mu^q = 1/mu, s_P^q = 1/s_P).

**Lemma 2.1 (injectivity).** s + mu/s = s' + mu/s' with s, s' in T_1
iff s' in {s, mu/s}. So t_P (P = pair of s up to mu/s) is injective:
the h = (q+1)/2 values t_P are pairwise distinct.

*Proof.* (s - s')(1 - mu/(s s')) = 0; s s' = mu means s' = mu/s. QED

**Lemma 2.2 (tangency).** For a non-spread L and pair P:
D_{c(P)}(L) = 0 (L tangent to both quadrics of P; profile 1+1)
iff t(L) = t_P.

*Proof.* phi_t(s) := m^2 s^2 + 2 t s + (m^2)^q, so
D_c = (z^2/s^2) phi_t(s) (K3051) and
phi_t(s_P) = m^2 s_P^2 + 2 t s_P + m^2 mu = m^2(s_P^2 + mu) + 2 t s_P.
By (2.1), t = t_P iff m^2(s_P^2 + mu) = -2 t_P s_P, i.e. iff
phi_t(s_P) = 0, i.e. iff D_{c(P)} = 0 (z, s nonzero). QED

**Theorem 2.3 (profile character formula).** For every non-spread line
L and every quadric pair P (any class i of P):

    profile_L(i) - 1 = eps_P * chi_q( t(L) - t_P ).               (2.2)

In particular profile_L(i) - 1 depends only on the pair P (not the
class), recovering Cor 14.1 (T1: profile(i) + profile(d-i) = 2), and
the value is 0 exactly at the tangent pair of L.

*Proof.* |L cap Z_c| = 1 + chi_q(D_c) (binary quadratic form count,
K3051 section 2.2). By (1.1) and D_c = (z^2/s^2) phi_t(s):
chi_q(D_c) = (z^2/s^2)^{(q-1)/2} phi_t(s)^{(q-1)/2}. Now
(z^2/s^2)^{(q-1)/2} = z^{q-1} s^{-(q-1)} = (1/s) * s^2 = s
(using z^{q-1} = 1/s and s^{q-1} = s^{-2} on T_1), and at s = s_P:
phi_t(s_P) = 2(t - t_P) s_P (Lemma 2.2 expansion), so
phi_t(s_P)^{(q-1)/2} = chi_q(2) chi_q(t - t_P) s_P^{(q-1)/2}
(2 and t - t_P lie in GF(q)). Multiplying:
chi_q(D_c) = chi_q(2) s_P^{1+(q-1)/2} chi_q(t - t_P) = eps_P chi_q(t - t_P). QED

**Corollary 2.4 (t refines the tangent bijection).** By K3052 Thm B
the asymmetric M-pairs are in bijection with the tangent quadric
pairs; by Lemmas 1.2, 2.2 the asymmetric M-pair tangent at P is
exactly the (unique) M-pair with t = t_P, and twin M-pairs have
t-values outside {t_P : P}. So the multiset of t-values on the
q non-spread M-pairs contains {t_P} exactly once each (h values)
plus (q-1)/2 twin values in GF(q) \ {t_P}, provided the twin values
are distinct and avoid {t_P} - both facts follow from Theorem 4.1
below. (Verified: V2.)

Note the sign convention: replacing the representative class i of P
by d-i replaces s_P by mu/s_P and flips eps_P (since
(mu/s)^{(q+1)/2} = -s^{-(q+1)/2} using mu^{(q+1)/2} = chi_K(tau^2) =
-1), consistent with rho flipping sign under the class swap; the
Gram of section 5 is independent of these choices.

## 3. The pencil quadratic and the vertex nu_p

Fix a point p = <u> (so u is isotropic, B(u,u) = 0) and a vector v_1
with m(u, v_1) = tau tau_K (exists since m_u : E -> K^- is surjective
with kernel uK, K3051 Lem 0.1; v_1 in u^perp, v_1 not in uK).

**Lemma 3.1 (pencil parametrization).** The q non-spread lines
through p are exactly L_rho = span(u, v_1 + rho u tau_K),
rho in GF(q), each once.

*Proof.* Lines through p correspond to the q+1 one-dimensional
subspaces of u^perp / u GF(q); the spread line uK is the class of
u tau_K. The three vectors u, u tau_K, v_1 form a GF(q)-basis of
u^perp (uK = span(u, u tau_K) has m-identically-zero vectors, and
v_1 has m(u, v_1) != 0). Any class other than [u tau_K] has a unique
representative v_1 + rho u tau_K (mod u GF(q)), rho in GF(q), and
m(u, v_1 + rho u tau_K) = tau tau_K != 0, so these are exactly the
non-spread lines through p. QED

Write X = N(u), a = n(u, v_1), C = N(v_1) (all in K), so
a^2 = m^2 + 4 X C (K3051 (2.1) with m = tau tau_K).

**Lemma 3.2 (pencil quadratic).** t(L_rho) = alpha + beta rho +
gamma rho^2 with

    gamma = -8 X^{1+q} tau_K^2  != 0,
    beta  = 4 tau_K (X a^q - X^q a),
    alpha = a^{1+q} - 2 (X C^q + X^q C).

*Proof.* Direct expansion of t = n_rho^{1+q} - 2(X N_rho^q + X^q N_rho)
with n_rho = a + 2 rho X tau_K and
N_rho = rho^2 X tau_K^2 + rho tau_K a + C, using tau_K^q = -tau_K. QED

**Lemma 3.3 (vertex formula).** The vertex value
nu_p := alpha - beta^2/(4 gamma) equals

    nu_p = (tau_K^2/2) * Tr_{K/GF(q)}( tau^2 * X^{q-1} ),         (3.1)

independently of v_1. In particular nu_p depends only on N(u), hence
only on the sigma-orbit of p.

*Proof.* -beta^2/(4 gamma) = (X a^q - X^q a)^2 / (2 X^{1+q}), so

nu_p = a^{1+q} - 2(X C^q + X^q C)
       + [X^{1-q} a^{2q} - 2 a^{1+q} + X^{q-1} a^2]/2
     = (1/2) Tr(X^{q-1} a^2) - 2 Tr(X C^q)        (X^{1-q}a^{2q} is
       the conjugate of X^{q-1} a^2; a^{1+q} cancels)
     = (1/2) Tr(X^{q-1}(m^2 + 4 X C)) - 2 Tr(X C^q)
     = (1/2) Tr(X^{q-1} m^2) + 2 Tr(X^q C) - 2 Tr(X C^q)
     = (1/2) Tr(X^{q-1} m^2)                     (Tr(X^q C) = Tr(X C^q))
     = (tau_K^2/2) Tr(tau^2 X^{q-1})              (m^2 = tau^2 tau_K^2,
                                                   tau_K^2 in GF(q)*). QED

**Lemma 3.4 (label form; nu = -t_P).** With
label(p) = dlog_{g2}(N(u)) mod 2(q+1) and zeta = g2^{q-1}:

    X^{q-1} = zeta^{label(p)},  so
    nu_p = (tau_K^2 tau^2 / 2)( s + mu/s )  with s = zeta^{label(p)}
         = - t_P(s),

where t_P(s) is (2.1) for the pair of s. Hence nu_p has period q+1 in
the label: nu is constant on the two orbits of a class, the 2(q+1)
point orbits carry only the h values -t_P (each exactly 4 orbits:
twice from s ~ mu/s, twice from the period), and
chi_q(gamma_p) = -chi_q(-2) * (-1)^{label(p)}.

*Proof.* X = g2^{dlog X} and label = dlog mod 2(q+1), zeta has order
q+1. (3.1) gives nu_p = (tau_K^2/2) Tr(tau^2 s) =
(tau_K^2/2)(tau^2 s + tau^{2q} s^q) = (tau_K^2 tau^2/2)(s + mu/s)
since s^q = 1/s and tau^{2q} = tau^2 mu. Compare (2.1). For the
parity: chi_q(gamma_p) = chi_q(-8) chi_q(X^{1+q}) chi_q(tau_K^2) =
chi_q(-2) * chi_K(X) * (-1) (K3051 Lem 1.3), and
chi_q(N_{K/GF(q)}(X)) = X^{(q^2-1)/2} = chi_K(X) = (-1)^{dlog X} =
(-1)^{label(p)}. QED

## 4. The t-bijection: every value q^2+1 lines, one M-pair

**Theorem 4.1 (main counting theorem).** For every odd prime q and
every t_0 in GF(q), the number of non-spread isotropic lines L with
t(L) = t_0 is exactly q^2 + 1. Consequently (Lem 1.2) they form
exactly 2 sigma-orbits = 1 M-pair, and

    t : { non-spread M-pairs } -> GF(q)

is a bijection; the asymmetric M-pairs carry exactly the values
{t_P} and the (q-1)/2 twin M-pairs carry exactly
GF(q) \ {t_P}, each value once.

*Proof.* Fix t_0. Count pairs (p, L), p a point, L a non-spread line
with t(L) = t_0 through p. Each such L has q+1 points, and each point
p lies on exactly q non-spread lines (Lemma 3.1), so

    N(t_0) (q+1) = sum_p mult_p(t_0),

where mult_p(t_0) = #{rho : t(L_rho) = t_0} is the root count of the
quadratic (Lem 3.2) t_p(rho) - t_0, i.e.

    mult_p(t_0) = 1 + chi_q( beta^2 - 4 gamma (alpha - t_0) )
                = 1 + chi_q( 4 gamma_p (t_0 - nu_p) )
                = 1 + chi_q(gamma_p) chi_q(t_0 - nu_p).

Summing over all (q+1)(q^2+1) points and grouping by orbit
(orbit size (q^2+1)/2; gamma_p, nu_p constant on orbits by Lem 3.3-3.4):

    sum_p chi_q(gamma_p) chi_q(t_0 - nu_p)
      = -chi_q(-2) * ((q^2+1)/2) * sum_{u=0}^{2q+1} (-1)^u chi_q(t_0 - nu_u).

By Lemma 3.4, nu_{u+q+1} = nu_u (period q+1) while
(-1)^{u+q+1} = -(-1)^u (q+1 even), so the label sum cancels pairwise:
it is identically 0. Hence

    N(t_0) (q+1) = (q+1)(q^2+1),  i.e.  N(t_0) = q^2+1.

The set {L : t(L) = t_0} is sigma-stable and M-stable (Lem 1.2), so
it is a union of line orbits of size (q^2+1)/2; q^2+1 = 2 orbits,
and M (which has no fixed non-spread orbit, K3052 B1) swaps them:
exactly one M-pair per value. Since there are exactly q non-spread
M-pairs (K3052 Thm B) and q values in GF(q), t is a bijection on
M-pairs. Cor 2.4 then pins the asymmetric ones to {t_P} (h distinct
values, h pairs) and the twins to the complement. QED

## 5. The Gram identity and the proof of (Span)

**Lemma 5.1 (classical Jacobi sums).** For a, b in GF(q):

    sum_{t in GF(q)} chi_q(t - a) chi_q(t - b)
      = (q-1) if a = b,  and  = -1 if a != b.

*Proof.* a = b: sum chi_q((t-a)^2) = #{t != a} = q-1. a != b: put
c = b - a != 0; sum_t chi_q(x(x+c)) with x = t - a. For x not in
{0, -c} substitute y = c/x (bijection of GF(q)* onto itself, y != -1):
x(x+c) = c^2 (1+y)/y^2 has character chi_q(1+y), so the sum is
sum_{y in GF(q)*} chi_q(1+y) = sum_{z != 1} chi_q(z) = -1
(the full character sum vanishes). QED

**Theorem 5.2 (exact Gram).** Let h = (q+1)/2, index pairs P by
their representative class. With rho_j(P) = profile_j(i_P) - 1 for the
q non-spread M-pair reps j (K3067 Thm B(iii)), the Gram matrix

    G[P, P'] = 4 sum_j rho_j(P) rho_j(P')

satisfies exactly

    G = 4 ( q I_h - eps eps^T ),   eps = (eps_P)_P.               (5.1)

Its eigenvalues are 4q (multiplicity h-1, on eps^perp) and
4(q - h) = 2(q-1) (on eps); in particular

    rank G = h,   det G = 4^h q^{h-1} (q-1)/2                     (5.2)

for every odd prime q. This proves the diagonal 4(q-1) and the
off-diagonal -4 eps_P eps_P' in {+-4} observed in K3067 Thm B(iii).

*Proof.* By Theorem 4.1 the reps j biject with t in GF(q) with
rho_j(P) = eps_P chi_q(t_j - t_P) (Thm 2.3). So

    G[P,P']/4 = sum_{t in GF(q)} eps_P eps_P' chi_q(t - t_P) chi_q(t - t_P')
              = eps_P eps_P' [ (q-1) delta_{PP'} - (1 - delta_{PP'}) ]

by Lemma 5.1 (the t_P are pairwise distinct, Lem 2.1). This is
(5.1). The spectrum of q I - eps eps^T: eigenvalue q on eps^perp
(dim h-1) and q - eps^T eps = q - h on span(eps) (eps_P^2 = 1).
q - h = (q-1)/2 > 0, so rank = h and det = q^{h-1}(q-h) (matrix
determinant lemma), giving (5.2). QED

**Theorem 5.3 ((Span) is proved).** For every odd prime q the
antisymmetric parts r-_j = r_j - 1 of the profile rows of the q
non-spread M-pair reps span the antisymmetric class space A
(dim h). Hence:

(i) (Span) holds universally; by K3067 Thm B(ii) every rational
    solution of the y-system (a) is a t-family point, and
    Cor 16.2 becomes unconditional: the valid-y set is exactly the
    t-family, 3^h elements, all S-symmetric, m = sum_P t_P;
(ii) the point-side census closed form C((q+1)/2, m/2) for all odd q
    (K1822/K3051 completeness, Cor 17.1) is now conditional on
    Conjecture C' (z-kill) alone.

*Proof.* G is the Gram matrix of the vectors r-_j in the basis
a_P = e_i - e_{d-i} of A (K3067 Thm B(iii)): G = W W^T where W is
the h x q matrix whose columns are the coordinates of the r-_j.
rank(W W^T) = rank(W), so by (5.2) rank W = h = dim A, i.e. the q
vectors r-_j span A. Then K3067 Thm B(ii) applies verbatim. QED

## 6. Machine verification (scripts/t_span.py, outputs/t_span.json)

For q in {3,5,7,11,13,17,19,23}, over the full geometry (all
(q+1)(q^2+1) points, all lines, all 2(q+1) line orbits, all q+1
quadric classes):

- V1: t(L) computed for every non-spread line via (1.1) with the
  normalized basis; histogram: every t_0 in GF(q) is taken by exactly
  q^2+1 lines; t is constant on sigma-orbits and M-pairs; the q
  M-pair t-values are distinct (Theorem 4.1).
- V2: the h values t_P of (2.1) are pairwise distinct and in GF(q);
  the tangent pair of every asymmetric rep has t_j = t_P (Lem 2.2);
  twin t-values avoid {t_P} (Cor 2.4).
- V3: the character formula (2.2) profile_j(i) - 1 =
  eps_P chi_q(t_j - t_P) holds for all q reps x all h pairs
  (Theorem 2.3).
- V4: the Gram built independently from the n-matrix
  (r-_j = (r_j - S r_j)/2 on the basis e_i - e_{d-i}) equals
  4(q I - eps eps^T) entrywise (Theorem 5.2).
- V5: the pencil vertex nu_p (the unique multiplicity-1 value among
  the q non-spread lines through p) equals (3.1) for a representative
  of every point orbit; nu is orbit-constant and label-periodic
  (q+1); the parity-cancellation sum
  sum_{u=0}^{2q+1} (-1)^u chi_q(t_0 - nu_u) = 0 for every t_0
  (the crux of Theorem 4.1); each -t_P value is taken by exactly 4
  orbits (Lem 3.4).
- V6: the discriminant identity (1.1) D_c = m^2 z^2 + 2 t z^{1+q}
  + (m^2)^q z^{2q} against the binary-form discriminant
  B^2 - 4AC, and |L cap Z_c| = 1 + chi_q(D_c), for sample reps x all
  classes.

All checks PASS at all eight primes. New verification range: q = 23
(everything except the q=23 census, which is not needed here).

## 7. Status summary

- (Span) [was open, K3067]: **proved for all odd primes q**
  (Theorems 4.1 + 5.2 + 5.3). Cor 16.2 of K3067 is now a theorem.
- The exact Gram G = 4(qI - eps eps^T) and det
  4^h q^{h-1}(q-1)/2 are new closed forms (Thm 5.2).
- The twin M-pairs are now canonically labeled by
  GF(q) \ {t_P} (Thm 4.1); their internal structure (which value
  goes to which twin pair) is computed by the same machinery but not
  needed for (Span).
- Remaining open for the point-side census: Conjecture C' (z-kill)
  alone (K3067 section 17). The character formula (2.2) reduces the
  z-system analysis to the secant-split structure of Delta_j and
  is the natural next target.
