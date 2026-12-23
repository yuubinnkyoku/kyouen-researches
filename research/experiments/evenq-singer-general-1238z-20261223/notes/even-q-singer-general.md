# Even-q Coxeter torus on W(3,q): structure theorems and the complete
# invariant m-ovoid / m-cover census for ALL even q

Session 1238z, 2026-12-23 (high-speed lane). This note extends the
1212z session (kit `evenq-singer-spectrum-1212z-20261223`, item K3049),
which determined the Coxeter-torus-invariant m-ovoid/m-cover census of
W(3,q) for q = 4, 8, 16 by complete orbit-union enumeration and left
the general even-q statement as an explicit conjecture. Here the
conjecture is **proved for every even q**, with the q <= 256 instances
independently machine-verified and the q <= 16 instances verified
element-wise against the full geometry.

Throughout: q = 2^m with m >= 1, K = GF(q^2), E = GF(q^4). We write
Tr_{L/F} for field traces, N_{E/K}(x) = x^{q^2+1} for the norm, and
g_2 = omega^{q^2+1} (a generator of K^*, where omega generates E^*).

## 0. The model

Let sigma = omega^{q^2-1}. Then sigma has order q^2+1 and N_{E/K}(sigma)
= 1. Define the alternating GF(q)-bilinear form on E (a 4-dimensional
GF(q)-space)

    B(x,y) := Tr_{K/GF(q)}(x^{q^2} y + x y^{q^2}).

The middle expression lies in K because it is fixed by the q^2-Frobenius;
B is nondegenerate (for x != 0 the map y -> x^{q^2}y + xy^{q^2} has as
image the whole of K, and Tr_{K/GF(q)}(cz) is a nondegenerate pairing of
K for c != 0). W(3,q) is the symplectic polar space of B: its points are
all points of PG(E) = PG(3,q) (B is alternating, so every point is
isotropic) and its lines are the B-isotropic 2-dimensional GF(q)-subspaces.

sigma lies in Sp(B): B(sigma x, sigma y) = Tr_{K/GF(q)}(sigma^{q^2+1}
(x^{q^2}y + xy^{q^2})) = B(x,y) since sigma^{q^2+1} = 1.

**Labels.** For 0 != x in E put label(<x>) := dlog_{g_2}(N_{E/K}(x)) mod
(q+1) in Z_{q+1}. This is well defined on projective points: if
y = cx with c in GF(q)* then N(y) = c^{q^2+1} N(x) = c^2 N(x), and
squaring is a bijection of GF(q)* = <g_2^{q+1}>, so N(x) and N(y) lie in
the same coset of GF(q)* in K^*. Since N(sigma x) = sigma^{q^2+1}N(x)
= N(x), **sigma preserves labels**. Write

    P_i := { <x> : label(x) = i },  i in Z_{q+1}.

Counting: P_i is the set of points whose norm lies in the coset
c_i GF(q)*, c_i := g_2^i; the preimage of one coset has
(q^2+1)(q-1) nonzero vectors, so |P_i| = q^2+1 projectively, and the
q+1 sets P_i partition the (q+1)(q^2+1) points.

## 1. Freeness and the pencil of representatives

**Theorem 1.** (a) sigma acts freely on points and on lines; both split
into q+1 orbits of size q^2+1, and the point orbits are exactly the P_i.
(b) The pencil of q+1 lines through <1> is a complete system of
representatives for the line orbits.

*Proof.* (a) Points: if sigma^k fixes <x> then x is an eigenvector of
the multiplication map M_{sigma^k} with eigenvalue lambda in GF(q)*.
The eigenvalues of M_{sigma^k} on E/GF(q) are sigma^{kq^j}, j = 0..3.
So sigma^{kq^j} in GF(q)* for some j; its order divides both q-1 and
q^2+1, hence is 1 (q even makes q^2+1 odd and coprime to q-1), so
(q^2+1) | kq^j, and since gcd(q, q^2+1) = 1, (q^2+1) | k. Lines: if
sigma^k (k != 0 mod q^2+1) stabilizes a 2-space U, then U is invariant
under GF(q)[sigma^k]. Now sigma^k has order dividing q^2+1; if it lay
in K^* its order would divide q^2-1 as well, forcing sigma^k = 1. So
sigma^k is in no proper subfield of E containing GF(q), whence
GF(q)[sigma^k] = E, and U is an E-subspace of the one-dimensional
E-space E, i.e. U = 0 or E: contradiction. So both actions are free,
and orbit counts are (q+1)(q^2+1)/(q^2+1) = q+1. Since sigma preserves
labels and |P_i| = q^2+1, each P_i is exactly one point orbit.

