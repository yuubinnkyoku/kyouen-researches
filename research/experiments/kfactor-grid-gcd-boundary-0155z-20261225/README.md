# k-factor grid gcd boundary: universal theorem for odd factors (K3236)

Session: 0155z fastlane, 2026-12-25. Knowledge item: **K3236**.

This resolves the k >= 3 conjecture left open by K3233, up to one
precisely-recorded residual case (a size occurring 3+ times, corroborated
per tuple instead). The decisive discovery is a CORRECTION of the k >= 3
obstruction recorded in K3233's log: the dual of the k-factor grid IS the
hypergraph cycle space for every k, not just k = 2. K3233's route then
generalizes almost verbatim, with one genuinely new ingredient (the
pair-count reconstruction, Lemma 4 below).

## Setup

n_1, ..., n_k odd, >= 3; k >= 2. E_n = even-weight code (dim n-1).
Cells = V_1 x ... x V_k, |V_r| = n_r; N = prod n_r.

- **grid** G_k = grid(E_{n_1}, ..., E_{n_k}) = sum_r (1 (x)..(x) E_{n_r}
  (x)..(x) 1), dim sum(n_r - 1). Generators: g_{r,j} = h_{r,0} + h_{r,j}
  for j = 1..n_r-1, where h_{r,i} = indicator of the axis-hyperplane
  {cells : coordinate r = i}.
- **Z_k** = {w : every hyperplane sum h_{r,i}(w) is even}.
- **J** = all-ones word, weight N (odd).

## Main theorem (K3236, proved)

**(T)** For n_1, ..., n_k odd >= 3, k >= 2, with no value occurring 3 or
more times among the n_r:

    grid_k(E_{n_1}, ..., E_{n_k}) is cyclic-equivalent
    <=>  the n_r are pairwise coprime.

Moreover, when the n_r are pairwise distinct,

    Aut(grid_k) = S_{n_1} x ... x S_{n_k}   (no axis permutations).

This upgrades K3233's k >= 3 conjecture to a theorem except for tuples
like (3,3,3) or (5,5,5,5) where one size occurs 3+ times; those are
closed per tuple by the exhaustive routes (U5/U6) at (3,3,3), (3,3,3,3),
(3,3,3,5), (5,5,5), and the universal statement for them stays open.

## Proof

**Lemma 1 (dual = cycle space, for every k).**
G_k^perp = Z_k (+) span{J}, and Z_k IS the cycle space of the complete
k-partite k-uniform hypergraph H (ker of its boundary map).
*Proof.* H has vertex set {(r,i)} and edge set = cells, each cell
incident to its k coordinate-vertices. The boundary map
∂: F_2^{cells} -> F_2^{vertices} sends a cell to the sum of its k
vertices, so the (r,i)-coefficient of ∂w is exactly the hyperplane sum
h_{r,i}(w): ker ∂ = Z_k for EVERY k >= 2. (K3233's log conjectured the
dual "stops being the cycle space" for k >= 3; that came from testing
LINE sums - fix k-1 coordinates - which are the vertex functionals of a
different, (k-1)-uniform structure. The correct vertex degrees of the
k-partite hypergraph are hyperplane sums for every k; at k = 2 the two
notions coincide, which is why K3233 saw no discrepancy.)
Orthogonality: g_{r,j} = h_{r,0} + h_{r,j} has h_{r,0}(z) + h_{r,j}(z)
= 0 for z in Z_k, so Z_k perp G_k; J perp G_k because every generator
has weight 2·prod_{s≠r} n_s (even). Z_k lies in the even-weight space
(wt(z) = sum_i h_{r,i}(z) for any fixed r). The only relations among the
hyperplane words are sum_i h_{r,i} = J for each r, i.e. k-1 independent
relations (all axis sums equal J; J + J = 0), so rank = sum n_r - k + 1
[U2] and dim Z_k = N - sum n_r + k - 1. Then
dim Z_k + 1 = N - sum(n_r - 1) = N - dim G_k, and J (odd weight) is
outside the even-weight Z_k, forcing G_k^perp = Z_k (+) span{J}.
At k = 2 this is exactly K3233 Lemma 1; Z_2 = span of the 2x2 squares
is re-verified as a regression [U2]. QED

**Lemma 2 (mod-J argument, verbatim from K3233).**
Aut(G_k) = {pi in S_N : pi(Z_k) = Z_k}.
*Proof.* Aut(G_k) = Aut(G_k^perp); every coordinate permutation fixes J;
Z_k and pi(Z_k) are inside the even-weight space, J outside it, so
pi(Z_k) (+) span J = Z_k (+) span J forces pi(Z_k) = Z_k by weight
parity, exactly as in K3233 Lemma 2. QED

