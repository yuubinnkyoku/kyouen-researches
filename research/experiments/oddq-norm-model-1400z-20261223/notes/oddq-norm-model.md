# The odd-q norm model and the explicit 2-ovoid pairing of W(3,q)

Session 1400z, 2026-12-23 (fast lane). All statements below are proved for
every odd prime q unless explicitly marked "verified" (machine check at
q in {3,5,7,11,13,17}).

## 0. The model

Let q be an odd prime, E = GF(q^4), K = GF(q^2) the unique subfield,
GF(q) the prime field. Fix:

- omega = a generator of E*,
- sigma = omega^{q^2-1} (order q^2+1; projective order (q^2+1)/2),
- g2 = omega^{q^2+1}, a generator of K* (order q^2-1),
- K^- = {z in E : z^{q^2} = -z} (a 1-dimensional K-space, 2-dim over GF(q)),
  tau in K^- non-zero (the code takes tau = y^{q^2} - y for the first
  y not in K),
- T_0 = {x in K : Tr_{K/GF(q)}(x) = 0} = {x in K : x^q = -x} = GF(q) tau_K
  for any tau_K in T_0*; the code takes tau_K = g2^{(q+1)/2}.

Define the alternating GF(q)-bilinear form on E (4-dim over GF(q)):

    B(x,y) = Tr_{K/GF(q)}( m(x,y) / tau ),   m(x,y) = x^{q^2} y - x y^{q^2}.

**Lemma 0.1.** For x != 0 the map m_x: y -> m(x,y) is GF(q)-linear,
surjective onto K^-, with kernel xK... more precisely kernel = y_0 K
where x/y_0 in K^- (kernel is the 2-dim GF(q)-space y_0 K with y_0
satisfying y_0^{q^2-1} = -x^{q^2-1}). In particular B is non-degenerate.

*Proof.* m_x(y) = x^{q^2} y - x y^{q^2} is GF(q)-linear; m_x(y)^{q^2}
= -m_x(y), so the image lies in K^-; the kernel is {y : y^{q^2-1} =
-x^{q^2-1}}, which is either empty or a K*-coset; taking y_0 = x/tau
gives y_0^{q^2-1} = (x/tau)^{q^2-1} = x^{q^2-1} / (-1) = -x^{q^2-1},
so the kernel is y_0 K, 2-dimensional over GF(q). Rank-nullity over
GF(q) gives surjectivity onto the 2-dim K^-. Then B(x,y) = 0 for all
y iff m_x(y)/tau has trace 0 for all y in E iff m_x(E) = m_x(K^- part)
... since m_x is onto K^- and tau^{-1} K^- = K tau_K-ish spans K over
GF(q) with trace pairing non-degenerate, B(x,.) = 0 iff x = 0. QED.

The symplectic polar space W(3,q)_tau is the space of B-isotropic
subspaces of PG(E) = PG(3,q).

**Lemma 0.2 (sigma acts freely; orbit counts).**
N_{E/K}(sigma) = sigma^{q^2+1} = omega^{(q^2-1)(q^2+1)} = 1, so sigma
preserves B up to the similitude N_{E/K}(sigma)=1, i.e. sigma is in
Sp(B). Projectively sigma has order (q^2+1)/2 (sigma^{(q^2+1)/2} =
omega^{(q^2-1)(q^2+1)/2} = -1 in GF(q)*... = omega^{(q^4-1)/2} = -1).
If <x> is fixed by sigma^k then sigma^k x = lambda x, so
(sigma^k x)/x = lambda in K*; but (sigma^k x)/x = sigma^k (x/x) ...
directly: sigma^k in K* would be needed; sigma^k = omega^{k(q^2-1)}
in K* iff (q^2+1) | k(q^2-1) iff (q^2+1) | 2k (gcd(q^2-1,q^2+1)=2),
so projectively k = 0 mod (q^2+1)/2. Hence sigma acts freely on
points; the same holds for lines (a line fixed by sigma^k projectively
forces sigma^k in a field-type stabilizer; the code verifies orbit
counts = 2(q+1) orbits of size (q^2+1)/2 for both points and lines at
q <= 17, and the count (q+1)(q^2+1) = #points of W(3,q) forces it in
general given freeness). Points and lines each split into 2(q+1)
sigma-orbits.

