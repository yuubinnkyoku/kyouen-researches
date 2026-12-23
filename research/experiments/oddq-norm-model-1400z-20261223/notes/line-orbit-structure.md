# Line-orbit structure of W(3,q)_tau: the tau_K involution and the tangent-pair classification

Addendum to notes/oddq-norm-model.md (same session 1400z, same model and
notation; K3051 = the 2-ovoid pairing theorem proved there). All statements
below are proved for every odd prime q unless marked "verified" (machine
check at q in {3,5,7,11,13,17}, scripts/line_orbit_structure.py,
outputs/line_orbit_structure.log).

## 6. The tau_K involution on lines

Recall tau_K = g2^{(q+1)/2} in T_0* = {x in K* : x^q = -x}; tau_K^2 is a
non-square of GF(q) (Lemma 1.3 of the main notes).

**Lemma 6.1.** M : x -> tau_K x is GF(q)-linear with M^2 = tau_K^2 (a
scalar in GF(q)*), hence a projective involution. It commutes with
sigma (both are multiplications), and
B(Mx, My) = tau_K^2 B(x,y)
because m(tau_K x, tau_K y) = tau_K^{1+q^2} m(x,y) = tau_K^2 m(x,y)
(tau_K in K is fixed by the q^2-Frobenius). So M is a similitude of B:
it permutes the isotropic subspaces, i.e. acts on W(3,q)_tau, and
commutes with sigma, so it acts on the 2(q+1) line orbits.

**Lemma 6.2 (fixed lines = spread lines).** If the 2-space L satisfies
M(L) = L then for any w in L, tau_K w in L, so L contains
span_{GF(q)}(w, tau_K w) = w GF(q)[tau_K] = wK (tau_K not in GF(q));
both are 2-dimensional, so L = wK: a spread line. Conversely
M(y_0 K) = tau_K y_0 K = y_0 K. So the fixed lines are exactly the
q^2+1 spread lines; in particular both spread line orbits are fixed
(as orbits).

**Lemma 6.3 (freeness on non-spread orbits).** If M(L) = sigma^k L for
some k, then applying M again and using M sigma = sigma M:
L = M^2(L) = M sigma^k L = sigma^k M(L) = sigma^{2k} L. Since sigma
acts freely on lines with projective order (q^2+1)/2 (Lemma 0.2) and
(q^2+1)/2 is odd, 2k = 0 mod (q^2+1)/2 forces k = 0 mod (q^2+1)/2,
i.e. sigma^k = +-1, so M(L) = L: L is spread. Hence on line orbits M
is an involution fixing the 2 spread orbits and pairing the 2q
non-spread orbits into q transpositions.

**Lemma 6.4 (action on point labels).** N(Mx) = tau_K^2 N(x), and
2 dlog(tau_K) = q+1 mod 2(q+1) (tau_K in T_0* has dlog in
{(q+1)/2, 3(q+1)/2} mod 2(q+1)). So M shifts every point label by
q+1: it swaps the two point orbits inside every quadric class Z_c,
and it preserves every quadric (Tr(c^{-1} tau_K^2 N(x)) =
tau_K^2 Tr(c^{-1} N(x))).

**Corollary 6.5.** With col(j)_i = nmat[i][j] and the label swap
u -> u+q+1:  col(M j) = swap(col(j))  and profile(M j) = profile(j),
where profile(j)_i = |L cap Z_{c_i}| = nmat[lab i][j] + nmat[lab(i+q+1)][j].

## 7. Tangent lines to a quadric

**Lemma 7.1 (tangent quadrics come in pairs).** By the identity (2.7)
of the main notes, phi(s) = 0 iff phi(mu/s) = 0; and s^2 = mu has no
solution in T_1 (it would give s = +- tau^{q-1} with N(s) = -1). So a
line is tangent to Z_c iff it is tangent to Z_{tau^2/c}, and c != c'.
For spread lines |L cap Z_c| in {0,2} (never tangent). Hence the
1-entries of every line profile are exactly a pair {i, d-i} of quadric
classes (d = class(tau^2) mod (q+1), the class pairing induced by
c -> tau^2/c); in particular the number of tangent quadrics of any
isotropic line is 0 or 2.

**Lemma 7.2 (p^perp is never the tangent plane).** Let p in Z_c,
p != 0. The spread line Kp lies in p^perp: B(p, kp) = 0 for all k in K.
But the tangent plane T_p Z_c = {y : b_c(p,y) = 0} meets Kp in
{kp : Tr(k c^{-1} N(p)) = 0}, a proper subspace, since
k -> Tr(k c^{-1} N(p)) is a nonzero functional on K (c^{-1}N(p) != 0,
trace pairing nondegenerate). So p^perp != T_p Z_c.

**Lemma 7.3 (exactly one isotropic tangent line per point).** The
isotropic lines through p are exactly the q+1 lines through p inside
the plane p^perp (all such lines are isotropic: B(ap+by, a'p+b'y)
vanishes identically since B(p,.) vanishes on p^perp and B is
alternating). p^perp is not tangent to Z_c at p (Lemma 7.2); it is
also not tangent at another point q, because a tangent plane meets the
line-free quadric Z_c in the single touch point, yet p is in
p^perp cap Z_c. So p^perp cap Z_c is a conic: q+1 points including p.
The q other conic points lie on q distinct secant lines through p
(distinct points give distinct lines; three points of Z_c on one line
is impossible), leaving exactly q+1 - q = 1 tangent isotropic line
through p.

