# Line-side class collapse, the line census, and the classification conjecture CL

Session 1717z, 2026-12-23 (fast lane). The dual of K3067 Thm A: the
class collapse for sigma-invariant line-side m-covers, the resulting
line-side census formula, its character-form reduction via K3071, and
the classification conjecture CL that would close the line-side half
of K1822 for all odd q. Same model and notation as
notes/oddq-norm-model.md, notes/line-orbit-structure.md,
notes/class-collapse.md, notes/pointside-collapse.md and
notes/span-proof.md.

Status legend: statements proved below hold for every odd prime q;
"verified" means machine-checked at the listed primes
(scripts/line_collapse.py, scripts/char_rank.py,
outputs/line_collapse.json, outputs/char_rank.json);
"conjecture" is not claimed universally.

## 0. Setup

Line orbits: 2(q+1), grouped into M-pairs {j, Mj} (M : x -> tau_K x):
2 spread orbits (M-fixed), (q-1)/2 twin pairs, (q+1)/2 asymmetric
pairs (K3052). Point orbits: 2(q+1), grouped into classes
{i, i+q+1} (the M-pairs of point orbits; M permutes point orbits
without fixed points, B1). Write nmat[P][j] for the incidence of the
point orbit P on the line orbit j, a_i for the point orbit of class
index i in Z_{q+1} (so a_{i+q+1} = M a_i).

A line-side m-cover is x in {0,1}^{2(q+1)} (one entry per line orbit)
such that every point orbit lies on exactly m of the chosen line
orbits:

    (Cov_P)   sum_j  nmat[P][j] x_j  =  m    for every point orbit P.

The line-side census at m is the number of such x. K1822 conjectures
the closed form {1, 1, 2(q-1), 1, 1} at m = 0, 1, h, q, q+1
(h = (q+1)/2); it was verified by direct 2^{q+1}-subset enumeration up
to q = 19 (1537z kit).

Two structural inputs, both proved/verified in the earlier kits:

  (D1)  nmat[MP][j] = nmat[P][Mj] for all point orbits P, line orbits
        j. (From B2: the column of the line orbit Mj is the swap of the
        column of j, i.e. nmat[P][Mj] = nmat[swap P][j], and swap
        exchanges the two orbits of each class, in particular
        M P = swap P on orbits. D1 is asserted on every run of
        line_collapse.py.)

  (CC2) twin line M-pairs have Delta = 0 identically: for a twin pair
        {j, Mj}, nmat[P][j] = nmat[P][Mj] for every P (K3067; the twin
        columns are equal, not swapped).

## 1. The dual collapse theorem

**Theorem A' (line-side class collapse).** For each line M-pair
{j, Mj} put

    y_j = x_j + x_{Mj} in {0,1,2},   z_j = x_j - x_{Mj} in {-1,0,1},

and for the two spread orbits s (M-fixed, so the "pair" is degenerate):

    y_s = 2 x_s in {0,2},   z_s = 0.

The coupling is (y_j, z_j) in {(0,0), (1,1), (1,-1), (2,0)} per
non-spread pair and (y_s, z_s) in {(0,0), (2,0)} per spread orbit;
conversely every such (y, z) with the coupling comes from exactly one
x. Then x is an m-cover if and only if, for every class index
i in Z_{q+1},

    (Sy_i)  sum_{non-spread reps j} y_j * profile_j(i)
            + y_{s0} [i even] + y_{s1} [i odd]  =  2m,
    (Sz_i)  sum_{non-spread reps j} z_j * Delta_j(i)  =  0,

where profile_j(i) := nmat[a_i][j] + nmat[a_{i+q+1}][j] (the point-side
profile: the class-summed column of j) and
Delta_j(i) := nmat[a_i][j] - nmat[a_i][Mj] = nmat[a_i][j] -
nmat[a_{i+q+1}][j] (the same Delta as the point-side collapse).
The spread contributions use the parity split of the classes: the
class-summed spread column of a spread orbit s is 2[i = par(s)]
(the spread line meets both point orbits of every class of its
parity, and no orbit of the other parity), so the spread entry
x_s contributes x_s * 2[par] = y_s [par] to the class sum.