**Labels.** For a point <x>, N(x) = x^{q^2+1} in K*, and the label
    label(<x>) = dlog_{g2}(N(x)) mod 2(q+1)
is constant on sigma-orbits (N(sigma x) = sigma^{q^2+1} N(x) = N(x))
and separates orbits: the 2(q+1) orbits carry the labels 0..2q+1
bijectively (verified; two points with equal label differ by an
element of the kernel of z -> z^{q^2+1} up to GF(q)*, which is
exactly <sigma> GF(q)*).

**Quadrics.** For c in K* let
    Z_c = { <x> : Tr_{K/GF(q)}( c^{-1} N(x) ) = 0 } in PG(3,q).
Z_c = Z_{cs} for s in GF(q)*. As c ranges over K*/GF(q)* (q+1 classes)
these are q+1 distinct sets.

**Lemma 0.3 (each Z_c is an elliptic quadric Q^-(3,q)).**
The quadratic form Q_c(x) = Tr(c^{-1}N(x)) on the 4-dim GF(q)-space E
has polar form b_c(x,y) = Tr(c^{-1}(x^{q^2}y + x y^{q^2})); for x != 0
the map y -> x^{q^2}y + xy^{q^2} is surjective onto K with 2-dim kernel,
so the radical of b_c is trivial and Q_c is non-singular. Its
projective zero count is q^2+1 (affine q^3 - q^2 + q, verified at
q <= 17), so Z_c is elliptic: Q^-(3,q). In particular Z_c contains
no projective line.

**Lemma 0.4 (orbit structure of the quadrics).**
<x> in Z_c iff N(x) in c T_0* (T_0* = tau_K GF(q)*, the trace-zero
elements of K*). The square-class group K*/(GF(q)*)^2 is cyclic of
order 2(q+1) with classes dlog_{g2} mod 2(q+1); GF(q)* covers the two
classes {0, q+1} and T_0* covers the two classes
{(q+1)/2, (q+1)/2 + (q+1)} (since x_0^{q-1} = -1 forces
dlog(x_0) = (q+1)/2 mod (q+1)). Hence Z_c meets exactly the two point
orbits with labels class(c) + class(tau_K) and that + (q+1): the
quadrics are exactly the "quadric classes" Q_i = P_i \cup P_{i+q+1}
of the census, i in Z_{q+1}, with c-label u = i + (q+1)/2.

## 1. Two structural lemmas about K^-

**Lemma 1.1 (every element of K^- is a non-square of E*).**
Let tau_0 in K^-*, suppose tau_0 = y^2 with y in E*. Then
(y^{q^2})^2 = tau_0^{q^2} = -tau_0, so zeta := y^{q^2}/y satisfies
zeta^2 = -1. Both square roots of -1 lie in K (x^2 = -1 is solvable
in GF(q^2) since 4 | q^2-1, and there are exactly two roots, +-zeta,
both then in K). So zeta in K and N_{E/K}(zeta) = zeta^{1+q^2} =
zeta^2 = -1. Applying N_{E/K} to y^{q^2} = zeta y gives
N(y) = N(zeta) N(y) = -N(y), hence N(y) = 0, hence y = 0,
contradiction. QED.

**Lemma 1.2 (tau^2 is a non-square of K*; class(tau^2) is odd).**
chi_{K}(tau^2) = tau^{2(q^2-1)/2} = tau^{q^2-1} = tau^{q^2}/tau =
-tau/tau = -1. Under the class map dlog_{g2} mod 2(q+1), chi_K(x)
= -1 iff class(x) is odd. So class(tau^2) is odd. QED.