(b) The lines through <1> are the 2-spaces inside perp(<1>) =
{y : B(1,y) = 0}. From B(1,y) = Tr_{K/GF(q)}(y^{q^2}+y) =
Tr_{E/GF(q)}(y), perp(<1>) = {y : Tr_{E/GF(q)}(y) = 0}, a 3-space
containing <1>; lines through <1> correspond to points of
perp(<1>)/<1> = PG(1,q): there are q+1. If two pencil lines L, L' were
in the same sigma-orbit, say sigma^k L = L', then applying sigma^{-k}
to the point <1> of L' gives <sigma^{-k}> in L; both <1> and
<sigma^{-k}> lie on the isotropic line L, so B(1, sigma^{-k}) = 0, i.e.
Tr_{E/GF(q)}(sigma^{-k}) = 0. Grouping the four Frobenius conjugates
(using sigma^{-kq^2} = sigma^{k}, because -q^2 = 1 mod q^2+1):

    0 = Tr_{E/GF(q)}(sigma^{-k}) = (sigma^k + sigma^{-k}) +
                               (sigma^k + sigma^{-k})^q
      = Tr_{K/GF(q)}(sigma^k + sigma^{-k}),

so sigma^k + sigma^{-k} in GF(q) and sigma^k satisfies the quadratic
X^2 + (sigma^k+sigma^{-k}) X + 1 over GF(q); hence sigma^k in K^* and,
by the order argument, sigma^k = 1, k = 0. So the q+1 pencil lines lie
in distinct orbits, and by the count in (a) they form a full transversal.
(For L_inf = PG(K) separately: sigma^k L_inf = L_inf would give
sigma^k in K^*, and sigma^k L_inf = L_zeta is impossible because
L_zeta contains <1> while sigma^k L_inf contains <sigma^k> != <1>.) ∎

## 2. The point orbits are elliptic quadrics; P_0 is an ovoid

For i in Z_{q+1} define, on the GF(q)-space E,

    Q_i(x) := Tr_{K/GF(q)}(c_i^{-1} N_{E/K}(x)).

Q_i is a quadratic form (the norm is quadratic over GF(q) with polar
form (x,y) -> x^{q^2}y + xy^{q^2}, and Tr_{K/GF(q)}(c_i^{-1} * ) is
GF(q)-linear). Its zero set is {0} u {x : N(x) in c_i GF(q)*} = {0} u
(the vectors of P_i), so the number of zeros is (q^2+1)(q-1) + 1
= q^3 - q^2 + q. The polar form of Q_i is
(x,y) -> Tr_{K/GF(q)}(c_i^{-1}(x^{q^2}y + xy^{q^2})), which is
nondegenerate by the argument of §0 (c_i^{-1} != 0). A nondegenerate
quadratic form in 4 variables over GF(q) whose zero count is
q^3 - q^2 + 1·q is of elliptic type (the hyperbolic type Q^+(3,q) has
(q+1)^2(q-1) + 1 = q^3 + q^2 - q + 1 zeros; degenerate forms have
fewer). Hence:

**Theorem 2.** Every point orbit P_i is an elliptic quadric
Q^-(3,q) in PG(3,q), cut out by Q_i = 0.

(In particular P_i contains no line of PG(3,q); this is used in §3.)

## 3. The pencil in coordinates and the incidence counts n_{ij}

Fix v in E with Tr_{E/K}(v) = 1, i.e. v^{q^2} = v + 1, and put

    alpha := v^2 + v in K.

Then Tr_{K/GF(2)}(alpha) = 1 by the telescoping sum
sum_{j<2m} alpha^{2^j} = sum_j (v^{2^{j+1}} + v^{2^j}) = v^{q^2} + v
= 1. Every element of E is uniquely z + tv with z,t in K, and
Tr_{E/K}(z + tv) = t.

The pencil through <1> consists of L_inf = PG(K) = <1, K> and, for the
q additive cosets of GF(q) in K, the lines

    L_zeta := <1, zeta + v>_GF(q),  zeta in K/GF(q).