**Lemma 3 (min supports).** min wt of Z_k is 4, and the wt-4 elements
are exactly the 4-sets of cells whose every axis is constant-or-2+2
("affine F_2-planes" with full projection on their split axes).
*Proof.* A word of Z_k has all hyperplane sums even. wt 1: the single
cell's own hyperplanes have sum 1. wt 2: cells x ≠ y differ on some
axis r; the hyperplane (r, x_r) sees exactly one of them. wt 3: three
distinct cells; if some axis is not constant on them, its value
multiset {a,a,b} or {a,b,c} gives an odd hyperplane; if every axis is
constant the cells are equal. wt 4: the balance condition per axis is
exactly "multiset {a,a,a,a} or {a,a,b,b}". Such a 4-set, after encoding
the (at most 2) values of each axis in F_2, sums to 0 coordinate-wise,
hence is an affine 2-plane; conversely an affine plane with full
projection on its support axes balances every axis. Census at (3,3,3):
297 elements = 81 squares (2 split axes) + 216 tetrahedra (3 split
axes); brute force over Z_3 = the combinatorial construction [U3].
QED

**Lemma 4 (pair-count).** For distinct cells x, y let
d = #{r : x_r ≠ y_r}. The number of wt-4 elements of Z_k containing
both is

    c(x,y) = 2^(d-1) · prod{n_s : x_s = y_s} − 1.

In particular c is even <=> d = 1, and the d = 1 value for axis s is
N/n_s − 1, distinct across distinct sizes.
*Proof.* A wt-4 element {x, y, x', y'} must balance every axis: on the
differing axes {x'_r, y'_r} = {x_r, y_r}; on the equal axes x'_s = y'_s
(free). So x' ranges over 2^d · prod_{equal} n_s cells; x' = x and
x' = y are excluded (they force y' = y resp. x), and no other choice
collides (y' = x <=> x' = y; y' = y <=> x' = x; y' = x' would force
x = y). y' is then determined. Each element is counted twice (x' and
y' generate the same set), giving c = 2^(d-1) prod_equal n − 1. Parity:
prod_equal n is odd, so d = 1 gives odd−1 = even and d >= 2 gives
even−1 = odd. Distinctness: N/n_s − 1 = N/n_t − 1 iff n_s = n_t; and
parity separates d = 1 from d >= 2. Machine-checked with FULL pair
coverage at (3,3,3), (3,3,5), (3,5,7), (3,3,3,3) [U3b]. QED

**Lemma 5 (reconstruction; distinct sizes).** If the n_r are pairwise
distinct, then Aut(G_k) = prod_r S_{n_r}.
*Proof.* Let pi satisfy pi(Z_k) = Z_k. By Lemma 3, pi permutes the wt-4
set, so c(pi x, pi y) = c(x, y). Define
D_s = {(x,y) : c(x,y) = N/n_s − 1} = "differ in exactly axis s"
(Lemma 4; distinctness of the values labels the axes). Let equiv_r be
the equivalence generated by ∪_{s ≠ r} D_s: chains change single
coordinates other than r, so equiv_r = {(x,y) : x_r = y_r}. Since pi
preserves c it permutes the D_s, mapping D_s to D_{s'} with n_{s'} =
n_s; hence pi(equiv_r) = equiv_{sigma(r)} for a size-preserving axis
permutation sigma, which is the identity when all sizes are distinct.
So pi maps the equiv_r-classes ("rows" {y : y_r = i}) to rows, for
every r. A cell is the intersection of its k rows, and one row from
each axis intersects in exactly one cell, so pi acts coordinate-wise:
pi = (rho_1, ..., rho_k) in prod S_{n_r}. Conversely prod S_{n_r}
fixes every hyperplane word h_{s,i} (s ≠ r) as a set and maps
g_{r,j} = h_{r,0} + h_{r,j} to h_{r,a} + h_{r,b} = g_{r,a} + g_{r,b}
(telescoping in G_k), so it lies in Aut(G_k). End-to-end machine check
at (3,5,7): the equiv_r recovered from c alone equal the true
coordinate equivalences [U3b]. QED