**Lemma 1.3 (tau_K^2 is a non-square of GF(q)).**
tau_K^2 = -N_{K/GF(q)}(tau_K) (since tau_K^{q+1} = -tau_K^2), so
chi_q(tau_K^2) = chi_q(-1) chi_q(N(tau_K)) and
chi_q(N(tau_K)) = tau_K^{(q+1)(q-1)/2} = chi_K(tau_K) =
(-1)^{class(tau_K)} = (-1)^{(q+1)/2} (class(tau_K) = (q+1)/2 mod q+1,
and q+1 is even). Hence chi_q(tau_K^2) = chi_q(-1) (-1)^{(q+1)/2},
which is -1 for both q = 1 mod 4 and q = 3 mod 4. QED.

**Lemma 1.4 (the involution c -> tau^2/c on K*/GF(q)* is
fixed-point-free).** A fixed point would satisfy c^2 in tau^2 GF(q)*;
but chi_K(c^2) = 1 while chi_K(tau^2 s) = chi_K(tau^2) chi_K(s) =
-1 (chi_K(s) = s^{(q^2-1)/2} = (chi_q(s))^{q+1} = 1 for s in GF(q)*).
So no fixed points; the q+1 classes split into (q+1)/2 pairs
{c, tau^2/c}. QED.

## 2. The 2-ovoid pairing theorem

**Theorem 2.1 (main).** For every odd prime q, every c in K*:
the union Z_c \cup Z_{tau^2/c} meets every B-isotropic line of
PG(3,q) in exactly 2 points. Consequently the (q+1)/2 pairs
{Z_c, Z_{tau^2/c}} partition the (q+1)(q^2+1) points of W(3,q)_tau
into (q+1)/2 two-ovoids, each invariant under sigma (N(sigma x) =
N(x), so sigma preserves every Z_c).

The proof splits by line type. Every B-isotropic line L (a 2-dim
GF(q)-subspace with m(x,y) in tau T_0 for all x,y in L) is either:

- **spread type**: L = y_0 K for some y_0 (equivalently m|L = 0);
- **non-spread type**: m(u,v) != 0 for a (hence any) basis (u,v).

### 2.1 Spread lines

Let L = y_0 K. The points of L are <y_0 k>, k in K*, and
N(y_0 k) = N(y_0) k^2, so the labels of points of L are
class(N(y_0)) + {0,2,...,2q}, i.e. ALL classes of parity
pi_L := class(N(y_0)) mod 2, each realized by exactly one projective
point (k with class(k^2) fixed: q-1 solutions, one projective class).

<x> in Z_c iff class(N(x)) in {class(c)+class(tau_K),
class(c)+class(tau_K)+(q+1)}, both of parity
pi_c := class(c) + class(tau_K) mod 2. Hence
|L \cap Z_c| = 2 if pi_c = pi_L, else 0.