*Proof.* Fix a class i and write the two cover conditions (Cov_P) for
P = a_i and P = a_{i+q+1}. Group the line-orbit sum into M-pairs
{j, Mj} plus the two spread orbits. On a non-spread pair,

    nmat[P][j] x_j + nmat[P][Mj] x_{Mj}
      = y_j (nmat[P][j] + nmat[P][Mj])/2
      + z_j (nmat[P][j] - nmat[P][Mj])/2,

and on a spread orbit s the entry contributes y_s nmat[P][s]/2 (z_s
= 0). Adding the two conditions for the class and using D1
(nmat[a_{i+q+1}][j] = nmat[a_i][Mj] and
nmat[a_{i+q+1}][Mj] = nmat[a_i][j]) the z-terms cancel pairwise and
the y-terms add up to sum_j y_j profile_j(i); the spread entries
contribute y_{s0} [i = par(s0)] + y_{s1} [i = par(s1)] as above.
This gives (Sy_i). Subtracting the two conditions instead, the
y-terms cancel by the same D1 identities and the z-terms combine to
sum_j z_j Delta_j(i) = 0, which is (Sz_i). Conversely (Sy_i) and
(Sz_i) recover the two cover conditions as the sum and the difference.
QED

Note the exact duality with K3067 Thm A: there the point-side cover
collapses on point M-pairs with conditions per line orbit; here the
line-side cover collapses on line M-pairs with conditions per class.
The same matrix Delta appears, transposed.

**Corollary 1.1 (census formula).** For every m,

    census[m] = sum over valid y of signcount(y),

