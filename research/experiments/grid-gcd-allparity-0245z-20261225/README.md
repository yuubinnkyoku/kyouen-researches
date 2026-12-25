# Parity-free 2-factor grid gcd classification (K3234)

Session: 0245z fastlane, 2026-12-25. Knowledge item: **K3234**.
Companion kit of the same session: `grid3-gcd-k3` (K3235, k = 3).

This closes the "even-including general classification" left open by
K3233: for ALL m, n >= 3, any parity, the 2-factor grid is
cyclic-equivalent exactly when gcd(m, n) = 1, and its automorphism
group is fully determined. New sub-results along the way: the
V4-flip family (factor 4 admits per-column involutive row mixing),
the identification grid(E_4, E_4) = RM(1,4) with Aut = AGL(4,2), and
the correction of K3233's (6,8)/(4,12) enumeration infeasibility
(x^48 + 1 has so few divisors that only 6 resp. 7 candidate codes
exist; the weight-distribution route closes them instantly).

Verifiers: `scripts/grid_gcd_allparity_verify.py` (S1-S11, stdlib
only, deterministic, ~170 s, exit 0 iff ALL PASS). Outputs:
`outputs/grid_gcd_allparity_verify.json`, `outputs/run.log`.

## Setup

E_n = even-weight code (dim n-1). Cells = [m] x [n], N = mn.

- **grid** G = grid(E_m, E_n) = {v (x) 1 + 1 (x) w : v in E_m, w in E_n},
  spanned by the two-row-slice words R_{0,a} = row_0 + row_a
  (a = 1..m-1) and the two-column-slice words C_{0,b} (b = 1..n-1).
  dim G = m + n - 2 - [m even][n even]: when m, n are both even the
  sum of ALL m+n-2 generators is 0 (one relation), e.g. dim G(4,4) = 5,
  dim G(6,8) = 11. [S1]
- **H** = G^perp = {x : all row sums share one parity AND all column
  sums share one parity} (untouched rows/columns included, parity
  sense; for m, n both odd this is the familiar "equal sums" space,
  and H = Z (+) span{J} with Z = zero-parity space). [S1]
- **J** = all-ones word. J in G iff m or n is even; J in Z iff both
  even. [S1]

Cyclic-equivalence of G means: some coordinate permutation pi with
pi(G) = G is a single N-cycle (then relabeling by pi turns G into a
shift-invariant, hence cyclic, code; conversely a cyclic code's
standard shift is an N-cycle in Aut). So the theorem is a statement
about N-cycles in Aut(G) = Aut(H).

## Main theorem (K3234, proved)

**(T)** For all m, n >= 3, any parity:

    grid(E_m, E_n) is cyclic-equivalent  <=>  gcd(m, n) = 1.

Moreover Aut(grid(E_m, E_n)) is:

| case | Aut |
|---|---|
| m, n >= 5, m != n | S_m x S_n |
| m = n >= 5 | (S_m x S_m) : C_2 (transpose) |
| m = 3, n >= 5 (or transposed) | S_3 x S_n |
| m = n = 3 | (S_3 x S_3) : C_2, order 72 [K3233] |
| {m, n} = {3, 4} | S_3 x S_4 with V4-flip family, order 2304 |
| m = 4, n >= 5 (or transposed) | S_4 x S_n with V4-flip family, order 6*n!*4^n (n odd), 6*n!*2^(2n-2) (n even) |
| m = n = 4 | grid(4,4) = RM(1,4), Aut = AGL(4,2) |

## Proof

**Lemma 1 (dual, all parities).** H = G^perp with the parity
characterization above, dim H = N - dim G in every parity class, and
the J-facts hold. *Proof.* x perp v (x) 1 for all v in E_m iff the
row-sum vector of x lies in E_m^perp = span{1_m}, i.e. all row sums
have one common parity; same for columns. The constraint functionals
f_i = rowsum_i + rowsum_0 (i >= 1) and g_j = colsum_j + colsum_0
(j >= 1) are independent unless m, n are both even, in which case
exactly one relation (sum of all f_i = sum of all g_j = total) exists;
this matches dim G per parity. J in G iff m or n even (J = sum of all
row slices when m even, etc.); J in Z iff both even. Machine-checked
for all 3 <= m, n <= 8 plus larger pairs. [S1] QED

**Lemma 2 (weight-4 words of H).** For m, n >= 3 the weight-4 words
of H are exactly: squares (always); "2+2-h" words (2 cells in one row,
2 in another, four distinct columns) and 4-in-row words iff n = 4;
2+2-v and 4-in-col iff m = 4; permutation words (4 distinct rows and
columns) iff (m, n) = (4, 4). There are NO 3+1 words. *Proof.* A
weight-4 word's per-axis value counts must all share a parity
(Lemma 1); an odd count would force ALL n_r >= 3 hyperplane counts
odd, impossible for total 4, so per axis the pattern is [4] or [2,2].
Squares come from [2,2] on both axes; a [4] row-pattern forces the
column pattern [1,1,1,1], admissible only when n = 4 (all columns
touched); combining [4] and [2,2] across the two axes gives exactly
the 2+2-h/4-in-row families iff n = 4 (and symmetrically m = 4);
[4]+[4] gives 4-in-row AND 4-in-col only at (4,4), which is also
when the permutation words (all counts 1 on both axes) enter.
Full brute force for 3 <= m <= n <= 8, N <= 64 confirms nothing else
exists. [S2] QED

