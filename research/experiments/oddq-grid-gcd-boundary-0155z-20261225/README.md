# gcd != 1 boundary for grid(E_m, E_n): full odd classification (K3233)

Session: 0155z fastlane, 2026-12-25. Knowledge item: **K3233**.

This resolves the problem left open by K3232 ("gcd != 1 boundary: when is
the grid cyclic? remains open") for the 2-factor odd case, and corrects a
side-note of K3223. The CRT product framework (K3227-K3232) covers
pairwise-coprime factors; K3233 now closes the complementary boundary:
for odd factors the grid is cyclic **exactly** on the coprime side, and
the obstruction is computed two more independent ways (dimension route,
weight-distribution route) that do not use the automorphism theorem.

## Setup

m, n odd, >= 3. E_n = even-weight code (dim n-1). Cells (i,j) <-> edges
of K_{m,n}; N = mn.

- **grid** G = grid(E_m, E_n) = (1⊗E_n) + (E_m⊗1), dim m+n-2.
- **Z** = cycle space of K_{m,n} = span of the 2x2 squares
  {i,i'}x{j,j'}, dim (m-1)(n-1). Z is contained in the even-weight space
  (every element of a graph cycle space is an even subgraph).
- **J** = all-ones word, weight mn (odd).
- **cut space** C = span of the vertex cuts
  delta(S_R, S_C) = {(i,j) : [i in S_R] xor [j in S_C]}, dim m+n-1.

## Main theorem (K3233, proved)

**(T)** For odd m, n >= 3:

    grid(E_m, E_n) is permutation-equivalent to a cyclic code of length mn
    <=>  gcd(m, n) = 1.

Moreover

    Aut(grid(E_m, E_n)) = (S_m x S_n) : [C_2 if m = n]

(order m! n!, doubled exactly when m = n).

## Proof

**Lemma 1 (structure).** G = C ^ even (the even-weight cuts), and
G^perp = Z + span{J} (direct sum).
*Proof.* Grid generators are cuts: 1⊗u = delta(S_R = const, S_C = pattern
of u) and v⊗1 = delta(pattern of v, const); all grid words have even
weight (u, v even). A cut delta(S_R,S_C) has weight
|S_R|n + |S_C|m - 2|S_R||S_C| = |S_R| + |S_C| (mod 2), and single stars
show the parity map C -> F_2 is onto, so dim(C ^ even) = m+n-2 = dim G,
forcing G = C ^ even. For the dual: squares and J are orthogonal to both
generator types (a square meets 1⊗u in 2·(u_j + u_j') = 0 and v⊗1 in
2·(v_i + v_i') = 0; J meets 1⊗u in m·wt(u) = 0 and v⊗1 in n·wt(v) = 0,
m, n odd), J has odd weight so J ∉ Z, and
(m-1)(n-1) + 1 = N - (m+n-2) forces G^perp = Z ⊕ span{J}. [S1]

**Lemma 2 (Aut via Z).** Aut(G) = {π ∈ S_N : π(Z) = Z}.
*Proof.* Aut(G) = Aut(G^perp) (standard duality). Every coordinate
permutation fixes J, so π(Z ⊕ span J) = π(Z) ⊕ span J. If
π(Z) ⊕ span J = Z ⊕ span J with π(Z), Z inside the even-weight space and
J outside it, then for x ∈ π(Z) write x = z + λJ: weight parity forces
λ = 0 (z + J has weight mn - wt(z), odd), so π(Z) ⊆ Z, and symmetrically
Z ⊆ π(Z). [S1 checks the ingredients]

**Lemma 3 (min supports).** The weight-4 words of Z are exactly the
C(m,2)C(n,2) squares. Hence π(Z) = Z <=> π permutes the square set.
[S2: exhaustive over Z at 5 pairs]

**Lemma 4 (the square hypergraph determines the grid).** For distinct
cells x = (i,j), y = (i',j') the number of squares containing both is
- m - 1  if i = i' (choose the second row: m-1 ways; the column pair is
  forced to {j, j'}),
- n - 1  if j = j' (symmetric),
- 1      if i ≠ i' and j ≠ j' (the unique square {i,i'} x {j,j'}).
[S3: exhaustive at 5 pairs]

*Case m ≠ n (both >= 3):* the three counts m-1, n-1, 1 are pairwise
distinct, so the relations "same row" and "same column" are definable
from the square set alone. A square-preserving π therefore maps rows to
rows and columns to columns: π = (ρ, κ) ∈ S_m x S_n. Conversely every
(ρ, κ) permutes squares.

*Case m = n (>= 3):* the definable relation is "same row or same column"
(count n-1 >= 2, vs 1). Maximal cliques of this rook graph of size >= 3
are exactly the rows and columns, so π permutes the set of m+m lines.
Two lines of the same type are disjoint while a row and a column meet in
one cell; disjointness is preserved, so either all rows map to rows and
columns to columns, or all rows map to columns and columns to rows
(possible only because m = n). Hence π ∈ (S_m x S_m) ⋊ ⟨τ⟩, τ = transpose;
conversely both types permute squares. [S4: brute-force over all 9!
permutations at (3,3) gives exactly 72 = 2·(3!)² elements, re-verifying
K3223's Aut computation]

Combining Lemmas 2-4: **Aut(G) = (S_m x S_n) : [C_2 if m=n]**. (Direct
inclusion S_m x S_n ⊆ Aut(G) is also clear: row permutations fix 1⊗u and
permute v⊗1 within E_m⊗1, and E_m is permutation-invariant; τ swaps the
two generator types when m = n.)

**Lemma 5 (cyclic criterion).** A binary code of length N is equivalent
to a cyclic code <=> its automorphism group contains an N-cycle.
(Standard relabeling: conjugate the N-cycle to the cyclic shift.)

**Lemma 6 (cycle count).** (ρ, κ) acting on cells has
Σ_{c ∈ cyc(ρ), d ∈ cyc(κ)} gcd(c, d) orbits (CRT on each pair of
cycles). A single mn-orbit forces both ρ and κ to be full cycles, and
then the orbit count is gcd(m, n). So a pure element is a single
mn-cycle <=> gcd(m, n) = 1. If m = n, a transpose element
σ = (ρ, κ)τ satisfies σ² = (ρκ, κρ), a PURE element; if σ were a single
m²-cycle then σ² would also be one (m² odd), but a pure element is a
single m²-cycle only if both components are full m-cycles AND
gcd(m, m) = 1, impossible. So no transpose element is an m²-cycle for
m >= 2 odd. [S5: exhaustive census over (S_m x S_n)[:C_2] at 16 pairs
2 <= m <= n <= 6, any parity, including the m = 2 exceptions]

**Assembly.** If gcd(m,n) = 1: the full row cycle and full column cycle
give σ ∈ S_m x S_n ⊆ Aut(G) which is a single mn-cycle (Lemma 6;
constructively checked to preserve the grid word-set at (3,5),(3,7),
(5,7) [S10]), so G is cyclic-equivalent (Lemma 5). If gcd(m,n) > 1:
by Lemma 6 no element of Aut(G) = (S_m x S_n)[:C_2] is a single mn-cycle,
so G is not cyclic-equivalent. QED

The hypothesis "odd, >= 3" is used at exactly three points, each of which
fails visibly outside it (all census-documented [S5, S11]):
- J must have odd weight (Lemma 2's mod-J argument): fails for even mn;
  at (2,2) the grid is the repetition code with Aut = S_4, strictly
  larger than (S_2 x S_2):C_2, and a τ-element IS a 4-cycle.
- m, n >= 3: at m = 2 with n even, S_2 x S_n contains no 2n-cycle yet
  the grid IS cyclic at word level (K3225's duplicate structure; Aut is
  genuinely larger) - re-confirmed at (2,2), (2,4).
- m² odd in the transpose exclusion (m = 2 is exactly the exception).

## Independent per-pair routes (computed; do not use the Aut theorem)

**Dimension route [S7].** For N odd, cyclic codes of length N correspond
to divisors g | x^N + 1 = ∏_{d | N} Φ_{2d}(x), with dim = N - deg g and
deg g ranging over subset sums of the multiset {φ(d) : d | N}. For the
gcd > 1 pairs (3,3), (3,9), (5,5), (7,7), (9,9), (5,15), (5,25) the
target dim m+n-2 is NOT a subset sum: **no [mn, m+n-2] cyclic code exists
at all**, so the grid is not cyclic, per-pair complete, by a route that
is independent of Lemmas 1-6. Coprime controls (3,5),(3,7),(5,7),(5,9)
are reachable, as they must be.

**Weight-distribution route [S8].** Where the dimension IS reachable:
(3,15) has 9 and (3,21) has 168 dim-matching cyclic codes; ALL were
enumerated and NONE has the grid's weight distribution - per-pair
complete, again independent of the Aut theorem. Positive controls:
at coprime pairs the grid's weight distribution coincides with the
CRT-predicted cyclic code's (confirms the grid construction matches the
repo's CRT conventions). (9,15), (15,15) are dimension-reachable but
their factor degrees (36, 60) make explicit enumeration infeasible;
for these the theorem is the only route (recorded as such).

**K3223 side-note correction [S9].** x^9 + 1 = (x+1)(x²+x+1)(x⁶+x³+1) is
squarefree, so the achievable dims of length-9 cyclic codes are the
subset sums of {1,2,6} = {0,1,2,3,6,7,8,9}: **no [9,4] cyclic code
exists**. The polynomial code with g = (x+1)³Φ₃ that K3223's side-note
exhibited is NOT cyclic (g does not divide x^9+1); machine check
confirms its weight distribution {0:1, 4:9, 6:6} coincides with
grid(3,3)'s. So the side-note's "cyclic" label was an error; K3223's
E_3 x E_3 non-cyclicity conclusion stands and is now a special case of
the universal theorem.

## Mixed / even gcd > 1 pairs (computed)

- **Cut characterizations [S11]**, verified by containment + equal
  dimension at (3,4),(3,8),(5,4),(9,6),(4,4),(4,6),(6,8),(4,12):
  m odd, n even: grid(E_m,E_n) = {delta(S_R,S_C) : |S_C| even};
  both even:     grid(E_m,E_n) = {delta(S_R,S_C) : |S_R|, |S_C| even},
  dim m+n-3 (one further parity relation collapses).
- **Per-pair non-cyclicity**: (4,4) 4368 codes and (4,6) 2472 codes via
  the wt-dist route (complete); (9,6), (6,9) via the dimension route
  (complete); (6,8), (4,12) are dim-reachable with ~5M / ~18M codes -
  NOT enumerated, NOT claimed.
- The general even-involving classification remains open (the mod-J
  argument of Lemma 2 fails there, so even the Aut group is not pinned
  down by this kit).

## k >= 3 (conjecture, NOT claimed as theorem)

The pure-product part generalizes: Π S_{n_r} acting coordinate-wise on
the k-factor grid has Σ (Π c_i)/lcm(c_i) orbits, so a single N-cycle
requires pairwise coprimality, and full cycles give one when the n_r
are pairwise coprime. Verified: no single N-cycle at (3,3,3), (3,3,5),
(3,5,5); constructive 105-cycle at (3,5,7) [S6]. However the analogue
of Lemmas 2-4 - whether Aut of the k-partite complete hypergraph's
cycle space equals the hypergraph automorphisms - is NOT established
for k >= 3, so the full k-factor classification is recorded as a
conjecture only.

## oddq connection

The 52 exceptions (K3226) are all cyclic-equivalent-confirmed. By (T),
no 2-factor odd gcd > 1 grid can be isomorphic to any of them
(isomorphism preserves cyclic-equivalence), which constrains the
exception structure search space.

## Census (machine verification)

`scripts/grid_gcd_boundary_verify.py`, deterministic, stdlib only,
~88 s, exit 0, byte-identical JSON on re-run (runtime is log-only and
excluded from the JSON):

| check | content | scope |
|---|---|---|
| S1 | G = cut^even, G^perp = Z⊕span J, dims | 15 odd pairs |
| S2 | wt4(Z) = 2x2 squares exactly | 5 pairs |
| S3 | pair square-counts (m-1, n-1, 1) | 5 pairs |
| S4 | brute-force Aut(3,3) over all 9! = 72 | (3,3) |
| S5 | single mn-cycle census in (S_m x S_n)[:C_2] <=> gcd=1 | 16 pairs, 2<=m<=n<=6 |
| S6 | k-factor pure-product single N-cycle <=> pairwise coprime | 4 tuples |
| S7 | dimension route (no [mn,m+n-2] cyclic code) | 15 pairs |
| S8 | wt-dist route + coprime positive controls | (3,15),(3,21) + 5 controls |
| S9 | no [9,4] cyclic code; K3223 side-note correction | (3,3) |
| S10 | constructive mn-cycles preserving the grid | (3,5),(3,7),(5,7) |
| S11 | mixed/even cut characterizations + routes; m=2 words | 14 pairs |

## Epistemic status

- (T) and the Aut formula: universal proof (Lemmas 1-6), with every
  finite ingredient machine-checked.
- Dimension / wt-dist routes: per-pair finite-complete (independent of
  the Aut theorem).
- (6,8), (4,12): dim-reachable, not enumerated, not claimed.
- (9,15), (15,15): covered by the theorem only.
- k >= 3: conjecture.
- Even-involving general classification: open.
- check.py / build.py not run (no repo checkout; convention disclosed).
- 11x11 status unchanged (UNKNOWN; no verdicts consumed).

## Relation to published items

- **K3232**: fills its explicitly-open gcd != 1 boundary for the
  2-factor odd case; the CRT product framework is now closed on both
  sides of the coprimality boundary (coprime: K3227-K3232 closed forms;
  non-coprime odd: K3233 exact boundary).
- **K3223**: their E_3 x E_3 non-cyclicity is the m=n=3 special case;
  their Aut computation is re-verified by brute force (S4); their
  side-note "cyclic" label is corrected (S9).
- **K3222**: the <=> direction for coprime pairs was their contribution;
  K3233 supplies the converse and the exact boundary.
- **K3225**: the m=2 duplicate-structure exceptions are exactly the
  census-documented failure points of the mod-J and transpose arguments;
  re-confirmed at word level.
- **K3226**: the 52 exceptions cannot be 2-factor odd gcd > 1 grids.
- **K3227 / K3230 / K3231**: their pairwise-coprime hypotheses are now
  shown to be necessary, not merely sufficient, in the odd 2-factor case.

## Files

- `scripts/grid_gcd_boundary_verify.py` - self-contained verifier
  (stdlib only), writes `grid_gcd_boundary_verify.json` to the CWD.
- `outputs/grid_gcd_boundary_verify.json` - per-check records.
- `outputs/grid_gcd_boundary_verify.log` - captured stdout of a clean run.
- `MANIFEST-sha256` - sha256 of all kit files.

## Reproduce

```
cd outputs
python3 ../scripts/grid_gcd_boundary_verify.py    # ~88s, exit 0, RESULT: ALL PASS
```