Indeed a 2-space <1, zeta + tv> contains <1> iff B(1, zeta+tv) =
Tr_{K/GF(q)}(t) = 0 iff t in GF(q); for t = 0 this is PG(K) (one line),
and for t != 0, scaling by t^{-1} in GF(q)* and reducing zeta modulo
GF(q) leaves exactly the q cosets.

Points of L_zeta are <s + t(zeta+v)> with (s,t) in GF(q)^2 \ {0}.
Using (zeta+v)^{q^2} = zeta + v + 1:

    N(s + t(zeta+v)) = s^2 + s t + beta_zeta t^2,
    beta_zeta := zeta^2 + zeta + alpha in K.

**Lemma 3.1 (beta avoids GF(q)).** For every zeta, beta_zeta is not in
GF(q).

*Proof.* beta in GF(q) iff beta^q = beta iff
(zeta^q + zeta)^2 + (zeta^q + zeta) = alpha^q + alpha, i.e.
u^2 + u = Tr_{K/GF(q)}(alpha) with u = Tr_{K/GF(q)}(zeta) in GF(q).
The image of u -> u^2+u on GF(q) is the trace-zero subspace
ker Tr_{GF(q)/GF(2)}, but
Tr_{GF(q)/GF(2)}(Tr_{K/GF(q)}(alpha)) = Tr_{K/GF(2)}(alpha) = 1 != 0. ∎

**Counts.** On L_inf = PG(K): points are <g_2^u>, u in Z_{q+1}, with
N(z) = z^2, so label = 2u mod (q+1); since q+1 is odd this is a
bijection u -> label, giving

    n_{i,inf} = 1  for every i.

On L_zeta: the point with t = 0 is <1> (label 0); points with t != 0
scale to t = 1, giving <s + zeta + v>, s in GF(q), with norm
s^2 + s + beta_zeta. By Lemma 3.1 this norm is never in GF(q) (as
s^2 + s in GF(q)), in particular never 0, so

    n_{0,zeta} = 1  for every zeta.

Since P_0 meets every representative line exactly once and the pencil
is a transversal (Theorem 1), and n is constant on line orbits:

**Theorem 3 (P_0 is an ovoid).** P_0 is an ovoid of W(3,q): every line
of W(3,q) meets P_0 in exactly one point. Similarly the line orbit of
L_inf is the Desarguesian spread {PG(cK) : c in E^*/K^*}, which
partitions the points.

## 4. The kappa formula and the 2-ovoid pairing

For i != 0 and a zeta-line, Q_i restricted to L_zeta is

    Q_i(s,1) = Tr(c_i^{-1}) (s^2 + s) + Tr(c_i^{-1} beta_zeta)
             = T_i (s^2 + s) + S_i,

with T_i = Tr_{K/GF(q)}(c_i^{-1}) != 0 (T_i = 0 iff c_i^{-1} in GF(q)
iff i = 0) and S_i in GF(q). The zeros of Q_i on the line are the
solutions of s^2 + s = S_i / T_i; the map s -> s^2+s on GF(q) has image
ker Tr_{GF(q)/GF(2)} and is 2-to-1 (s and s+1). Hence

    n_{i,zeta} = 2 [ Tr_{GF(q)/GF(2)}(kappa_{i,zeta}) = 0 ],
    kappa_{i,zeta} := kappa(c_i, beta_zeta),
    kappa(c, beta) := Tr(c^{-1} beta)/Tr(c^{-1})
                    = (c beta^q + c^q beta)/(c + c^q) in GF(q).

(The last expression shows kappa in GF(q); note c + c^q != 0 for
c = c_i, i != 0.)

**Lemma 4.1 (key identity).** For all c not in GF(q)* and all beta in K:

    kappa(c, beta) + kappa(c^{-1}, beta) = beta + beta^q
                                         = Tr_{K/GF(q)}(beta).

*Proof.* kappa(c^{-1},beta) = (c^{-1}beta^q + c^{-q}beta)/(c^{-1}+c^{-q});
multiplying numerator and denominator by c c^q gives
(c^q beta^q + c beta)/(c^q + c). Adding kappa(c,beta) =
(c beta^q + c^q beta)/(c+c^q), the numerator becomes
(c + c^q)(beta + beta^q). ∎