**Lemma 6 (slice exclusion; a size occurring exactly twice).** Suppose
n_a = n_b = nu >= 3 (and no size occurs 3+ times). Then no pi with
pi(Z_k) = Z_k is a single N-cycle.
*Proof.* Let C = {(x,y) : c(x,y) = N/nu − 1} = D_a ∪ D_b (Lemma 4: the
two axes share the value; parity and distinctness exclude everything
else). C-chains change one of the coordinates a, b, so the components
of C are the "slices" {cells : all coordinates except a, b fixed},
F = N/nu² slices of nu² cells [U3b at (3,3,5): 5 slices of 9]. pi
preserves c, hence C, hence permutes the slices. Suppose pi is a
single N-cycle. Let L be the length of the orbit of the slice beta
under the induced slice permutation. Then q_beta := pi^L|_beta maps
beta to beta, and the pi-orbit of x in beta has length L·m with m the
q_beta-orbit length of x. Since pi is a single N-cycle, L·m = N =
F·nu² with m <= nu² and L <= F, forcing L = F and m = nu²: q_beta is
a single nu²-cycle. Now pi^L permutes the wt-4 set (Lemma 3), and a
wt-4 element supported inside a slice has split axes ⊆ {a,b}, hence
exactly {a,b}: it is a 2x2 square of the slice. So q_beta permutes
the squares of the nu x nu slice. By K3233 Lemmas 3-4 (used as a black
box), a square-preserving permutation of a nu x nu cell set lies in
(S_nu x S_nu) :x C_2, and by K3233 Lemma 6 a single nu²-cycle in that
group requires gcd(nu, nu) = 1 - impossible for nu >= 3 (the transpose
case is excluded there because nu² is odd). Contradiction. QED
[U8 census: exhaustive over all rho*sigma at (3,3,3), (3,3,5),
(3,3,3,3): 0 single N-cycles in 1080 / 4320 / 29808 elements.]

**Lemma 7 (pure products).** (rho_1, ..., rho_k) acting on cells has
sum over cycle combinations of prod c_i / lcm(c_i) orbits. It is a
single N-cycle iff every rho_r is a full n_r-cycle and the n_r are
pairwise coprime.
*Proof.* CRT on each combination of cycles; a single orbit needs
exactly one combination with prod c / lcm = 1, i.e. all rho_r full and
lcm(n_1..n_k) = N. [U7: orbit counts at all 13 tuples + constructive
grid-preserving 105-cycle at (3,5,7).] QED

**Assembly.** (⇐) Pairwise coprime (hence distinct): full coordinate
cycles give a single N-cycle inside prod S_{n_r} ⊆ Aut(G_k)
(Lemmas 5, 7), so G_k is cyclic-equivalent (standard N-cycle
relabeling). (⇒) Contrapositive. If some n_a = n_b >= 3: by the
hypothesis it occurs exactly twice, and Lemma 6 kills every single
N-cycle in Aut(G_k). Otherwise all n_r are distinct and some
gcd(n_a, n_b) > 1: Aut(G_k) = prod S_{n_r} (Lemma 5) contains no
single N-cycle (Lemma 7). Either way G_k is not cyclic-equivalent.
QED

**Where each hypothesis enters.**
- all-odd: J has odd weight (Lemma 1's direct sum, Lemma 2's mod-J
  split) and Lemma 4's parity separation (2-adic argument).
- n_r >= 3: K3233's black box (Lemma 6) needs nu >= 3; also the
  wt-4 census.
- multiplicity <= 2: Lemma 6's C = D_a ∪ D_b. A size occurring 3+
  times would make C = D_a ∪ D_b ∪ D_c with nu³ class-slices, and the
  exclusion would need the all-equal k' = 3 case as its black box -
  the same problem one level down. This is exactly the residual open
  case, corroborated per tuple (U5/U6).

**Remark (mixed axis-permutations; not needed for (T)).** For repeated
sizes, elements of the grid automorphism group that permute equal-size
axes nontrivially are never single N-cycles either: with m = ord(sigma),
pi^m is pure with conjugate (same-cycle-type) components along each
sigma-orbit; a single N-cycle would force N/g <= prod_O nu_O ·
prod_fixed n_r with g = gcd(m, N) <= m <= prod_O s_O, i.e.
prod_O nu_O^{s_O - 1} <= prod_O s_O < prod_O 3^{s_O - 1} <=
prod_O nu_O^{s_O - 1}, a contradiction. [U8 verifies this exhaustively
at three tuples.] The Aut GROUP for repeated sizes is, however, not
pinned down by this kit (see Open).

## Independent per-tuple routes (computed; do not use (T))

**Dimension route [U5].** For N odd, cyclic [N, D] codes need
D = N - deg g, g | x^N+1: deg g must be a subset sum of the irreducible
factor degrees (phi(d)/ord_d(2) factors of degree ord_d(2) each, over
d | N). At (3,3,9) and (5,5,5) the target D = sum(n_r - 1) is NOT
reachable: **no [N, D] cyclic code exists at all** - per-tuple complete
non-cyclicity by a route independent of Lemmas 1-7.

