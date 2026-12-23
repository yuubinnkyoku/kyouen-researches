# Point-side class collapse of the odd-q census (addendum 3 to K3052/K3053)

Same model and notation as notes/oddq-norm-model.md,
notes/line-orbit-structure.md and notes/class-collapse.md (session 1400z).
All statements below are proved for every odd prime q unless marked
"verified" (machine check at q in {3,5,7,11,13,17,19}; scripts/
pointside_collapse.py and scripts/y_structure_analysis.py, outputs/
pointside_collapse.json, outputs/collapse_1719.log, outputs/
y_structure.json). The companion script scripts/oddq_census_q19.py
extends the complete census to q = 19 (outputs/census_q19.json).

## 13. Setup: the point-side system

Points of W(3,q)_tau fall into 2(q+1) sigma-orbits P_0..P_{2q+1}
(labels u = dlog_{g2}(N_{E/K}(x)) mod 2(q+1)); the quadric classes
i in Z_{q+1} are Q_i = P_i ∪ P_{i+q+1} = Z_c with c-label
u = i + (q+1)/2, and the q+1 classes partition the point set
(K3051 §0). The involution M : x -> tau_K x swaps P_i and P_{i+q+1}
within each class. Line orbits come in M-pairs (K3052 Theorem B):
2 spread orbits (parity-indicator columns, CC1/Lemma 10.1),
(q+1)/2 asymmetric M-pairs (bijective with the tangent quadric
pairs) and (q-1)/2 twin M-pairs (identical columns, CC2/Lemma 11.1);
col(Mj) = swap(col(j)) (Cor 6.5). Write

    d = class(tau^2)  (odd, K3051 Lemma 1.2),
    S = class reflection: (Sy)(i) = y_{d-i}  on Z_{q+1},

so the fixed-point-free involution i -> d-i on Z_{q+1} pairs the
classes into h = (q+1)/2 quadric pairs {i, d-i}; this is exactly the
2-ovoid pairing c -> tau^2/c of K3051 Theorem 2.1.

A sigma-invariant point set is x in {0,1}^{2(q+1)} (orbit indicator),
and it is an m-ovoid iff for every line orbit j

    sum_P x_P nmat[P][j] = m                      (q+1 points per rep line).

## 14. Theorem A (point-side class collapse)

**Theorem A.** For x in {0,1}^{2(q+1)} put, per class i in Z_{q+1},

    y_i = x_{P_i} + x_{P_{i+q+1}} in {0,1,2},
    z_i = x_{P_i} - x_{P_{i+q+1}} in {-1,0,1}.

Then x is an m-ovoid iff:

  (a) y-equations (q+2 rows):
        sum_{i = p mod 2} y_i = m,  p in {0,1}   (the two spread orbits),
        sum_i y_i profile_j(i) = 2m
          for one representative j of every non-spread M-pair,
          profile_j(i) = nmat[P_i][j] + nmat[P_{i+q+1}][j];
  (b) z-equations ((q+1)/2 rows):
        sum_i z_i Delta_j(i) = 0,
          Delta_j(i) = nmat[P_i][j] - nmat[P_{i+q+1}][j],
          for one representative j of every asymmetric M-pair
          (twin pairs give Delta = 0 identically; spread rows
          contain no z);
  (c) coupling: y_i + z_i even and |z_i| <= y_i <= 2 - |z_i|,
    i.e. (y_i, z_i) in {(0,0), (1,1), (1,-1), (2,0)}, equivalently
    x = ((y+z)/2, (y-z)/2) is a 0/1 vector.

*Proof.* Group the 2(q+1) line-orbit equations into M-pairs. Spread:
the column is the parity indicator (Lemma 10.1) and both orbits of a
class carry the same label parity (q+1 even), so the two spread
equations are sum_{i = p mod 2} y_i = m, p = 0, 1; no z appears.
Non-spread M-pair {j, Mj}: by Cor 6.5, nmat[P][Mj] = nmat[MP][j], so

    eq(j) + eq(Mj) = sum_i y_i (nmat[P_i][j] + nmat[P_{i+q+1}][j])
                   = sum_i y_i profile_j(i) = 2m,
    eq(j) - eq(Mj) = sum_i z_i (nmat[P_i][j] - nmat[P_{i+q+1}][j])
                   = sum_i z_i Delta_j(i) = 0.