**Theorem 4 (pair sums / 2-ovoids).** For every i != 0 and every zeta:

    n_{i,zeta} + n_{-i,zeta} = 2,  and n_{i,zeta} in {0, 2}.

*Proof.* Tr_{GF(q)/GF(2)}(kappa(c_i,beta)) +
Tr_{GF(q)/GF(2)}(kappa(c_i^{-1},beta)) = Tr_{GF(q)/GF(2)}(Tr_{K/GF(q)}
(beta)) = Tr_{K/GF(2)}(beta_zeta) = Tr(zeta^2)+Tr(zeta)+Tr(alpha) = 1
(the first two terms cancel, Tr_{K/GF(2)}(alpha) = 1). So exactly one of
the pair has trace 0. ∎

Consequently P_i u P_{-i} meets every line in exactly two points
(2 on zeta-lines by the theorem, 1+1 on spread lines): it is a
**2-ovoid of W(3,q)**, for every even q. The q/2 pairs {i,-i} give q/2
pairwise disjoint 2-ovoids which, together with the ovoid P_0,
partition the point set of W(3,q). (The incidence count n_{ij} is
constant on line orbits, so "every line" follows from the transversal.)

## 5. The Frobenius symmetry F

Let F: x -> x^q on E. Then B(Fx, Fy) = B(x,y)^q = B(x,y) (values in
GF(q)), so F is in Sp(B); (F+1)^4 = F^4 + 1 = 0 and (F+1)^3(x) =
Tr_{E/GF(2)}(x) != 0, so F is unipotent with a single Jordan block of
size 4.

- On labels: N(Fx) = N(x)^q, and dlog(g_2^u)^q·... concretely
  N(x)^q = g_2^{uq} with u = dlog N(x), so label(Fx) = uq = -u mod
  (q+1): **F maps P_i to P_{-i}**, and F^2 fixes every label (N is
  K-valued).
- On the pencil: F(L_inf) = L_inf. F(L_zeta) = <1, zeta^q + v^q>, and
  A := v^q + v lies in K (it is q^2-invariant), with
  Tr_{K/GF(q)}(A) = A + A^q = v + v^{q^2} = 1 (so A not in GF(q)) and
  A^2 + A = (v^2+v)^q + (v^2+v) = Tr_{K/GF(q)}(alpha). Hence

        F(L_zeta) = L_{zeta^q + A}.

  A coset [zeta] is fixed iff zeta^q + A + zeta in GF(q) iff
  Tr(zeta) + A in GF(q) iff A in GF(q): impossible. And F^2 acts on
  cosets as [zeta] -> [zeta^{q^2} + A^q + A] = [zeta + 1] = [zeta].
  So **F partitions the q zeta-lines into q/2 pairs**, and fixes only
  L_inf among pencil lines.
- Incidence symmetry: F maps P_i -> P_{-i} and L_zeta -> L_{F(zeta)},
  so n_{i,F(zeta)} = n_{-i,zeta}.

## 6. The census problem

A sigma-invariant m-ovoid is a union M_S = u_{i in S} P_i, S subset
Z_{q+1}; it is an m-ovoid iff every line meets it in m points, and by
Theorem 1 it suffices to test the pencil. Writing

    eps_{i,zeta} := (-1)^{t_i(zeta)},
    t_i(zeta) := Tr_{GF(q)/GF(2)}(kappa(c_i, beta_zeta)) in {0,1},

so that n_{i,zeta} = 1 + eps_{i,zeta} for i != 0 (check: t = 0 gives
n = 2 = 1+1, t = 1 gives n = 0 = 1-1), the conditions are:

    (L_inf)   |S| = m;
    (zeta)    0 = sum_{i in S, i != 0} eps_{i,zeta}   for all zeta-cosets
              (using |S| = [0 in S] + sum_{i!=0}(1 + eps_{i,zeta})).

Pairing i <-> -i (eps_{-i,zeta} = -eps_{i,zeta} by Theorem 4) with
d_p := [i_p in S] - [-i_p in S] in {-1,0,1} for the pair reps
i_p = 1..q/2, and using eps_{i,F(zeta)} = -eps_{i,zeta} (§5), the q
zeta-equations reduce to the q/2 F-paired ones:

    (C)   sum_p d_p eps_{i_p}(r_lambda) = 0 for F-pair reps r_lambda.