**Lemma 3 (pair counts).** For two cells x != y let c(x, y) = number
of weight-4 H-words containing both. Then, writing A = same-row,
B = same-column, D = differing in both coordinates:

- generic (4 not in {m, n}): (A, B, D) = (m-1, n-1, 1);
- n = 4, m != 4: (2m-1, 3, 3);
- m = 4, n != 4: (3, 2n-1, 3);
- (4, 4): (7, 7, 7).

*Proof.* Count the Lemma-2 words containing the pair in each of the
three positions. Brute force for 3 <= m <= n <= 12 plus larger pairs
confirms the formulas exactly. [S3] QED

**Lemma 4 (definability of rows/columns).** Aut(H) preserves c(x, y),
hence permutes the maximal cliques of each relation "c = value":

- generic m, n >= 5 (also {3} x [5, inf)): the three values are
  pairwise distinct unless m = n, so rows and columns are separately
  definable (m = n: definable up to the transpose);
- m = 4, n >= 5: columns are the maximal cliques of c = 2n-1 (the
  unique maximum), so every automorphism is columnwise:
  phi(i, j) = (mu_j(i), kappa(j));
- {3, 4}: rows are the maximal cliques of c = 5 (unique maximum), so
  every automorphism is phi(i, j) = (rho(i), nu_i(j)).

*Proof.* c is Aut(H)-invariant because it counts weight-4 words of H.
Cliques of "same row" are exactly rows (a clique is pairwise same-row),
and the value identifications follow from Lemma 3. [S3, S10b] QED

**Lemma 5 (V4-flip family, factor 4).** Let
V4 = {id, (12)(34), (13)(24), (14)(23)} = {rho in S_4 : rho(W) in
{W, W^c} for every even-sized W} [S10a classifies exactly these four].

(a) For m = 4, n >= 5: a columnwise phi = (mu_j, kappa) lies in Aut
iff mu_j = rho * lambda_j for a SINGLE rho in S_4 and lambda_j in V4,
and (n even) the numbers of columns carrying each of the three
non-identity involutions are congruent mod 2. For n odd there is no
parity constraint.

(b) For {3, 4}: phi = (rho, nu_i) lies in Aut iff nu_i = tau*lambda_i
for a single tau in S_4 and lambda_i in V4 (no parity constraint,
since the m = 3 side is odd). |Aut| = 2304 (exact brute over all
82944 row-preserving candidates). [S10b]