If j is a twin, col(j) = col(Mj) (Lemma 11.1), so eq(j) = eq(Mj)
identically and the difference equation is vacuous; if j is
asymmetric both survive. Conversely, (a)+(b) reconstruct eq(j) and
eq(Mj) for every M-pair (as half-sum/half-difference) and the spread
equations, and (c) is exactly x in {0,1}^{2(q+1)}. ∎ [proved]

So the point-side census factors: the y-system (a) is a
{0,1,2}-valued system on the q+1 classes with q+2 rows, the z-system
(b) is a sign condition on the antisymmetric part, and (c) couples
them per class. Note y determines m on the V-pairs: if y_i in {0,2}
then z_i = 0 forced by (c); if y_i = 1 then z_i = ±1 forced.

**Corollary 14.1 (profile form of the 2-ovoid theorem).** For every
non-spread rep j and every class i,

    profile_j(i) + profile_j(d-i) = 2.                       (T1)

This is K3051 Theorem 2.1 (Z_c ∪ Z_{tau^2/c} is a 2-ovoid) in profile
form: the rep line meets the paired quadrics Z_c ∪ Z_{c'} in exactly
2 points, all of which lie in the paired classes {i, d-i} of the two
quadrics. [proved; verified T1]

In particular the 2-support {i : profile_j(i) = 2} of any non-spread
rep is a transversal of the quadric pairs (one class per pair for
twins; the tangent pair contributes 1+1 and every other pair 2+0 for
asymmetric reps). [proved]

## 15. Lemma (total sum)

**Lemma 15.1.** Every y satisfying (a) obeys 1·y = 2m.

*Proof.* Double count sum over all 2(q+1) line orbits of profile_j(i)
for a fixed class i. For a point orbit P, sum_j nmat[P][j] = q+1:
#(O_P ∩ L) is constant over L in the orbit of j, so
(q^2+1)/2 · sum_j nmat[P][j] = sum_{lines L} #(O_P ∩ L)
= |O_P| (q+1) = (q^2+1)/2 · (q+1). Summing over the two orbits of
the class, the total is 2(q+1). The two spread orbits contribute 1
(parity indicator, one entry per class); non-spread orbits come in
M-pairs with profile_{Mj} = profile_j (Cor 6.5), so
2(q+1) = 2·1 + 2·sum_reps profile_j(i), i.e. the q non-spread reps
contribute q per class. Summing the q profile rows of (a):
q·2m = sum_i y_i · q. ∎ [proved]

## 16. Theorem B (structure of the y-solutions)

**Definition.** The t-family: y with y_i = y_{d-i} =: t_P in {0,1,2}
for every quadric pair P = {i, d-i}, m = sum_P t_P. Size 3^h.

**Theorem B(i).** Every t-family y satisfies (a). [proved]

*Proof.* Spread rows: d is odd, so each pair {i, d-i} straddles the
two label parities and contributes t_P to both parity sums; each
equals sum_P t_P = m. Profile rows: by (T1),
sum_i y_i profile_j(i) = sum_P t_P (profile_j(i) + profile_j(d-i))
= 2 sum_P t_P = 2m. ∎

**Lemma 16.1.** Sr_j = 2 - r_j, i.e. the antisymmetric part of the
profile row r_j is r-_j := (r_j - S r_j)/2 = r_j - 1 (the all-ones
vector is the symmetric part). [proved, from (T1)]

**Theorem B(ii) (reduction).** Let A = {w in Q^{q+1} : Sw = -w} be
the antisymmetric class space (dim h). If

    span{ r-_j : j non-spread rep } = A,                       (Span)

then every rational solution of (a) is a t-family point; in
particular the valid-y set equals the t-family and has 3^h elements.

*Proof.* Let (y, m) satisfy (a) and put w = y - Sy (antisymmetric).
Spread rows: parity flip by d odd gives e_p · Sy = e_{1-p} · y = m,
so e_p · w = 0. Profile rows: by Lemma 16.1,
r_j · Sy = sum_i y_i (2 - r_j(i)) = 2(1·y) - r_j·y = 4m - 2m = 2m
(using Lemma 15.1), so r_j · w = 0. Since w is antisymmetric and
r_j = 1 + r-_j with 1·w = 0, also r-_j · w = 0 for all j. Under
(Span), w in A ∩ A^⊥ = {0}, so w = 0, i.e. y = Sy; then y is
pair-constant and (a) forces m = sum_P t_P. ∎ [proved]

The homogeneous system H~ in variables (y_0..y_q, m) with rows
[e_p | -1] and [r_j | -2] has kernel exactly the t-subspace
{ (sum_P t_P (e_i + e_{d-i}), sum t_P) } iff (Span) holds
(the forward direction is the proof above; conversely a nonzero
u in A_0 = A ∩ ker(e_0) orthogonal to all r-_j spoils it, since
(y^0 + u, m^0) then solves H~ for any t-family point (y^0, m^0)).
[proved as an equivalence over Q]

**Theorem B(iii) (Gram form).** On the antisymmetric basis
a_P = e_i - e_{d-i} (P = {i, d-i}), the Gram matrix

    G[P, P'] = sum_j (r-_j · a_P)(r-_j · a_P') = 4 sum_j rho_j(P) rho_j(P'),

with rho_j(P) = profile_j(i) - 1 in {-1,0,1}, satisfies:

  - diag: G[P,P] = 4(q-1) for every pair P. [proved: by the case
    analysis of K3051 Theorem 2.1, a non-spread rep line meets the
    pair P = {i, d-i} of quadrics in 2+0 points (profile 2, 0) unless
    it is the tangent line pair of P, which by the tangent bijection
    (K3052 Theorem B / B4) happens for exactly one asymmetric rep;
    that rep has profile 1, 1. So rho_j(P) = 0 for exactly one of the
    q non-spread reps, and ±1 for the other q-1.]
  - offdiag: G[P,P'] = 4·(odd integer) for P ≠ P'. [proved parity:
    all (q-1)/2 twin reps have rho = ±1 on every pair (T1 forces
    profile in {0,2} per class for twins), and among the (q+1)/2
    asymmetric reps exactly the two tangent at P or P' contribute 0,
    leaving (q-1)/2 + (q+1)/2 - 2 = q-2 odd nonzero terms ±1]. Observed value:
    exactly ±1 (i.e. G[P,P'] in {4, -4}) at every q tested.
    [verified q <= 19]
  - (Span) holds iff G is nonsingular on A. rank(G) = h at
    q in {3,5,7,11,13,17,19}. [verified; the universal proof of
    (Span) is open]

**Corollary 16.2.** Under (Span) the y-solution set is exactly the
t-family: 3^h valid y, all S-symmetric, with m = sum t_P.
[conditional on (Span); verified as T3/T4 at q <= 19:
T4 kernel == t-subspace, valid y = 3^h, all S-symmetric]

## 17. Conjecture C' (z-kill; point-side completeness)

By Theorem A + Corollary 16.2, when (Span) holds the point-side
census reduces to: which t-vectors survive the z-system? The
V-family (t_P in {0,2}) forces z = 0 everywhere (coupling (c)),
which solves (b) trivially, giving C(h, m/2) m-ovoids (the K1822
closed form: complete quadric-pair unions). The remaining question:

**Conjecture C'.** For every odd prime q, every mixed t (some
t_P = 1) is killed by the z-system: with K = {i : y_i = 1}, the
forced signs z_i = ±1 (i in K) satisfy no solution of

    sum_{i in K} z_i Delta_j(i) = 0  for all asymmetric reps j.

Evidence (all verified, q in {3,5,7,11,13,17,19}):
  - C1: the z-matrix (Delta rows) has full row rank (q+1)/2 (T6).
  - C2: the collapsed census (y-MITM over {0,1,2} halves + sign
    counting) equals the direct 2^{q+1}-subset MITM census at every
    m; since the direct census equals C(h, m/2) (K1822 form), every
    mixed y contributes 0 sign patterns. Counts: mixed y =
    3^h - 2^h (e.g. 58025 of 59049 at q = 19), all killed.
  - C3: already a single mixed pair (one t_P = 1, all others in
    {0,2}) is killed at q = 7, 11: no 0/4 sign assignment on the
    pair survives the z-rows (the kill does not require
    interactions between mixed pairs).

**Corollary 17.1.** (Span) + Conjecture C' imply the point-side
census closed form C((q+1)/2, m/2) for all odd q (completeness of
the pair-union family), i.e. the point-side half of the K1822/K3051
census conjecture. [conditional]

## 18. Verification summary and the q = 19 census

q = 19 complete census (scripts/oddq_census_q19.py, int-packed MITM;
geometry 102.5 s, census 5.1 + 0.9 s, structure 0.4 s, Conjecture C
0.5 s; outputs/census_q19.json, outputs/run_q19.log):

  - point side, m = 0..20: 1, 0, 10, 0, 45, 0, 120, 0, 210, 0, 252,
    0, 210, 0, 120, 0, 45, 0, 10, 0, 1 = C(10, m/2). MATCH with the
    K1822 closed form. [computed, new cell q = 19]
  - line side: m in {0, 1, 10, 19, 20} with counts 1, 1, 36, 1, 1
    (36 = 2(q-1)). MATCH. [computed, new cell q = 19]
  - structure at q = 19: d = 17, 9 twin M-pairs, 10 asymmetric
    M-pairs, B1-B5 all PASS; Conjecture C PASS (36 solutions,
    18 signatures, forced rest unique per signature); CC0-CC3 PASS.
    [verified]

Point-side collapse cross-check (scripts/pointside_collapse.py):
collapsed census == direct census per m at q = 3, 5, 7, 11, 13, 17
and 19 (q = 19: 59049 + 59049 y-half rows, 32.1 s; outputs/
pointside_collapse.json, outputs/collapse_1719.log). This is an
independent re-derivation of the point-side census by a different
algorithm (class-level {0,1,2} MITM + sign counting vs. orbit-level
0/1 MITM), so the two census computations validate each other.

y-system structure (scripts/y_structure_analysis.py, outputs/
y_structure.json, outputs/ystruct_run.log), q in {11, 13, 17, 19}
(q = 3, 5, 7 run earlier in-session):

    q   d   valid y   T4 kernel==t-subspace   G diag   G offdiag   rank(G)   z-rank
    11  5    729=3^6  True                    40       ±4          6/6       6/6
    13  9   2187=3^7  True                    48       ±4          7/7       7/7
    17 13  19683=3^9  True                    64       ±4          9/9       9/9
    19 17  59049=3^10 True                    72       ±4          10/10    10/10

(diag = 4(q-1) as proved in Theorem B(iii); rank(G) = h = (q+1)/2
is the (Span) claim; z-rank = (q+1)/2 full.)

## Status summary

  - Theorem A (collapse), Lemma 15.1, Theorem B(i), Lemma 16.1,
    Corollary 14.1, diag(G) = 4(q-1), offdiag parity: PROVED for all
    odd primes q.
  - (Span) (equivalently kernel(H~) = t-subspace, equivalently
    rank(G) = h): verified q <= 19, universal proof OPEN.
  - Conjecture C' (z-kill): verified q <= 19 (C1-C3), OPEN.
  - Point-side census C((q+1)/2, m/2): computed q <= 19; for all odd
    q it is conditional on (Span) + C'.
  - Line-side census and Conjecture C at q = 19: computed/verified
    (extends the q <= 17 range of K3052/K3053 by one prime).