**V-family.** d = 0, i.e. S = ({0} optional) u (complete pairs), always
solves (C): each fully-included pair contributes eps + (-eps) = 0. These
give, for m = 2k or 2k+1, exactly C(q/2, k) solutions with
k = floor(m/2). The m-cover side is analogous (below) and gives the
same count. The census theorem asserts these are ALL solutions.

## 7. The affine structure of t_i (character factorisation)

**Theorem 5.** For i != 0, with

    z_i := c_i^{-1} / Tr_{K/GF(q)}(c_i^{-1}) in K,
    w_i := z_i^{1/2} + z_i,   tau_i := Tr_{K/GF(2)}(z_i alpha),

we have, for all zeta in K:

    t_i(zeta) = Tr_{K/GF(2)}(w_i zeta) + tau_i.

Moreover t_i(zeta + u) = t_i(zeta) for u in GF(q), so t_i descends to a
GF(2)-affine function on the quotient K/GF(q) = GF(2)^m, and
eps_i(zeta) = (-1)^{tau_i} chi_{w_i}(zeta) where chi_w is the character
(zeta mod GF(q)) -> (-1)^{Tr_{K/GF(2)}(w zeta)} of the additive group
K/GF(q).

*Proof.* Since Tr_{GF(q)/GF(2)}(Tr_{K/GF(q)}(x)) = Tr_{K/GF(2)}(x) on K
and Tr_{K/GF(q)}(z_i beta) = Tr_{K/GF(q)}(c_i^{-1}beta)/Tr(c_i^{-1}) =
kappa(c_i, beta), we get t_i(zeta) = Tr_{K/GF(2)}(z_i beta_zeta). Then
with beta_zeta = zeta^2 + zeta + alpha and the char-2 identity
Tr(z zeta^2) = Tr((z^{1/2} zeta)^2) = Tr(z^{1/2} zeta):

    t_i(zeta) = Tr_{K/GF(2)}((z_i^{1/2} + z_i) zeta) + Tr_{K/GF(2)}(z_i alpha).

Coset invariance: beta_{zeta+u} = beta_zeta + (u^2+u), and
kappa(c, beta + g) = kappa(c,beta) + g for g in GF(q) (the numerator
shifts by (c+c^q)g), while Tr_{GF(q)/GF(2)}(u^2+u) = 0. ∎

## 8. The collision lemmas

For c in K^* \ GF(q)^* put z_c := c^{-1}/Tr_{K/GF(q)}(c^{-1}).

**Lemma 8.1.** z_c = z_d  iff  d/c in GF(q)^*.

*Proof.* z_c = z_d iff c^{-1}(d^{-1}+d^{-q}) = d^{-1}(c^{-1}+c^{-q}) iff
c^{-1}d^{-q} = d^{-1}c^{-q} (the c^{-1}d^{-1} terms cancel) iff, after
multiplying by cd, d^{1-q} = c^{1-q} iff (d/c)^{q-1} = 1. ∎

**Lemma 8.2.** z_c + z_d = 1  iff  c d in GF(q)^*.

*Proof.* With A = c^{-1}, D = d^{-1}, T(x) = x + x^q:
z_c + z_d = 1 iff A T(D) + D T(A) = T(A)T(D). The left side is
AD^q + A^qD (the 2AD terms cancel), the right side is
AD + AD^q + A^qD + A^qD^q; the equation is equivalent to
AD = A^qD^q = (AD)^q, i.e. c^{-1}d^{-1} in GF(q)^*, i.e. cd in GF(q)^*. ∎

**Corollary 8.3.** With c_i = g_2^i (i in Z_{q+1} \ {0}):

    w_{c_i} = w_{c_j}  iff  j = i or j = -i.

*Proof.* w_c = w_d iff (z_c + z_d)^{1/2} = z_c + z_d iff
z_c + z_d in GF(2) (the kernel of x -> x^{1/2}+x is GF(2)), i.e.
z_c = z_d or z_c + z_d = 1. By the lemmas this means d/c in GF(q)^* or
cd in GF(q)^*, i.e. g_2^{j-i} in <g_2^{q+1}> or g_2^{i+j} in
<g_2^{q+1}>, i.e. j = i or j = -i mod (q+1). ∎

Note also kappa(cu, beta) = kappa(c, beta) for u in GF(q)^* (numerator
and denominator of the closed form both scale by u), so t_i, w_i, z_i
depend only on the norm coset c_i GF(q)^*, i.e. on the label i.

