# k=3 grid gcd classification, all multiplicities (K3235)

Session: 0245z fastlane, 2026-12-25. Knowledge item: **K3235**.
Companion kit of the same session: 2-factor all-parity (K3234).

This closes the two open questions K3236 recorded for the k-factor
theorem: (1) the universal non-cyclicity for a size occurring 3+
times (here k = 3, e.g. (3,3,3), (5,5,5)), and (2) the
automorphism determination for repeated sizes. For k = 3 the
statement is now unconditional: for all odd n_1, n_2, n_3 >= 3,
any multiplicities,

    grid_3(E_{n_1}, E_{n_2}, E_{n_3}) is cyclic-equivalent
    <=>  n_1, n_2, n_3 pairwise coprime,

and Aut is the semidirect product of the coordinate permutations
with the permutations of equal-size axes:

    Aut = (S_{n_1} x S_{n_2} x S_{n_3}) : (prod over size classes
          of S_{multiplicity}).

K3236 proved this under "no size occurs 3+ times" and left Aut open
for repeated sizes; its prediction ("their K3235, once landed,
becomes the stronger statement for k = 3") is thereby confirmed.

Verifiers: `scripts/grid3_gcd_k3_verify.py` (T1-T8, stdlib only,
deterministic, ~20 s, exit 0 iff ALL PASS). Outputs:
`outputs/grid3_gcd_k3_verify.json`, `outputs/run.log`.

## Setup

n_1, n_2, n_3 odd, >= 3. Cells = [n_1] x [n_2] x [n_3],
N = n_1 n_2 n_3.

- **grid** G_3 = grid_3(E_{n_1}, E_{n_2}, E_{n_3}) = sum of the
  three axis embeddings 1 (x) 1 (x) E_{n_3} etc.; spanned by the
  two-hyperplane-slice words h_{r,0} + h_{r,a} (a >= 1) of each
  axis r. dim G_3 = (n_1-1) + (n_2-1) + (n_3-1) (all n_r odd, so
  the all-ones kernel of the sum map is absent). [T1]
- **H_3** = G_3^perp = {x : for each axis r, all hyperplane sums
  share one parity} (untouched hyperplanes included).
- **Z_3** = {x : all hyperplane sums are 0} = the cycle space of
  the complete 3-partite 3-uniform hypergraph. [K3236 Lemma 1]
- **J** = all-ones, weight N odd.

Cyclic-equivalence means Aut(G_3) contains an N-cycle (same
convention as K3236/K3234).

## Main theorem (K3235, proved)

**(T)** For odd n_1, n_2, n_3 >= 3, any multiplicities:

    grid_3 cyclic-equivalent  <=>  pairwise coprime,

and Aut(grid_3) = (prod_r S_{n_r}) : (prod over equal-size classes
of S_{multiplicity}). In particular |Aut| for (3,3,3) is
6^3 * 3! = 1296, for (3,3,5) is 6 * 6 * 120 * 2 = 8640, for
(5,5,3) is 120 * 120 * 6 * 2 = 172800, for (3,3,7) is 362880.

## Proof

**Lemma 1 (dual).** H_3 = Z_3 (+) span{J}, dim Z_3 = N - (n_1 +
n_2 + n_3 - 3) - 1 (the hyperplane-sum constraints carry two
relations: the three axis sums all equal the total), dim H_3 =
N - (n_1 + n_2 + n_3 - 3), J in H_3 \ Z_3 (N odd). This is
K3236 Lemma 1; re-verified here for 11 tuples. [T1] QED

**Lemma 2 (weight-4 words = affine F_2 planes).** The weight-4
words of H_3 are exactly the affine F_2 planes inside 2x2x2 boxes:
each box {a, a'} x {b, b'} x {c, c'} carries 14 of them (6
box-planes of direction <e_i, e_j>, and 8 diagonals of directions
<e_i + e_j, e_k> and <e_1+e_2, e_1+e_3>). Total count:
n_1*C(n_2,2)C(n_3,2) + n_2*C(n_1,2)C(n_3,2) + n_3*C(n_1,2)C(n_2,2)
+ 8*C(n_1,2)C(n_2,2)C(n_3,2). *Proof.* Per axis the 4 cells' value
counts must share a parity (Lemma 1); odd counts are impossible
(total 4, n_r >= 3), so per axis the pattern is [4] or [2,2],
which is exactly the affine-plane condition in the box F_2^3.
Full brute force (C(N,4) sweeps) at (3,3,3), (3,3,5), (3,3,7),
(3,5,5) confirms the counts and that nothing else exists; every
survivor is re-checked against the ground-truth H_3 membership.
[T2] QED

**Lemma 3 (pair counts).** For cells x != y differing in exactly
the coordinate set D (|D| = delta), the number c(x, y) of weight-4
H_3-words containing both is:

- delta = 1, D = {r}:  c = prod_{s != r} n_s - 1   (EVEN);
- delta = 2, D = {r, s}:  c = 2 n_t - 1   (t the equal coordinate)
  (ODD);
- delta = 3:  c = 3   (ODD).

This is K3236 Lemma 4's formula c = 2^{delta-1} prod_{equal axes}
n_s - 1 specialized to k = 3. *Proof.* Count the affine planes
through the pair inside the (at most one) relevant box structure:
delta = 1 pairs sit in box-planes (n_s - 1) + (n_t - 1) and in
diagonal planes of direction <e_s + e_t, e_r> with free pairs
((n_s - 1)(n_t - 1)), totaling n_s n_t - 1; delta = 2 pairs sit in
1 box-plane, n_t - 1 planes of direction <e_r + e_s, e_t> and
n_t - 1 XOR-diagonals, totaling 2 n_t - 1; delta = 3 pairs sit in
the 3 planes of directions <e_r + e_s, e_t>. Machine-checked:
tier 1 enumerates ALL weight-4 words by full C(N,4) brute sweep at
(3,3,3), (3,3,5), (3,3,7), (3,5,5), (5,5,3) and verifies EVERY
pair of those tuples; tier 2 checks per-diff-type representative
pairs with independent per-pair brute counts at (3,5,7), (5,5,5),
(3,3,9), (5,7,9), (3,3,11), (7,7,3). The delta = 1 values collide
exactly between equal-size axes (prod_{s != r} n_s = prod_{s != r'}
n_s iff n_r = n_{r'}), and parity separates delta = 1 from
delta >= 2. [T3] QED

**Lemma 4 (lines are definable).** The maximal cliques of the
relation "c(x, y) is even" (= delta = 1 pairs) are exactly the
axis-parallel lines. *Proof.* A clique is pairwise delta = 1, and
two cells differing in coordinate r only are same-line candidates;
a maximal such set is the full line (any two line-mates are
delta = 1 related, and mixed-axis pairs have odd counts by
Lemma 3, so no clique straddles axes). Brute-verified from the
brute pair counts at (3,3,3), (3,3,5), (5,5,3), (3,5,5), (3,5,7)
with a standard Bron-Kerbosch (Tomita pivot) enumeration matching
the expected line sets exactly. [T4] QED

**Lemma 5 (axis classes are definable).** Call two lines R-adjacent
iff they are disjoint AND the number of lines crossing both is
!= 1. Same-axis disjoint pairs have 0 common crossing lines (both
fixed coordinates differ) or n_r >= 3 (one fixed coordinate
shared); disjoint cross-axis pairs have EXACTLY 1 (the third-axis
line through the two fixed coordinates). Hence R-edges exist
precisely within axis classes, and the R-components are the axis
classes. *Note.* The naive statement "non-crossing graph
components = axis classes" is FALSE (cross-axis lines with
different fixed third coordinates are also disjoint); the
common-crossing refinement is the correct invariant, and this
section of the proof corrects the earlier route sketch. Brute-
verified at 5 tuples: recovered components equal the expected
axis classes, and every disjoint pair's R-status matches its
axis membership. [T4] QED

**Lemma 6 (Aut determination).** Aut(G_3) = (prod_r S_{n_r}) :
(prod over equal-size classes of S_multiplicity).

*Proof.* Membership: coordinate permutations clearly preserve G_3;
equal-size axis swaps do too (verified on samples [T5], and random
permutations are confirmed not to be automorphisms).
Determination: Aut(G_3) = Aut(H_3) preserves c(x, y), hence
permutes lines (Lemma 4) and axis classes (Lemma 5). So phi
induces, for each axis r, a bijection of axis-r lines to
axis-pi(r) lines, where pi preserves size classes. An axis-1 line
L_1(j, k) crosses an axis-2 line L_2(i, k') iff k = k': crossing
is Aut-invariant, so the induced pair-bijections send
"shared-coordinate" fibers to shared-coordinate fibers; gluing the
three pair-bijections at the cell (= the unique common point of
three pairwise-crossing lines) forces
phi(i_1, i_2, i_3) = (rho_1(i_1), rho_2(i_2), rho_3(i_3)) followed
by the axis permutation pi, with rho_r in S_{n_r} and pi only
permuting equal-size axes. QED

**Lemma 7 (N-cycle dichotomy).**

(<=) pairwise coprime: the CRT relabeling conjugates G_3 to a
shift-invariant code; machine-checked at (3,5,7), (3,5,11),
(5,7,9), and ALL 34560 pure products of full cycles at (3,5,7)
are single 105-cycles. [T7]

(=>) not pairwise coprime: no N-cycle in Aut. Write a general
element as sigma = (rho_1, rho_2, rho_3) * pi with pi an axis
permutation of equal-size classes (Lemma 6).

- pi = id (pure product): sigma is a single N-cycle iff all rho_r
  are full cycles and lcm(n_1, n_2, n_3) = N, i.e. pairwise
  coprime (orbit formula: orbits = sum over cycle triples of
  |c_1||c_2||c_3| / lcm, machine-checked on samples [T8]).
- pi a transposition of equal-size axes (n_1 = n_2 = n, sizes
  (n, n, m)): sigma^2 = (rho_2 rho_1, rho_1 rho_2, rho_3^2), a
  PURE product (exact identity, machine-checked [T6]). Every
  orbit of a pure product has size lcm(|c_1|, |c_2|, |c_3|) with
  |c_1|, |c_2| <= n, |c_3| <= m; an orbit of size N = n^2 m would
  force |c_1| = |c_2| = n pairwise coprime, impossible
  (gcd(n, n) = n >= 3). So sigma^2 is never an N-cycle; N is odd,
  so sigma an N-cycle would force sigma^2 to be one.
  Contradiction.
- pi a 3-cycle (n_1 = n_2 = n_3 = n): sigma^3 = (rho_2 rho_3 rho_1,
  rho_3 rho_1 rho_2, rho_1 rho_2 rho_3), a pure product (exact
  identity, machine-checked [T6]). If sigma were an N-cycle
  (N = n^3), all orbits of sigma^3 would have size exactly
  N / gcd(3, N) in {n^3, n^3/3}. An orbit of size n^3 needs
  |c_r| = n pairwise coprime (impossible); an orbit of size
  n^3/3 needs some cycle length carrying the prime power
  p^{3 v_p(n) - [p = 3]}, strictly larger than p^{v_p(n)}, the
  maximum available in a permutation of [n]. Both impossible.
  Contradiction.
- Exhaustive census over the full claimed Aut: (3,3,3) 1296
  elements, (3,3,5) 8640, (5,5,3) 172800, (3,3,7) 362880: no
  single N-cycle; 20000-sample censuses at (3,7,7) and (5,5,5):
  none. [T6] QED

Combining Lemmas 1-7 gives (T) for all odd n_1, n_2, n_3 >= 3,
any multiplicities.

## Epistemic status

- (T) and the Aut structure are proved for all odd
  n_1, n_2, n_3 >= 3 (paper proof above; finite ingredients
  machine-checked T1-T8, ALL PASS, deterministic, JSON
  byte-identical across runs except elapsed_sec).
- The exhaustive censuses are corroborating finite checks of the
  power-identity/orbit-bound arguments, not their substitute.
- k >= 4 with a size occurring 3+ times remains open (K3236's
  residual case is closed here only for k = 3).
- The 11x11 empty-board status is untouched (UNKNOWN invariant,
  no verdicts consumed). check.py/build.py not run (no repo
  checkout; disclosed per convention).

## Relations

- resolves-open K3236 (both recorded opens for k = 3:
  multiplicity >= 3 universal non-cyclicity; Aut for repeated
  sizes).
- depends_on K3236 Lemma 1 (dual = cycle space) and Lemma 4
  (pair-count formula), re-verified here independently.
- extends K3233's k = 2 framework to k = 3 without multiplicity
  restrictions.
- Companion K3234 (same session): 2-factor, all parities.