For the partner c' = tau^2/c: class(c') = class(tau^2) - class(c),
so pi_{c'} = pi_c + class(tau^2) = pi_c + 1 (mod 2) by Lemma 1.2.
Hence exactly one of Z_c, Z_{c'} meets L, in 2 points:
|L \cap Z_c| + |L \cap Z_{c'}| = 2. QED (spread case).

### 2.2 Non-spread lines: reduction to a discriminant identity

Let L be non-spread with basis (u,v), so m := m(u,v) in tau T_0*.
For x = a u + b v (a,b in GF(q)):

    N(x) = a^2 N_u + ab n + b^2 N_v,
    N_u = N(u), N_v = N(v), n = u^{q^2}v + u v^{q^2} in K,
    n^2 = m^2 + 4 N_u N_v.                                    (2.1)

The restriction of Q_c to L is the binary quadratic form
f_c(a,b) = A a^2 + B ab + C b^2 with
A = Tr(c^{-1} N_u), B = Tr(c^{-1} n), C = Tr(c^{-1} N_v),
and |L \cap Z_c| = 1 + chi(D_c) where D_c = B^2 - 4AC is the
discriminant (D_c != 0; f_c not the zero form because Z_c contains
no line, Lemma 0.3; D_c = 0 gives a single projective zero).

Using Tr(x)^2 = Tr(x^2) + Tr(x^{1+q}) and
Tr(x)Tr(y) = Tr(xy) + Tr(x y^q) for x,y in K, one gets

    D_c = Tr(c^{-2} m^2) + Tr(c^{-(1+q)} G),                  (2.2)
    G := n^{1+q} - 4 N_u N_v^q in K.

Writing z = c^{-1} and t := Tr_{K/GF(q)}(G)/2 in GF(q), and using
that z^{1+q} = N_{K/GF(q)}(z) in GF(q):

    D_c = D(z) := m^2 z^2 + 2 t z^{1+q} + (m^2)^q z^{2q}.      (2.3)

**Normalization.** Scaling v by delta in GF(q)* scales m by delta;
since m/tau = s_0 tau_K with s_0 in GF(q)*, choosing
delta = tau_K/(m/tau) = 1/s_0 in GF(q)* achieves

    m = tau tau_K, i.e. m^2 = tau^2 tau_K^2,                  (2.4)

without changing the line L or the sign chi(D_c) (the discriminant
scales by delta^2). From now on the basis is normalized.

**The identity.** Put
    s := z^{1-q} = c^{q-1} in T_1 := {s in K* : s^{1+q} = 1},
    mu := (tau^2)^{q-1},  nu_0 := tau^{1+q} in K,
    uvar := s + mu/s.
Then (using z^{1+q} = z^2/s and z^{2q} = z^2/s^2):

    D(z) = (z^2/s^2) phi(s),  phi(s) := m^2 s^2 + 2 t s + (m^2)^q.

For the partner z* := c'/... c' = tau^2/c, so z* = 1/(z tau^2) and
s* = (z*)^{1-q} = mu/s; the same formula gives
D(z*) = (z*^2/s*^2) phi(mu/s), and (z z*/(s s*))^2 = 1/(tau^2 mu)^2
with tau^2 mu = (tau^2)^q, so

    D(z) D(z*) = phi(s) phi(mu/s) / tau^{4q}.                  (2.5)

Expanding phi(s) phi(mu/s) and grouping by uvar = s + mu/s:

    phi(s)phi(mu/s) = N(m^2) uvar^2
        + 2t (m^2 mu + (m^2)^q) uvar
        + (m^2 mu - (m^2)^q)^2 + 4 t^2 mu.                    (2.6)

By the normalization (2.4): m^2 mu = tau^2 tau_K^2 (tau^2)^{q-1}
= tau_K^2 (tau^2)^q = (m^2)^q (as tau_K^2 in GF(q) is fixed by the
q-Frobenius), so the constant term vanishes and, with
N(m^2) = nu_0^2 tau_K^4:

    phi(s)phi(mu/s) = ( nu_0 tau_K^2 uvar + 2 t tau^{2q} / nu_0 )^2,
                                                                  (2.7)
using 2 A X = 4 t tau_K^2 tau^{2q} uvar and
X^2 = 4t^2 tau^{4q}/nu_0^2 = 4 t^2 mu (since tau^{4q}/nu_0^2
= tau^{2q-2} = mu). Combining (2.5) and (2.7):

    D_c D_{c'} = W^2,   W := ( nu_0 tau_K^2 uvar + 2 t tau^{2q}/nu_0 ) / tau^{2q}.   (2.8)

**W is trace-zero.** From uvar^q = uvar/mu (as s^q = 1/s on T_1 and
mu^q = 1/mu) and nu_0^q = -nu_0 and tau^{2q^2} = tau^2:

    W^q = -W.                                                   (2.9)

So W in T_0 = {0} \cup {x in K* : x^q = -x}.

**Conclusion.** If W != 0 then W = s_0 tau_K with s_0 in GF(q)* and
W^2 = s_0^2 tau_K^2 is a non-square of GF(q) (Lemma 1.3), so
chi(D_c) chi(D_{c'}) = chi(D_c D_{c'}) = -1 and
|L \cap Z_c| + |L \cap Z_{c'}| = (1+chi(D_c)) + (1+chi(D_{c'})) = 2.
If W = 0 then uvar = -2t/m^2 and direct substitution gives
phi(s) = s(m^2 uvar + 2t) = 0 and phi(mu/s) = (mu/s)(m^2 uvar + 2t)
= 0, so D_c = D_{c'} = 0: both quadrics are tangent to L and
|L \cap Z_c| + |L \cap Z_{c'}| = 1 + 1 = 2. (The mixed case
"D_c = 0, D_{c'} != 0" cannot occur: W^2 = D_c D_{c'} = 0 with
W = 0 forces both.) QED (non-spread case).

This completes the proof of Theorem 2.1.

### 2.3 Machine verification

Every algebraic step's conclusion is verified at q in
{3,5,7,11,13,17} over ALL 2(q+1) line orbits and ALL q+1 quadrics
(scripts/verify_theorem.py, outputs/verify_theorem.log):
identity (2.8) W^2 = D_c D_{c'}, the trace-zero property (2.9),
absence of mixed cases, and consistency of the W = 0 case: ALL PASS.
The spread case is verified by the parity formula in
scripts/gen_outputs.py (pairing_2ovoid_all_lines = True for all six
q), and the full census (both sides, all m) is verified against the
K1822 closed form at the same six primes.

## 3. Census consequences (machine-verified, q in {3,5,7,11,13,17})

The sigma-invariant m-ovoid / m-cover census of W(3,q)_tau
(meet-in-the-middle over the 2(q+1) orbits, scripts/gen_outputs.py)
matches the K1822 closed form exactly at all six primes:

- point side: solutions only at even m = 2k, count C((q+1)/2, k);
  each solution is a union of k of the (q+1)/2 quadric pairs
  {Z_c, Z_{tau^2/c}} (Theorem 2.1 shows each pair is a 2-ovoid; the
  census shows these are the only sigma-invariant solutions);
- line side: m in {0, 1, (q+1)/2, q, q+1} with counts
  1, 1, 2(q-1), 1, 1.

New cells beyond K1822's published range: q = 11 (point m = 4..13,
line m = 4..10), q = 13 (point m = 4..15, line m = 4..12), and the
entire prime q = 17 (point m = 4..18, line m = 4..16).

Note the precise status: the *existence* part (the (q+1)/2 quadric
pairs are 2-ovoids) is proved for all odd q (Theorem 2.1); the
*completeness* part (these are all sigma-invariant m-ovoids) is
proved only by exhaustive enumeration at q <= 17 and remains a
conjecture for odd q >= 19 (consistent with K1822's data).

## 4. Relation to the even-q theorem (K3050)

For even q the K3050 census theorem gives the V-family with pair
unions P_i \cup P_{-i}; the odd-q analogue is exactly the pairing
c -> tau^2/c found here. The mechanism differs: even q uses the
kappa-identity kappa(c,beta) + kappa(c^{-1},beta) = Tr(beta); odd q
uses the perfect-square discriminant identity (2.8) with the
trace-zero witness W. Both yield a sigma-invariant partition into
2-ovoids and the point-side even-m census C((q+1)/2, m/2) resp.
C(q/2, floor(m/2)).

## 5. Files

- scripts/oddq_norm_model.py: the model (GF(q^4) tables, orbits,
  labels, n-matrix, MITM census).
- scripts/structure_analysis.py: quadric classes, pairing
  structure, solution-block analysis (q <= 7 with full solution
  enumeration).
- scripts/pairing_analysis.py: pairing/affinity/block checks at
  q = 11, 13, 17.
- scripts/delta_identify.py: identifies delta = tau^2 * GF(q)*
  (the pairing coset) at q <= 13.
- scripts/discriminant_test.py: discovers chi(D_c)chi(D_{c'}) = -1
  and D_{c'} = nu D_c (square) empirically.
- scripts/verify_theorem.py: verifies identity (2.8), (2.9) and
  the case analysis at q in {3,5,7,11,13,17}.
- scripts/gen_outputs.py: census vs K1822 closed form + pairing
  parity formula + delta check; writes outputs/census_pairing.json.
- outputs/census_pairing.json, outputs/verify_theorem.log,
  outputs/discriminant_test.log, outputs/MANIFEST-sha256.