**Weight-distribution route [U6].** At (3,3,3), (3,3,5), (3,3,7),
(3,5,5), (3,3,15), (3,3,3,3), (3,3,3,5), (3,3,5,5) the dimension IS
reachable; ALL dim-matching cyclic codes were enumerated (cap 5000)
and NONE has the grid's weight distribution - per-tuple complete,
independent of (T). This covers the residual multiplicity >= 3 case at
(3,3,3), (3,3,3,3), (3,3,3,5), (5,5,5). Positive controls: coprime
tuples (3,5), (3,5,7), (3,5,11) all match (pipeline regression against
K3230's constructive direction).

## Census (machine verification)

`scripts/kfactor_noncyclicity_verify.py`, deterministic, stdlib only,
~5 s, exit 0, byte-identical JSON on re-run (runtime is log-only and
excluded from the JSON):

| check | content | scope |
|---|---|---|
| U1 | dim G_k = sum(n_r-1), generators independent, even-weight | 13 tuples |
| U2 | dual lemma: rank(hyperplanes) = sum n_r - k + 1, Z_k = nullspace, G_k^perp = Z_k (+) span J; k=2 squares regression | 7 tuples |
| U3 | min wt 4; wt-4 = affine planes; 297 = 81 + 216; brute force == construction | (3,3,3) |
| U3b | pair-count formula, full pair coverage; parity; d=1 distinctness; equiv_r reconstruction; slice components | 4 tuples |
| U4 | cyclotomic factorization of x^N+1 (irreducible degrees = phi(d)/ord_d(2) x ord_d(2)); trial-division cross-check N<=63 | 13 tuples |
| U5 | dimension route (no [N,D] cyclic code) | (3,3,9), (5,5,5) |
| U6 | wt-dist route, ALL codes enumerated, 0 matches + coprime controls | 8 + 3 tuples |
| U7 | pure-product single N-cycle <=> pairwise coprime + constructive | 13 tuples |
| U8 | mixed-sigma exhaustive census, 0 single N-cycles | (3,3,3), (3,3,5), (3,3,3,3) |

## Epistemic status

- (T) and the distinct-size Aut formula: universal proof (Lemmas
  1-7), every finite ingredient machine-checked.
- Multiplicity >= 3 tuples: per-tuple finite-complete at 4 tuples
  (U5/U6); universal statement OPEN.
- Aut(G_k) for repeated sizes: OPEN (the per-slice square argument
  shows each pi restricts to (S_nu x S_nu) :x C_2 per slice, but
  cross-slice consistency of the row permutations / transpose choices
  is not resolved; the mixed-sigma remark covers only the obvious
  wreath-product elements).
- Even-involving tuples: open (as in K3233).
- check.py / build.py not run (no repo checkout; convention disclosed).
- 11x11 status unchanged (UNKNOWN; no verdicts consumed).

## Relation to published items

- **K3233**: resolves its explicitly-recorded k >= 3 conjecture up to
  the multiplicity >= 3 residual; corrects its log's obstruction
  diagnosis (the dual IS the hypergraph cycle space for every k - the
  k >= 3 difficulty was never the dual lemma, only the reconstruction,
  which Lemma 4-6 now supply). K3233's Lemmas 3-6 are used as the k = 2
  black box inside Lemma 6.
- **K3230**: its coprime constructive direction is the (⇐) side and
  the positive controls of U6/U7.
- **K3232**: the k-factor CRT framework's non-coprime boundary is now
  a theorem for odd factors with multiplicity <= 2.
- **K3223 / K3222 / K3225 / K3226 / K3227**: unchanged; the 2-factor
  statements are all specializations of K3233, which (T) extends to
  k >= 3.
- **claim-2026-12-25-0245z-oddq-grid-gcd-allparity** (parallel session,
  staked as provisional K3235): an independent k = 3 route (same
  corrected dual lemma, pair counts, maximal-clique/line recovery of
  the Hamming structure) aiming at the full k = 3 case including
  repeated sizes and the Aut determination. The k = 3 specialization
  of (T) overlaps its scope; (T) is independent at k >= 2 with the
  mixed-sigma lemma, the k >= 4 tuples of U5/U6, and the slice
  reduction as its own contributions. Recorded to keep the parallel
  discovery honest.

## Files

- `scripts/kfactor_noncyclicity_verify.py` - self-contained verifier
  (stdlib only), writes `kfactor_noncyclicity_verify.json` to the CWD.
- `outputs/kfactor_noncyclicity_verify.json` - per-check records.
- `outputs/kfactor_noncyclicity_verify.log` - captured stdout of a clean run.
- `MANIFEST-sha256` - sha256 of all kit files.

## Reproduce

```
cd outputs
python3 ../scripts/kfactor_noncyclicity_verify.py    # ~5s, exit 0, RESULT: ALL PASS
```