## 9. The Gram matrix and the census theorem

Let Sigma be the (q/2) x (q/2) matrix with rows the point pairs
p = 1..q/2 (rep i_p) and columns the line F-pairs (rep cosets r_lambda):

    Sigma_{p,lam} = eps_{i_p}(r_lambda) in {+1,-1}.

(Changing the row rep i_p -> -i_p flips a row's sign, changing the
column rep r_lambda -> F(r_lambda) flips a column's sign; the Gram
matrix and |det| are independent of these choices, and by §8 also of
the generator g_2 and of alpha; see §10.)

**Theorem 6 (Gram).** Sigma Sigma^T = (q/2) I. Consequently
|det Sigma| = (q/2)^{q/4} = 2^{(m-1)2^{m-2}} and Sigma is invertible
over Q for every even q.

*Proof.* Fix pairs p, p'. Sum the products eps_i eps_i' over ALL q
cosets. Since eps_i(F zeta) = -eps_i(zeta), the products are F-invariant,
so the full sum equals 2 x (the sum over the F-reps), i.e. twice the
(p,p') entry of Sigma Sigma^T. By Theorem 5,
eps_i(eps_{i'}) = (-1)^{tau_i + tau_{i'}} chi_{w_i + w_{i'}}, and a
character of the additive group GF(2)^m sums to 0 unless it is trivial:
the full sum is q (-1)^{tau_i+tau_{i'}} if w_i = w_{i'} and 0 otherwise.
By Corollary 8.3, w_{i_p} = w_{i_{p'}} iff p = p'. ∎

**Theorem 7 (census, both sides, all even q).** For every even q and
every m in {0, ..., q+1}:

1. The sigma-invariant m-ovoids of W(3,q) are exactly the V-family
   unions ({P_0} optional + complete point pairs); their number is
   C(q/2, floor(m/2)).
2. The sigma-invariant m-covers of W(3,q) are exactly the unions of the
   spread orbit L_inf^orbit (optional) with complete line F-pairs of
   zeta-orbits; their number is also C(q/2, floor(m/2)).

*Proof.* (1) The conditions are (L_inf) |S| = m and (C). By Theorem 6,
(C) forces d = 0, i.e. S is a union of complete pairs plus possibly
{0}; conversely every such S with |S| = m works. For m = 2k the
element {0} must be excluded, for m = 2k+1 included, and k pairs are
chosen among q/2: C(q/2, floor(m/2)) solutions.

(2) A sigma-invariant m-cover is a union of line orbits, T subset of
the q+1 orbits (indexed by the pencil). The cover condition says every
point lies on exactly m lines of the union; by the P = Lm lemma
(double counting: |P_i| = |orbit(L_j)| = q^2+1, so the number of lines
of orbit j through a point of P_i equals n_{ij}) it suffices to check
one point per point orbit, and the conditions become, with
T_zeta the set of chosen zeta-orbits:

    (i = 0)   [L_inf in T] + |T_zeta| = m;
    (i != 0)  [L_inf in T] + |T_zeta| + sum_{j in T_zeta} eps_{i,j} = m,

hence sum_{j in T_zeta} eps_{i,j} = 0 for all i != 0. Pairing the
columns by F (eps_{i,F(j)} = -eps_{i,j}) with e_lam :=
[r_lam in T] - [F(r_lam) in T], the conditions read
sum_lam e_lam eps_{i_p}(r_lam) = 0 for all pairs p, i.e. Sigma^T e = 0.
By Theorem 6, e = 0: T_zeta is a union of complete F-pairs. Conversely
such unions work (each complete F-pair contributes eps + (-eps) = 0 to
every i). Counting as in (1) gives C(q/2, floor(m/2)). ∎

**Corollary 7.1 (K1732 for even q).** For every even q, W(3,q) has an
m-cover for every m in {0..q+1}; dually Q(4,q) has an m-ovoid for every
m in {0..q+1}. This proves the even-q cases of the K1732 completion
conjecture (previously verified for q <= 9, and q = 16 by K3049), with
explicit torus-invariant witnesses.

**Corollary 7.2 (structure, all even q).** W(3,q) admits a partition of
its point set into one sigma-invariant elliptic-quadric ovoid and
q/2 pairwise disjoint sigma-invariant 2-ovoids, and a partition of its
line set into one Desarguesian spread and q/2 "2-spreads" (unions of
two line orbits covering every point twice).

## 10. Independence of the choices

- **alpha.** Any alpha' in K with Tr_{K/GF(2)}(alpha') = 1 is realised by
  some v' with v'^{q^2} = v'+1 (X^2+X+alpha' is irreducible over K, so
  its roots lie in E \ K and are swapped by the q^2-Frobenius). Writing
  alpha' = alpha + s with Tr_{K/GF(2)}(s) = 0, pick xi in K with
  xi^2 + xi = s and map cosets by phi([zeta]) = [zeta'] where
  zeta'^2 + zeta' = zeta^2 + zeta + s (solvable since s is in the image
  of x^2+x on K; the two solutions differ by 1, the same coset). Then
  beta'_{zeta'} = beta_zeta, so all incidences match under phi; phi
  commutes with F (a direct computation using Tr_{K/GF(q)}(s) shift
  cancellation), so the F-pairing, Sigma up to column permutation, the
  Gram matrix, and the census are unchanged. Machine-checked in
  stage1 for two alternative alphas at every q <= 256.
- **generator g_2.** Replacing g_2 by g_2^k (gcd(k,q+1) = 1) permutes
  labels by i -> ik^{-1} mod (q+1), which preserves the pairing
  i <-> -i; by the remark at the end of §8 the rows of Sigma are
  canonical (indexed by norm cosets), so only row labels change.
- **v.** The two choices v and v+1 give the same alpha; different
  choices of v with the same alpha give conjugate pictures (the
  incidence data only depends on alpha and the coset structure).

## 11. What is proved and what is machine-verified

| claim | status |
|---|---|
| Theorems 1-7, Corollaries (all even q) | proved in this note |
| model identities (n matrices, pair sums, F-symmetry, kappa identity, alpha-independence) | machine-verified q = 2..256 (stage1) |
| Sigma Sigma^T = (q/2)I, abs(det) = (q/2)^{q/4} (Bareiss exact + 3 primes), character factorisation on all cosets, w-structure, z-collision lemmas | machine-verified q = 2..256 (stage2; z-lemmas exhaustive q <= 32, 4000 random pairs q = 64,128,256) |
| geometry <-> model bridge: model pencil lines equal geometric pencil lines as point-id sets; kappa counts equal direct counts | machine-verified element-wise q = 2,4,8,16 (stage3; lines enumerated by full brute force for q <= 8, pencil+orbit with element-wise isotropy for q = 16) |
| census incl. element-wise verification of every solution on every line/point | machine-verified q = 2,4,8,16 (stage3), matching C(q/2, floor(m/2)) and the K3049 published values |
| census values for q = 32, 64, 128, 256 | proved (Theorem 7); the model-level ingredients verified at those q by stages 1-2 |

The verification chain is layered so that each theorem step has an
independent machine check at small q and a model-level check at
q <= 256: the geometry-level checks (stage3) use no orbit-counting
shortcuts for q <= 8 (all lines are enumerated by brute force over
point pairs), and every census solution is re-verified element-wise.

## 12. Relations to prior items

- **K3049** (previous session): the census for q = 4, 8, 16 by complete
  enumeration, and the general even-q conjecture. Theorem 7 proves that
  conjecture; the K3049 census values are reproduced by stage3/stage4.
- **K1732**: the completion conjecture "Q(4,q) has m-ovoids for all
  m = 1..q" (equivalently W(3,q) has m-covers for all m), verified for
  q <= 9. Corollary 7.1 proves it for all even q.
- **K1822**: the odd-q contrast. For odd q the Singer-invariant point
  side realises only even m (no invariant ovoid exists, since W(3,q),
  q odd, has no ovoid); for even q the elliptic-quadric orbit P_0 makes
  every m realisable. The mechanism is now explicit: P_0 exists
  because beta_zeta avoids GF(q), which is exactly the condition
  Tr_{K/GF(2)}(alpha) = 1.
- **K1663**: the point side and the line side agree for even q
  (W(3,q) = Q(4,q)); Theorem 7 gives the same census formula on both
  sides, structurally.
- 11x11 lane: no contact; this is W(3,q) geometry. The only exported
  lesson is methodological (orbit-census with element-level
  verification, as in K3049 §7).
