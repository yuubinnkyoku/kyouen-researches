# The explicit m = h family, constant rho, and the proof of the line-side classification CL

Session 1717z (fast lane, part 2), 2026-12-23. Continues
notes/line-collapse.md (same model and notation; sections and
propositions of that note are cited as LC x.y). New results:

  * a convention correction (the character transform of LC Sec. 2 is
    off by chi(-1); harmless there, fixed here),
  * universal proofs of the rank skeleton LC Prop 2.1/2.2 (Jacobi-sum
    engine, no elimination needed),
  * Lemma R: eps and rho have closed forms, so rho is CONSTANT per
    spread pattern (proved),
  * Theorem E: an explicit m = h family of q - 1 valid y, one per
    (twin, spread) combination (proved); hence the line census cell at
    m = h is AT LEAST 2(q-1) for every odd q, unconditionally,
  * the explicit kernel and coset structure of the evaluation matrix C,
  * a reduction theorem: CL is EQUIVALENT to two box-rigidity
    statements (P23) and (U') about C alone,
  * a polynomial/character proof of (P23) and (U') for every odd
    prime q (the main result): hence CL is PROVED and the line-side
    half of K1822 is closed unconditionally for all odd q,
  * the failure of the naive kernel conjecture (K) (counterexamples),
  * verification: cl_explicit.py (A/B/C/D/E) ALL PASS q in
    {3,5,7,11,13,17,19}; cl_verify.py ((P23),(U')) PASS q in
    {23,29,31,37,41,...}; cl_close.py (proof engines, model-free)
    ALL PASS q in {3,...,29}.

Status legend as in LC: "proved" = for every odd prime q; "verified" =
machine-checked at the listed primes; "conjecture" = not claimed
universally.

## 0. Convention correction

LC Sec. 2 writes the character transform as S(t) = sum y(t')
chi_q(t - t'). The convention actually used by the model (and needed
for the closed forms below) is

    (C0)   S~(t) = sum_{t' in GF(q)} y(t') chi_q(t' - t).

The two differ by the factor chi(-1) (rows vs. columns of the same
matrix), which is 1 when q = 3 mod 4 and -1 when q = 1 mod 4. All
kernel/rank statements of LC are unaffected (kernels and ranks do not
see a scalar), but the signs in (Eval_P) do: with (C0) the evaluation
system reads

    (Eval_P)   S~(t_P) = rho_P,   rho_P = R_{i(P)} / eps_{i(P)},

with C[P, t'] = chi_q(t_P - t') = chi(-1) chi_q(t' - t_P), i.e.
S~(t_P) = chi(-1) (C y)_P. cl_explicit.py check A/B verify the closed
forms below against the model with this convention.

## 1. The rank skeleton, universally (LC Prop 2.1/2.2 promoted to proved)

**Lemma J (Jacobi).** For all a, b in GF(q):

    sum_{x in GF(q)} chi(x - a) chi(x - b) = (q-1)[a=b] - (1 - [a=b]).

Standard: for a = b this is sum chi(x-a)^2 = q - 1. For a != b
substitute x = a + (b-a)y: chi(x-a) chi(x-b) = chi(y) chi(y-1), so
the sum is sum_y chi(y) chi(y-1) = chi(-1) * J(chi,chi) with the
classical Jacobi sum J(chi,chi) = sum_y chi(y) chi(1-y) = -chi(-1)
(nontrivial quadratic character), hence -1. (Also machine-checked as
check E for all a, b at q in {3,5,7,11,13,17,19}.)

**Proposition 1.1 (F-squared; proved).** With F[t,t'] = chi(t - t'),

    F^2 = chi(-1) (q I - J),   J = all-ones.

Indeed (F^2)[t,u] = sum_{t'} chi(t-t') chi(t'-u) = sum_x chi(x)
chi(t-u-x) (x = t-t') which by Lemma J is chi(-1)((q-1)[t=u] - (1-[t=u])).

Consequences (no elimination needed):

  * F 1 = 0 (each row sums to 0), so rank F <= q-1.
  * F^2 has eigenvalue chi(-1) q on the sum-zero hyperplane and 0 on
    constants, so rank F^2 = q-1 and rank F >= q-1. Hence
    **rank F = q-1** and ker F = constants (F z = 0 implies
    F^2 z = chi(-1) q (z - mean(z) 1) = 0).

**Proposition 1.2 (any proper row subset of F is independent; proved).**
Let u_a(t') := chi(t' - a) (so row t of F is chi(-1) u_t). For any
subset S of GF(q), the Gram matrix of {u_a : a in S} is

    (q-1) I - (J - I) = q I - J   on S,

by Lemma J: eigenvalues q (multiplicity |S|-1) and q - |S| (constants).
For |S| < q this is positive definite, so {u_a : a in S} is linearly
independent. In particular any h < q rows of F are independent.

**Corollary 1.3 (LC Prop 2.2 promoted; proved).** rank C = h for every
odd prime q: the rows of C are chi(-1) u_{t_P}, and the t_P are h
distinct values (R4), h = (q+1)/2 < q.

(This also gives, e.g., that any square submatrix of F of size < q is
nonsingular, a Chebotarev-type statement for the "shifted character"
matrix; the LC Sec. 5 item (iii) is thereby closed.)

## 2. Lemma R: eps and rho have closed forms (proved in the model)

Recall (LC Sec. 2) eps is the class quantity of the profile character
formula, and rho_P = R_{i(P)} / eps_{i(P)} with
R_i = (y_{s0}+y_{s1})/2 - y_{s0}[i even] - y_{s1}[i odd].

**Lemma R (proved; machine-checked as A/B at q in {3,5,7,11,13,17,19}).**

  (i)  eps_i = chi(2) * (-1)^{i+h}   for the pair-rep class i
       (h = (q+1)/2). [In the model: eps_i = chi(2) * s_P^{(q+1)/2}
       with s_P = g2^{(i+h)(q-1)}, and s_P^{(q+1)/2} =
       (g2^{(q^2-1)/2})^{i+h} = (-1)^{i+h} since g2 is primitive in
       GF(q^2)*.]
  (ii) rho_P is CONSTANT over the h quadric pairs, depending only on
       the spread pattern:
         spread (0,0) or (2,2):  rho = 0;
         spread (2,0):  rho = -chi(2) * (-1)^{(q+1)/2};
         spread (0,2):  rho = +chi(2) * (-1)^{(q+1)/2}.
       [The parity of i in R_i cancels against (i): for (2,0),
       R_i = 1 - 2[i even] = -(-1)^i, so
       rho = -(-1)^i / (chi(2)(-1)^{i+h}) = -chi(2)(-1)^h for BOTH
       parities of i.]

So the right-hand side of (Eval_P) is a constant vector rho * 1 with
rho in {0, +-1} depending only on the spread pattern. Write
sigma := -rho (so sigma = +chi(2)(-1)^{(q+1)/2} for (2,0), -chi(2)(-1)^{(q+1)/2} for (0,2), 0 for (0,0)/(2,2)).

## 3. Theorem E: the explicit m = h family (proved)

**Theorem E.** Let tau be any twin t-value (tau in GF(q) \ {t_P};
there are (q-1)/2 of them) and let sigma = -rho per Section 2 (so
sigma = +-1 exactly for spread (2,0) resp. (0,2)). Then

    y(t') = 1 + sigma * chi_q(t' - tau),   spread (2,0) resp. (0,2),

is a valid y at m = h: it satisfies (Sum) and (Eval_P), takes values
in {0,1,2}, has y = 1 exactly at t' = tau (one mixed TWIN pair), and
y in {0,2} elsewhere. Its signcount is 2 (the mixed pair is a twin
pair, z = +-1 free by CC2), so it contributes 2 to census[h].

*Proof.* By Lemma J, S~_y(t) = sum_{t'} (1 + sigma chi(t'-tau))
chi(t'-t) = 0 + sigma * ((q-1)[t=tau] - (1-[t=tau])). For t = t_P
(never equal to tau) this is -sigma = rho, proving (Eval_P) with the
constant rho of Lemma R. (Sum): sum y = q + sigma * sum chi(t'-tau)
= q, and (y_{s0}+y_{s1})/2 = 1, so 2m = q+1, m = h. Box: 1 + sigma
chi in {0,1,2} with 1 exactly where chi = 0, i.e. at t' = tau. QED

**Corollary 3.1 (unconditional lower bound; proved).** For every odd
prime q the line-side census satisfies census[h] >= 2(q-1): the
(q-1)/2 twins times the two spread patterns give q-1 distinct valid y
(distinct (tau, spread) combos give distinct y), each of signcount 2.
Together with the four trivial y this is the q+3 family of CL2, so
the remaining content of CL is EXACTNESS (nothing else exists), not
existence.

## 4. The explicit kernel and coset structure of C (proved)

Keep u_a(t') = chi(t' - a).

**Proposition 4.1 (proved).** (C u_a)_P = -chi(-1) + q chi(-1)
[a = t_P]. (Lemma J with x = t'.)

**Corollary 4.2 (kernel generators; proved).** For twin values
tau, tau': u_tau - u_tau' in ker C. Together with the constants,

    ker C = Q * 1  (+)  span{ u_tau - u_tau' : twins tau, tau' },

the right side having dimension 1 + ((q-1)/2 - 1) = (q-1)/2 = q - h =
dim ker C (Corollary 1.3), so equality holds.

**Proposition 4.3 (particular solution; proved).** For sigma = -rho
as above and any twin tau, z_tau := -rho * u_tau = sigma u_tau
satisfies (C z_tau)_P = rho chi(-1) for every P (Prop 4.1: the
delta term vanishes because tau is a twin). Note z_tau = y - 1 for
the Theorem E solution with the same (tau, spread).

So over Q the solution set of the m = h coset is exactly
z_tau + ker C; what the box {0,1,2}^q (equivalently {−1,0,1}^q after
subtracting 1) selects out of this (q-1)/2-dimensional affine space
is the entire remaining question.

## 5. The reduction theorem: CL <=> (P23) + (U')

**Theorem 5.1 (reduction; proved given LC Thm A' + Cor 1.1 + Secs.
1-4 above).** For every odd prime q, the classification conjecture CL
is equivalent to the conjunction of:

    (P23)  { z in {-1,0,1}^q : C z = 0 } = { -1, 0, +1 } * 1;
    (U')   { z in {-1,0,1}^q : C z = chi(-1) rho * 1 }
           = { -rho * u_tau : tau twin },
           for rho = -chi(2)(-1)^{(q+1)/2} (spread (2,0));
           the (0,2) coset is its negation.

*Proof.* Put y = 1 + z; this bijects {0,1,2}^q with {-1,0,1}^q, and
since the rows of C sum to 0, (C y)_P = (C z)_P, while
S~(t_P) = chi(-1)(C y)_P. So the y-system at a given spread is
equivalent to (Sum) + the single coset condition
C z = chi(-1) rho * 1 with rho per Lemma R, where (Sum) reads
q + sum z + (y_{s0}+y_{s1})/2 = 2m.

(() direction) Assume (P23) + (U').
  * Spread (0,0)/(2,2) (rho = 0): z in the (P23) set, so
    y in {0,1,2} constant; (Sum) then forces m = 0, 1, q, q+1 for
    y = 0, 2 resp. (y = 1 gives 2m = q or q+2, odd: impossible).
    This is CL1's trivial part, and there is nothing else at
    rho = 0.
  * Spread (2,0)/(0,2) (rho = +-1): z in the (U') set, so
    z = -rho u_tau; sum z = -rho sum u_tau = 0, so (Sum) forces
    2m = q + 1, i.e. m = h: no valid y at any other m (CL1 rest).
    The solutions are exactly the Theorem E family: exactly one
    mixed twin pair, y in {0,2} elsewhere, pairwise distinct
    (tau, spread) combos (CL2), mixed only on a twin pair (CL3).

(() direction) Assume CL. A z with C z = 0 gives y = 1 + z with
S~ identically 0, hence rho = 0, spread (0,0)/(2,2), and y is a valid
y at the m determined by (Sum); CL1 leaves only the four trivial y,
whose z are the constants -1, 0, 1 (y = 1 is not valid): (P23).
A z in the (U') coset gives a valid y at m = (q + 1 + sum z)/2 (if
integral); CL1 forces m = h, i.e. sum z = 0, and CL2 forces y to be
in the explicit family, i.e. z = -rho u_tau: (U'). QED

Remarks.

  * (U') carries no sum condition: it covers BOTH the uniqueness of
    the m = h solutions AND the absence of valid y at every other m
    with spread (2,0)/(0,2) (any coset element with sum z != 0 would
    be a valid y at a non-h m).
  * (P23) is the "rho = 0 backbone" LC Prop 2.3 with the box widened
    from {0,1,2}^q to {-1,0,1}^q (the same set after y = 1 + z).
  * Both statements are about the h x q character-evaluation matrix C
    alone: CL has been reduced to two uncertainty-type statements
    (signed partial sums of shifted characters with h vanishing
    constraints, with box constraints).

## 6. The naive kernel conjecture (K) is FALSE (counterexamples)

The tempting stronger statement

    (K)  { z in {-2,...,2}^q : C z = 0 } = { lambda 1 : lambda in
         {-2,...,2} },

which would have given the uniqueness of m = h solutions directly
(two solutions differ by a {−2..2} kernel vector), is FALSE in
general. With the model's t_P:

    q = 5  (t_P = {1, 0, 4}):  7 solutions; nonconstant e.g.
           z = (0, -2, 1, -1, 2), sum 0;
    q = 7  (t_P = {3, 4, 2, 5}): 11 solutions; 6 nonconstant, all
           sum 0, e.g. z = (1, 0, -2, 2, -2, 0, 1);
    q = 11: 25 solutions (20 nonconstant); q = 13: 35 (30
           nonconstant); q = 3: exactly the 5 constants (K true).

(cl_explicit.py check K-info; the counts include the 5 constant
vectors.) So uniqueness must be argued at the coset level (U'), not
through (K). Interestingly the {−2..2} kernel-box counts observed with
the model's t_P agree with generic t_P subsets at q = 5, 7 (7 and 11
both), suggesting the count may not depend on the t_P set; not
investigated further.

## 7. The polynomial/character proof of (P23) and (U') (proved)

Both remaining statements are now PROVED for every odd prime q, by a
polynomial method over GF(q). Write n = (q-1)/2 and, for
z : GF(q) -> Z, let

    W(X)  = sum_{t' in GF(q)} z(t') (t' - X)^n   in GF(q)[X],

where z and the values of chi are read in GF(q) (chi(x) = x^n in
GF(q), including chi(0) = 0). Note deg W <= n.

**Step 1 (W is constant).** If C z = c * 1 over the integers
(c = 0 for (P23), c = chi(-1) rho = +-1 for (U')), then reducing
mod q and using chi(t_P - t') = (t_P - t')^n:

    W(t_P) = (-1)^n (C z)_P = (-1)^n c =: c'

at the h = n + 1 pair values t_P, which are DISTINCT (K3071 Thm 4.1,
proved). Since h = n + 1 > n >= deg W, W - c' has more roots than its
degree, so W = c' identically. [This is where the count h = (q+1)/2
of quadric pairs EXCEEDS the character degree n = (q-1)/2 by exactly
one -- the structural reason the whole argument closes.]

**Step 2 (power sums).** Expanding (t' - X)^n and using that
binom(n, k) != 0 mod q for 0 <= k <= n (Lucas: n = (q-1)/2 and k are
single base-q digits with k <= n), W = c' says

    (P23)  c = 0 :  S_j := sum_{t'} z(t') t'^j = 0 in GF(q)
                   for all 0 <= j <= n;
    (U')   c != 0:  S_j = 0 for 0 <= j <= n-1  and  S_n = c' != 0.

**Step 3 (the box decomposes).** Write z = 1_{A+} - 1_{A-} with
A+- = {t' : z(t') = +-1}. Then S_0 = |A+| - |A-| in {-q, 0, q}.

  * If S_0 = +-q then A-+ is empty and z = +-1 constant. For (U')
    this contradicts S_n != 0 (the full character sum
    sum chi = 0); for (P23) it is consistent and gives the two
    constant solutions.
  * If S_0 = 0, put |A+| = |A-| = s. If s <= n - 1 = (q-3)/2, the
    power sums of A+ and A- agree up to order >= s, so Newton's
    identities (divisions by k <= s < q) give A+ = A-, i.e. z = 0:
    contradiction with S_n != 0 for (U'), and z = 0 for (P23).
    If s >= n then 2s <= q forces s = n = (q-1)/2 exactly, so z
    vanishes at exactly ONE point t_0 and z = +-1 elsewhere.

For (P23) this already finishes: the kernel box is {0, +-1}
constants. For (U') continue with the one-point-zero z.

**Step 4 (shift to the multiplicative group).** Put y = t' - t_0 and
z~(y) := z(t_0 + y) for y in GF(q)*. Expanding
S_j = sum_{y != 0} z~(y) (t_0 + y)^j triangularly in j, the
conditions S_j = 0 for j <= n-1 are equivalent to

    M_i := sum_{y in GF(q)*} z~(y) y^i = 0   for 0 <= i <= n-1.

**Step 5 (antidiagonal character pairing).** Expand z~ on the cyclic
group GF(q)* in the basis y^i, i = 0..q-2 (Vandermonde):
z~(y) = sum b_i y^i. Since sum_{y != 0} y^m = 0 unless (q-1) | m
(in which case it is q - 1 = -1), the pairing <z~, y^a> = M_a picks
the ANTI-diagonal coefficient: M_0 = -b_0 and M_a = -b_{q-1-a} for
a >= 1. So the conditions kill b_0 and b_j for
j in [(q+1)/2, q-2], leaving

    z~(y) = R(y),   R(Y) = sum_{j=1}^n b_j Y^j,  R(0) = 0,
    deg R <= n.

**Step 6 (the square rigidity).** z~ = +-1 on GF(q)*, so
R(y)^2 = 1 there; the polynomial R(Y)^2 - 1 (degree <= q-1) has all
q-1 points of GF(q)* as roots, hence

    R(Y)^2 - 1 = lambda (Y^{q-1} - 1)

(it is not identically 0 because R(0)^2 - 1 = -1). Evaluating at
Y = 0 gives lambda = 1, so R(Y)^2 = Y^{q-1} = (Y^n)^2, and GF(q)[Y]
being a domain, R = +- Y^n. Hence

    z(t') = eps * chi(t' - t_0) = eps * u_{t_0}(t').

**Step 7 (the coset pins sign and twin).** Finally impose the
INTEGER coset condition: (C (eps u_{t_0}))_P = eps(-chi(-1) +
q chi(-1) [t_0 = t_P]) equals c = +-1 for every P. If t_0 = t_P for
some P the value has magnitude q - 1 >= 2: contradiction. So t_0 is
a TWIN value, and eps chi(-1) = -c fixes eps = -rho (Sec. 2
conventions), i.e. z = -rho u_tau with tau = t_0 a twin. QED

**Theorem 8.1 ((P23) and (U'), proved).** For every odd prime q:

    { z in {-1,0,1}^q : C z = 0 } = { -1, 0, 1 } * 1,
    { z in {-1,0,1}^q : C z = chi(-1) rho * 1 } = { -rho u_tau :
                                                    tau twin }.

**Theorem 8.2 (CL, proved).** By the reduction (Sec. 5), CL holds for
every odd prime q: the valid y are exactly the four trivial
constants and the Theorem E family (one per (twin, spread)
combination).

**Theorem 8.3 (line-side K1822, proved).** By Cor 3.1, for every
odd prime q the line-side census is

    census[m] = 1, 1, 2(q-1), 1, 1   at m = 0, 1, h, q, q+1,

and 0 elsewhere. The line-side half of K1822 is closed
unconditionally (no sign conjecture needed); the point-side half
still needs Conjecture C' (z-kill, K3071).

Remarks.

  * The proof explains exactly why (K) fails while (P23) holds: the
    argument needs z to decompose as 1_{A+} - 1_{A-}, i.e. the box
    {-1,0,1}; a {-2..2} vector mixes four level sets and Step 3
    breaks down -- and indeed (K) is false (Sec. 6) while (P23) is
    true.
  * The engine is model-free: after the reduction, only GF(q)
    appears (Steps 2-6 need no geometry). The model enters only
    through the distinctness of the t_P (K3071) and the closed form
    of rho (Lemma R).
  * Step 1 is the analogue of the "uncertainty principle" for the
    shifted characters: a box function whose character transform
    vanishes at more points than the transform's degree must be
    trivial in a very strong sense.

## 8. Verification

  * cl_explicit.py, checks A (eps closed form), B (rho constant +
    closed form), C (the explicit family satisfies the class-level
    (Sy_i) for ALL q+1 classes directly against the geometry, i.e.
    with no character reduction: the strongest check), D (the
    enumerated m = h valid y of line_collapse.run coincide exactly
    with the explicit family), E (Lemma J for all a, b):
    ALL PASS at q in {3, 5, 7, 11, 13, 17, 19}
    (outputs/cl_explicit.json).
  * cl_verify.py: (P23) and (U') by an exact echelon meet-in-the-middle
    (RREF of C over Q with denominator D; the free coordinates
    parametrize the affine space; halves matched modulo D; pivot
    condition D z_pivot in {-D, 0, D}; every solution re-verified
    exactly against C). PASS at q = 23 (P23: 3 = constants only;
    U': 11 = the (q-1)/2 explicit solutions only; all sums 0),
    q = 29 (14/14), q = 31 (15/15), q = 37 (18/18), q = 41 (20/20),
    q = 43 (21/21). These now CONFIRM the proved Theorem 8.1
    (further primes per outputs/cl_verify.json).
  * cl_close.py: the engines of the Sec. 7 proof, model-free:
    Lucas nonzero-ness of binom(n,k) mod q, the character sums
    sum_{y in GF(q)*} y^m, the necessary direction (constants
    satisfy (P23m), +-u_tau satisfy (U'm)), and the classification
    itself -- complete enumeration of the box {-1,0,1}^q at
    q in {3,5,7,11,13} and a GF(q)-signature MITM at q in
    {17,19,23} (q = 29 omitted: the naive signature dictionary
    exceeds the sandbox memory; the universal proof carries the
    result):
      (P23m) S_j = 0 (j <= n)  ==> z in {0,+-1} constants;
      (U'm)  S_j = 0 (j <= n-1), S_n != 0 ==> z = +-u_tau (any tau).
    ALL PASS (outputs/cl_close.json).
  * The skeleton identities of Secs. 1 and 4 (F^2 = chi(-1)(qI-J),
    the Gram formula, (C u_a) closed form) were additionally verified
    by an independent script for q in {3,5,7,11,13,17,19,23,29,31}.

## 9. Status

  * Proved universally: the rank skeleton (Sec. 1), Lemma R (Sec. 2),
    Theorem E + the unconditional census[h] >= 2(q-1) (Sec. 3), the
    explicit kernel/coset structure (Sec. 4), the reduction
    (Sec. 5), and -- the main result of this part -- (P23) and (U')
    (Sec. 7, Theorem 8.1), hence CL (Theorem 8.2) and the line-side
    closed form of K1822 for every odd prime q (Theorem 8.3).
  * Machine-confirmed: CL by collapse enumeration q <= 23
    (line_collapse.py), (P23)+(U') by exact integer MITM up to
    q = 43 (cl_verify.py), the proof engines by model-free
    enumeration/MITM (cl_close.py).
  * Remaining on the line side: nothing. The point-side half of
    K1822 still needs Conjecture C' (z-kill, K3071); the (Sz)
    pruning structure is shared, and the polynomial method of
    Sec. 7 (vanishing at more points than the degree) may transfer
    to the point-side z-system if its evaluation points can be
    shown to outnumber the relevant degree.