**Corollary 7.4 (tangent count).** Z_c has exactly q^2+1 isotropic
tangent lines (one per point; a tangent line touches at one point),
a sigma-invariant set on which sigma acts freely: exactly 2 line
orbits. By Lemma 7.1 these are also the tangent lines of Z_{tau^2/c};
by Lemma 6.4 M preserves Z_c, so the 2 tangent orbits of the quadric
pair {Z_c, Z_{tau^2/c}} form one M-pair.

**Theorem B (line-orbit classification, all odd q).** The 2(q+1)
sigma-orbits of lines of W(3,q)_tau consist of:
1. the 2 spread orbits, fixed by M;
2. (q+1)/2 "asymmetric" M-pairs: the orbits tangent to a quadric pair
   {Z_c, Z_{tau^2/c}}; tangency gives a bijection from asymmetric
   M-pairs to quadric pairs (each quadric pair has exactly one
   M-pair of tangent orbits by Corollary 7.4, and each asymmetric
   orbit is tangent to exactly one quadric pair by Lemma 7.1);
3. (q-1)/2 "twin" M-pairs: the remaining non-spread orbits, tangent
   to no quadric (profiles with entries in {0,2} only).

Counting check: 2 + 2(q+1)/2 + 2(q-1)/2 = 2 + (q+1) + (q-1) = 2q+2
= 2(q+1). [verified at q in {3,5,7,11,13,17}]

**Lemma 7.5 (secant split dichotomy).** Let L be isotropic and
p_1 != p_2 the two points of L cap Z_c. Then t_i = c^{-1}N(p_i) in
T_0* and t_2/t_1 in GF(q)* (it is fixed by the q-Frobenius), so
  label(p_2) - label(p_1) = dlog(t_2/t_1) mod 2(q+1) in {0, q+1}:
the two points lie in the same point orbit (split (2,0)) or in the
two swapped orbits of the class (split (1,1)) according as t_2/t_1
is a square or a non-square of GF(q)*. [Both cases occur; verified:
twin orbits realize only (1,1) splits at q <= 17, asymmetric orbits
also realize (2,0) splits.]

**Corollary 7.6 (tangent => asymmetric column).** If L is tangent to
Z_c at p, the profile entry is 1 with the single point p in one of the
two orbits of the class, so col(L) is not swap-symmetric. Conversely
at q <= 17 every non-tangent orbit has swap-symmetric column
("incidence twins": the two orbits of a twin M-pair have identical
columns and are interchangeable in solutions). The converse direction
(non-tangent => all secant splits (1,1)) is verified at
q in {3,5,7,11,13,17} but not proved.

## 8. Consequences for the line-side census at m = (q+1)/2

**Proposition 8.1 (closure).** M and the complement preserve the set
of sigma-invariant line-side m-covers at m = (q+1)/2: M is a
collineage commuting with sigma (Lemma 6.1), and the complement of an
m-cover is a (q+1-m)-cover = m-cover. [proved]

**Proposition 8.2 (parity constraint).** Let T be a sigma-invariant
line-side m-cover, m = (q+1)/2. Summing the cover condition over the
two point orbits of each quadric class i:
sum_{j in T} profile(j)_i = q+1  (even).
Spread and twin orbits contribute 0 or 2; an asymmetric orbit
contributes 1 exactly at the two classes of its tangent pair
(Lemma 7.1). Hence for every quadric pair P, the number of asymmetric
orbits in T with tangent pair P is even; since exactly 2 such orbits
exist (one M-pair, Theorem B), T contains each asymmetric M-pair
fully or not at all. [proved]

**Conjecture C (verified q in {3,5,7,11,13,17}, not proved).**
Every sigma-invariant line-side m-cover at m = (q+1)/2:
(i) contains exactly one of the 2 spread orbits;
(ii) contains exactly one twin M-pair "by half" (exactly one of its
    two orbits) and every other M-pair fully or not at all
    (asymmetric pairs: proved in Prop 8.2; twin pairs: verified);
(iii) the signature (spread orbit, halved twin pair, member)
    determines the solution uniquely. The signature count
    2 * (q-1)/2 * 2 = 2(q-1) reproduces the K1822 census value.

This explains the line-side census count 2(q-1) structurally and
identifies the m = (q+1)/2 line covers: up to the M-symmetry and the
member choice they are parametrized by a choice of spread orbit and a
choice of twin pair, i.e. by the non-tangent part of the geometry.

## 9. What is proved vs verified

- Proved for all odd q: Lemmas 6.1-6.4, 7.1-7.5, Corollaries 6.5,
  7.4, 7.6 (forward direction), Theorem B, Propositions 8.1, 8.2.
- Verified at q in {3,5,7,11,13,17} (scripts/line_orbit_structure.py):
  all of the above including the unproved converse of Corollary 7.6,
  and Conjecture C (i)-(iii) with the signature bijection and the
  census count 2(q-1) at every q.
- Open: Conjecture C for odd q >= 19; the converse of Corollary 7.6;
  a structural formula for which twin pair is halved (the signature
  bijection is verified but the "forced rest" is not yet described
  in closed form).