where "valid y" ranges over y in {0,1,2}^{q} x {0,2}^2 satisfying
(Sy_i) for all i (at that m), and

    signcount(y) = 2^{#mixed twin pairs}
                   * #{z in {+-1}^{mixed asym pairs} : (Sz) holds}.

Here "mixed" means y_j = 1 (the coupling forces z_j = +-1). Indeed,
given a valid y, the admissible z decompose over pairs: non-mixed
pairs have z_j = 0 forced by the coupling; a mixed twin pair has
Delta = 0 identically (CC2), so its z = +-1 is free (factor 2 each);
the mixed asymmetric pairs have z = +-1 constrained by the linear
system (Sz) over the integers. Each admissible (y, z) gives exactly
one x (the coupling is a bijection on each pair), and Theorem A'
identifies m-covers with the admissible pairs. QED

## 2. Character-form reduction of the y-system

Now use K3071. The non-spread M-pairs biject with GF(q) via
t (Thm 4.1 there): asymmetric pairs carry the h values t_P of the
quadric pairs, twins carry GF(q) \ {t_P}. Write y(t') for the y-value
of the M-pair with t-value t'. The profile character formula
(K3071 Thm 2.3, with the classes of Z_{q+1} grouped into quadric
pairs by the involution i -> d - i) says

    profile_j(i) = 1 + eps_i chi_q(t_j - t_i),

where t_i = t_{P(i)} is the quadric-pair value of the pair containing
class i (a function of the quadric pair only) and eps in {+-1} is a
class quantity with eps_{d-i} = -eps_i (from profile_j(d-i) =
2 - profile_j(i), T1). Summing (Sy_i) over all q+1 classes, the
chi-terms cancel within each quadric pair (eps antisymmetric, t
symmetric), each of the q non-spread columns contributes q+1, and
each spread indicator contributes (q+1)/2:

    (Sum)   sum_{t' in GF(q)} y(t') + (y_{s0} + y_{s1})/2  =  2m.

Subtracting (Sum) from (Sy_i) eliminates the constant parts:

    (Chi_i)  eps_i S(t_i) = R_i,
       S(t)  = sum_{t' in GF(q)} y(t') chi_q(t - t'),
       R_i   = (y_{s0} + y_{s1})/2 - y_{s0}[i even] - y_{s1}[i odd]
             in {0, +-1}.

Within a quadric pair the two equations are consistent
(R_{d-i} = -R_i because d is odd, so the parities of i and d-i
differ, and eps_{d-i} = -eps_i), and the system collapses to h
equations, one per quadric pair P:

    (Eval_P)   S(t_P) = rho_P,   rho_P = R_{i(P)} / eps_{i(P)}
                in {0, +-1},

where i(P) is either class of P. Explicitly: spread (0,0) or (2,2)
gives rho = 0 identically; spread (2,0) gives
rho_P = -(+-1)^{par(i(P))} / eps_{i(P)}, i.e. a definite +-1 pattern
fixed by the model, and similarly (0,2) with the opposite pattern.

So the y-system at m is equivalent to (Sum) + (Eval_P)_{all P}: a
boxed function y : GF(q) -> {0,1,2} whose character transform

    S = F y,   F[t, t'] = chi_q(t - t'),

takes prescribed values rho in {0, +-1} at the h pair points t_P,
with a prescribed total.

**Proposition 2.1 (transform kernel; verified q <= 31).** The matrix
F has rank exactly q - 1: the q character translates t' -> chi(t - t')
span the whole sum-zero hyperplane of Q^q, and the kernel of
y -> S is exactly the constant vectors.

So S determines y up to one additive constant; the box {0,1,2}^q then
pins the constant. (Verified by exact Fraction Gaussian elimination,
scripts/char_rank.py, R2.)

**Proposition 2.2 (evaluation rank; verified q <= 31).** The h x q
evaluation matrix C[P, t'] = chi_q(t_P - t') has rank h. In
particular (Eval_P) is solvable over Q for every rho and its solution
space is an affine space of dimension (q-1)/2.

Note that rank C = h says the h pair rows of F are independent; it
does NOT say S is determined by rho (the kernel of C is larger than
the kernel of F for q >= 5). The selection is done by the box, and
that is exactly what the classification conjecture describes.

**Proposition 2.3 (the rho = 0 backbone; verified q <= 23).**
{y in {0,1,2}^q : C y = 0} consists of the three constant vectors
0, 1, 2 (exact meet-in-the-middle over 3^q, memory-light signature
hashing; scripts/char_rank.py, R3).

This is the rho = 0 case of CL below: with spread (0,0)/(2,2) the only
valid y are the trivial ones.

## 3. The classification conjecture CL

**Conjecture CL (verified q in {3,5,7,11,13,17,19,23}).** The valid y
are exactly the following q + 3:

  (CL1) m = 0: y = 0 with spread (0,0) (the empty cover);
        m = 1: y = 0 with spread (2,2) (the two spread lines);
        m = q: y = 2 (constant) with spread (0,0);
        m = q+1: y = 2 (constant) with spread (2,2);
        m = h: exactly q - 1 solutions, and no valid y at any other m.
  (CL2) each m = h solution has exactly one mixed twin pair (y = 1 on
        a twin, i.e. at a t-value outside {t_P}), y = 2 on exactly one
        spread orbit, y in {0,2} on every other non-spread pair, and
        the (mixed twin, spread) pairs of the q - 1 solutions are
        pairwise distinct (so each twin pair carries exactly one
        solution, with a determined spread choice).
  (CL3) mixed values (y = 1) never occur on asymmetric M-pairs.

The trivial solutions of CL1 are immediate: y = 0 or y = 2 constant
satisfy (Chi_i) identically (the transform of a constant is 0 by
Prop 2.1), and (Sum) then forces m as listed. The content of CL is
(a) there is nothing else at rho = 0 (Prop 2.3, verified), and
(b) at rho = +-1 (spread (2,0)/(0,2)) the box selects, per twin pair,
exactly one solution.

**Corollary 3.1 (CL implies the line-side closed form).** If CL
holds for an odd prime q, then the line-side census is

    census[m] = 1, 1, 2(q-1), 1, 1   at m = 0, 1, h, q, q+1,

and 0 elsewhere. Indeed the four trivial y have no mixed pair, so
signcount = 1 each; each m = h solution has exactly one mixed twin
pair, whose z = +-1 is free by CC2 (Delta = 0), while all other
z are forced to 0, so (Sz) holds automatically and signcount = 2
each, for a total of 2(q-1). Note that no sign conjecture
(a "C' analog") is needed on the line side: mixed values sit on twin
pairs only (CL3), where the signs are free. QED

So CL alone closes the line-side half of K1822 for all odd q; the
point-side half needs, in addition, Conjecture C' (z-kill) as before
(K3071 Cor of Thm 5.3).

## 4. Verification

scripts/line_collapse.py implements the collapse of Theorem A'
exactly. The y-system (Sy_i) is solved by an exact meet-in-the-middle
over packed class-row vectors (8 bits per row; all column entries and
targets are below 256, so packing is carry-free): the A half carries
the first (q+1)/2 non-spread variables and spread s0 (domains
{0,1,2} and {0,2}), the B half the rest. Valid y are reconstructed
per hit by a DFS whose pruning is sound (suffix max-add bounds), so
no solution is lost. The sign counting per valid y is exact: twin
mixed pairs contribute their free factor 2 (CC2), and the z over the
mixed asymmetric pairs are counted by exact integer enumeration
(direct for k <= 12 mixed pairs, MITM over class-row signatures
otherwise). Per prime q it reports:

  * the collapse census per m and the per-m valid-y counts;
  * the classification checks CL1/CL2/CL3 as booleans;
  * the rank of the class x asymmetric-pair Delta matrix
    (24 x 12 at q = 23, rank 12 = h; the transpose of the point-side
    z-matrix);
  * at q <= 19: the direct line-side census
    (oddq_census_q19.census_counts, side = 'line') for cross-checking.

Results (outputs/line_collapse.json, outputs/line_collapse_run.log):

  q = 3, 5, 7, 11, 13, 17, 19: collapse census = direct census =
    {1, 1, 2(q-1), 1, 1} (triple match), CL1/CL2/CL3 all true.
  q = 23 (new cell; the direct 2^{24}-subset census is out of reach
    of the 1537z enumerator): collapse census =
    [.., 44 at m = 12 = h, .., 1 at m = 23, 1 at m = 24], i.e.
    {1, 1, 44, 1, 1} = 2(q-1) as conjectured by K1822; valid y = 26
    = q + 3, with 22 at m = h, each with exactly one mixed twin pair
    (44 sign patterns); z-rank 12; CL1/CL2/CL3 all true.

scripts/char_rank.py verifies the linear algebra of section 2 with
the exact same field model (R1 rank C = h, R2 rank F = q - 1 with
kernel the constants, R3 box cap ker C = the three constants by
MITM, R4 t_P set has h distinct values in GF(q) and all rows sum to
0), at q in {3,5,7,11,13,17,19,23,29,31}; R3 (MITM) at q <= 23.
All checks pass at all primes tested
(outputs/char_rank.json, outputs/char_rank_run.log).

## 5. Status and next steps

  * Theorem A' + Corollary 1.1: proved (this note, from D1/CC2/B2).
  * Line census at q = 23: computed (new cell), consistent with
    K1822; cross-checked against the direct census at q <= 19.
  * CL: conjecture, verified q <= 23 (CL1/CL2/CL3) with the
    rho = 0 backbone (Prop 2.3) verified separately q <= 23 and the
    linear-algebra skeleton (Prop 2.1/2.2) verified q <= 31.
  * Next: attack CL. The two missing universal statements are
    (i) box cap ker C = constants (Prop 2.3) for all q, an
        uncertainty-type statement about signed subset sums of the
        character translates vanishing at the h pair points;
    (ii) at rho = +-1, exactly one box solution per twin pair
        (per (twin, spread) combo), i.e. the affine space of
        Prop 2.2 (dimension (q-1)/2) meets the box in exactly one
        point per twin; and the rank identities of Prop 2.1/2.2 for
        all q (Chebotarev-style independence of the pair rows).
  * Connection to the long lanes: the collapse here is the exact
    line-side dual of the point-side machinery that produced the
    n11 battery inputs; any pruning gained on (Sz) applies to both.