*Proof of (a).* phi in Aut iff phi maps every generator into G.
phi(C_{0,b}) = a column relabeling, always fine. Consider
R_{i,i'} = rows {i, i'}. Its image is the word
w'(x, j) = [x in mu_j({i, i'})]. If w' in G, write w' = v (x) 1 +
1 (x) w: per column j the support of w'(., j) is the 2-set
mu_j({i, i'}), so v + w_j is the indicator of that 2-set; hence for
every j, mu_j({i, i'}) in {S, S^c} where S = supp(v) (v has weight
2, or weight 2 complement). In particular mu_j({i,i'}) in
{mu_1({i,i'}), mu_1({i,i'})^c} for all pairs {i, i'}, so
mu_j mu_1^{-1} maps every 2-subset to itself or its complement:
by the S10a classification mu_j mu_1^{-1} in V4, i.e. all mu_j lie
in one coset rho*V4. Conversely, if mu_j = rho*lambda_j with
lambda_j in V4, then phi(R_{i,i'}) = slice_{rho{i,i'}} + 1 (x) F
where F = {j : lambda_j flips {i, i'}}; here 1 (x) F = 1_4 (x) F
lies in G iff (v, w) = (0, F) works, i.e. F in E_n, or the shifted
decomposition (1_4, 1_n + F) works, possible exactly when n is odd
(1_n + F in E_n iff n - |F| even). For n even we thus need |F| even
for every pair {i, i'}; writing c_k = number of columns with
lambda_j = k-th non-identity involution, the flip sets are the
pairwise sums (e.g. F_{{0,2}} = c_1 + c_3 etc.), all even iff
c_1 = c_2 = c_3 (mod 2). For n odd both parities of |F| are
absorbed. The (rho, lambda, kappa) parametrization is 4-to-1
((rho, lambda) and (rho*v, v^{-1} lambda) give the same map;
machine-checked: 24576 triples give 6144 distinct maps at (4,5)),
so |Aut| = 24 * 4^n * n! / 4 (n odd) and 24 * 2^(2n-2) * n! / 4
(n even). Membership predictions are machine-checked at (4,5),
(4,6), (4,7) and the full V4-family census is EXHAUSTIVE at (4,5)
(1024/1024 in) and (4,6) (1024 of 4096 in, exactly the parity rule);
for m in {3, 5, 6} nontrivial per-column mixing is never in Aut
[S10d], so the family exists precisely for factor 4: a 2-subset has
a 2-subset complement only at size 4. QED

**Lemma 6 (Aut assembly).**

- generic m, n >= 5, m != n: rows and columns are separately
  definable (Lemma 4), so Aut = S_m x S_n (both factors clearly act).
- m = n >= 5: definable up to transpose, and the transpose is an
  automorphism: Aut = (S_m x S_m) : C_2.
- m = 3, n >= 5: values (2, n-1, 1) are distinct, Aut = S_3 x S_n.
- (3, 3): order 72 by exact brute [S4; K3233].
- (3, 4)/(4, 3): Lemma 5(b): 2304.
- m = 4, n >= 5: Lemmas 4 + 5(a).
- (4, 4): identify i in [4] with a in F_2^2; E_4 is exactly the
  affine functions of a, so G = {v(a) + w(b)} = span{1, a_1, a_2,
  b_1, b_2} = RM(1, 4) (dim 5 = 4 + 4 - 3; the both-even relation of
  Lemma 1). Word-set equality and the weight distribution
  {0: 1, 8: 30, 16: 1} are machine-checked [S7]; the permutation
  automorphism group of RM(1,4) is AGL(4, 2) (affine functions
  compose with affine bijections), order 16 * 20160. QED

**Lemma 7 (N-cycle dichotomy).**

(<=) gcd(m, n) = 1: the CRT relabeling (i, j) -> n*i + j mod mn
conjugates G to a shift-invariant code; machine-checked for coprime
pairs of all parity classes. [S9]

(=>) gcd(m, n) > 1: no element of Aut is an mn-cycle.

- Generic Aut = (S_m x S_n)[:C_2]: a pure (rho, kappa) is a single
  mn-cycle iff rho, kappa are full cycles and lcm(m, n) = mn, i.e.
  gcd = 1 [S6: census + orbit-count formula sum gcd(c,d)]; a
  transpose-type sigma = (rho, kappa) tau satisfies sigma^2 =
  (rho kappa, kappa rho), conjugate to (alpha, alpha') with
  alpha ~ alpha' (same cycle type) [S5]; every orbit of a product
  has size lcm of cycle lengths <= lcm(m, n) = mn/gcd < mn, and for
  m = n the required orbit size n^2/2 (when n^2 even) needs a
  prime-power p^{2 v_p(n) - [p=2]} in a cycle length <= n, which is
  impossible; the m = 3..6 transpose census finds no single
  m^2-cycle [S5]. Since the transpose only exists at m = n >= 3,
  where gcd = m > 1, this closes all generic cases.
- m = 4, n even >= 6 (gcd >= 2): an mn-cycle sigma in Aut preserves
  the column partition (Lemma 4), so sigma = (mu_j in rho V4,
  kappa); kappa must be an n-cycle and the column monodromy
  M_j = mu_{kappa^{n-1} j} ... mu_j must be a 4-cycle for sigma^n
  to be a 4-cycle on each column. But the image of M_j in
  S_4/V4 = S_3 equals image(rho)^n, which for even n is never a
  transposition (orders 1, 3 in S_3; 3-cycles squared stay
  3-cycles), while 4-cycles map to transpositions [S11].
  Contradiction. (n odd has gcd(4, n) = 1 and is covered by (<=).)
- (4, 4): AGL(4, 2) has no element of order 16: translations have
  order 2, GL(4,2) = A_8 has no element of order 8 (8-cycles are
  odd permutations), and (t, A) has order 2k with k in
  {1, 2, 3, 4, 5, 6, 7, 15}. [S7, S11]
- {3, 4}: gcd = 1, covered by (<=).

Independent corroboration (not part of the universal proof): for 23
gcd > 1 pairs involving even factors, ALL cyclic codes of length mn
and dim = dim G (enumerated via divisors of x^mn + 1, filtered by
J-membership and, for both-even pairs, self-orthogonality) have a
different weight distribution from G [S8]. This includes (6, 8) and
(4, 12): K3233's log estimated ~5M/~18M candidate codes there, but
x^48 + 1 = (x+1)^16 (x^2+x+1)^16 leaves only 6 (resp. 7) candidates
of the right dimension, so the route is immediate. QED

Combining Lemmas 1-7 gives (T) for all m, n >= 3. 

## Epistemic status

- (T) and the Aut table are proved for all m, n >= 3 (paper proof
  above; every finite ingredient machine-checked S1-S11, ALL PASS,
  deterministic, JSON byte-identical across runs except elapsed_sec).
- S8 is an independent finite confirmation for 23 specific pairs,
  not a component of the universal proof.
- The 11x11 empty-board status is untouched (UNKNOWN invariant,
  no verdicts consumed). check.py/build.py not run (no repo checkout;
  disclosed per convention).

## Relations

- extends K3233 (odd 2-factor classification) to all parities; also
  corrects K3233's (6,8)/(4,12) feasibility estimate.
- The k = 2 odd special case is shared with K3236's framework; the
  present item removes the parity restriction for k = 2.
- Companion K3235 (same session): k = 3, all multiplicities.
