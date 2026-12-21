# Round 61 — the maximum-cap layer as a binary code and an integer lattice

Rounds 50–56 counted caps, 57 split strata into orbits, 58 measured distances
between two caps, 59 studied the algebra a stratum generates, 60 asked how the
top layer covers the layers below. All of those treat caps as *objects*. This
round changes the category: it takes the incidence vectors of the maximum caps
and asks what they generate.

For a board with point set `Ω` (`|Ω| = v`) and maximum-cap family `MAX` (every
cap of size `alpha`, `N = |MAX|`), let `A` be the `v × N` 0/1 incidence matrix
and put

    C = < 1_M : M in MAX >  over F_2          L = < 1_M >  over Z.

Prior art check: before writing the items, `ripgrep` over
`research/knowledge/items/` returned zero hits for `binary code`, `linear code`,
`weight enumerator`, `Smith normal`, `dual code`, `self-orthogonal`, `rank over`
and `Gaussian elimination` (they now hit this round's own item). The 34 English
`lattice` hits are unrelated, but the *toolbox* is not unique: `K1752` uses
congruences, Smith normal form and lattice saturation on the m-ovoid cover
system of W(3,7), and `K1753` is its cell version — a different object, the same
arithmetic. What is new here is applying it to the maximum-cap layer. The
covering lens is `K1826` (cap partitions / chromatic number); designs and ranks
are `K1596`/`K1660`.

## Four elementary lemmas

1. **Invariance and parity.** `C` and `L` are `G`-modules for the point group,
   so `dim C`, the weight enumerator of `C` and `C^perp` are board invariants.
   If `alpha` is even then `1_Ω ∈ C^perp`, because `1_Ω · 1_M = alpha`.
2. **Augmentation.** Every generator has coordinate sum `alpha`, so
   `L ⊆ M_alpha := { x ∈ Z^v : sum x_i ≡ 0 mod alpha }`. If `L` has rank `v`
   then `alpha` divides `[Z^v : L]`, and if the index *equals* `alpha` then
   `L = M_alpha` exactly — both are full-rank lattices of the same index.
3. **Duality dictionary.** `x ∈ C^perp` iff `|supp(x) ∩ M|` is even for every
   maximum cap `M`. Hence `d^perp = 1` iff some point lies in no maximum cap,
   and, **when every point lies in at least one maximum cap**, `d^perp = 2` iff
   two points lie in exactly the same maximum caps (without that hypothesis only
   the forward direction holds: two uncovered points have the same empty
   family). So `d^perp` is a separation invariant of the layer.
   and `d^perp = 2` iff two points lie in exactly the same maximum caps. The
   dual distance is a separation invariant of the layer.
4. **Smith counts.** With `r = rank_Q(A)` and Smith normal form
   `diag(d_1..d_r, 0..)`, reduction mod `p` kills exactly the `d_i` divisible by
   `p`, so `rank_Fp(A) = #{i : p ∤ d_i}` and
   `mult_p := r − rank_Fp(A) = #{i : p | d_i}`. This is exact Smith data.

`ker(A mod 2)` has dimension `N − dim C`; its elements are **even covers** — sets
of maximum caps covering every point an even number of times. Its minimum weight
`kappa` is the smallest nontrivial mod-2 relation among the maximum caps.

## Results

| board | v | alpha | N | rank_Q | rank_F2 | rank_F3 | rank_F5 | rank_F7 | dim C | d^perp | kappa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| doily = W(3,2) | 15 | 5 | 6 | 6 | 5 | 6 | 6 | 6 | 5 | 3 | 6 |
| GQ(2,4) | 27 | 6 | 72 | 27 | 26 | 21 | 27 | 27 | 26 | 27 | 6 |
| W(3,3) | 40 | 7 | 2,880 | 40 | 40 | 40 | 40 | 39 | 40 | ∞ | > 2 |
| H(3,4) | 45 | 9 | 200 | 25 | 25 | 25 | 25 | 25 | 25 | 8 | 4 |
| W(3,4) | 85 | 17 | 120 | 35 | 25 | 35 | 35 | 35 | 25 | 5 | > 5 |

Lattice data: the doily's lattice has saturation index 2; `GQ(2,4)` has full
index `4374 = 2 · 3^7` (six invariant factors are divisible by 3 and exactly
one of those six, 18, by 9);
`W(3,3)` has full index `7 = alpha`, hence `L = M_7`; `H(3,4)` is **primitive**
(rank 25, saturation index 1, so every invariant factor is 1); `W(3,4)` has rank
35 with a rank-35 minor of determinant `2^12`, and `mult_2 = 10` of its Smith
factors even.

Structural identifications (see `K1896`): the doily's `C` is the cut space of
`K_6` and `C^perp` its cycle space; `GQ(2,4)`'s `C^perp = <1_Ω>` so `C` is the
even-weight code; `W(3,4)`'s distance-5 dual word is a **5-cap** meeting each of
the 120 ovoids in 0 or 2 points.

## Gates

* The MacWilliams identity relates the enumerator of `C` (from an echelon basis)
  to the enumerator of `C^perp` (from solving the orthogonality system). Both
  are enumerated only when `2^dim <= 2^20`; the identity is asserted, so a wrong
  enumerator cannot pass. It fires on the doily, the only board where both sides
  are small enough.
* `d^perp` is computed twice wherever both routes exist: by exhaustive
  enumeration of `C^perp` when its dimension is small, and by meet-in-the-middle
  on zero-sum subsets otherwise. `H(3,4)` agrees at 8 and the doily at 3.
  `GQ(2,4)` reaches 27 by enumeration while the meet-in-the-middle only certifies
  `>= 14`; the ranges do not overlap, so the code asserts `27 > 13` rather than
  comparing the two values.
* `kappa` has two routes only when `N - dim C <= 20`, where `ker(A mod 2)` can be
  enumerated outright. That happens on the doily alone (kernel dimension 1), where
  both routes give 6. On the other boards `kappa` rests on the meet-in-the-middle
  and the claim is the certified lower bound.
* The index is computed twice for full-rank boards: by an incremental HNF basis
  and by an explicit nonsingular minor, with `minor % index == 0` asserted.
* `|MAX|` is asserted against `EXPECTED_MAXCAPS`, quoting `K1826` (doily 6),
  `K1867` (GQ(2,4) 72 and H(3,4) 200), `K1827` (W(3,3) 2,880) and `K1863`
  (W(3,4) 120); every board's SRG parameters are asserted from its own adjacency
  data. Two further assertions (no duplicate maximum cap, `sum(deg) == N·alpha`)
  are structurally true and are not gates.
* `test_codelattice.py` re-derives the doily's code from `frozenset` symmetric
  differences (no bitmask elimination), the cut/cycle space of `K_6` from
  scratch, the determinant from permutations, the rank over `F_p` from explicit
  Gauss–Jordan, and the minimum zero-sum from brute-force subset enumeration.
  The gcd-of-minors oracle for the lattice index uses the permutation
  determinant, not the routine under test. 19 tests.

## Reproducibility

    python run.py          # writes output/code.json

Deterministic: no timings or paths in the payload, keys sorted. Two runs give
the same md5 `343b96a62e1110ffffba215a6a4ccfcf` (4,975 bytes, 309 lines).

## Not computed

* `W(3,4)`'s enumerators: `dim C = 25` gives `2^25` words and `dim C^perp = 60`,
  both far above the enumeration budget, so only ranks are reported there.
* `W(3,3)`'s `kappa`: the kernel has dimension 2,840 over 2,880 caps and the
  meet-in-the-middle stops at weight 2; the report says `kappa > 2` only.
* `W(3,4)`'s exact saturation index: the data give `2^10 <= sat <= 2^12` (the
  rank-35 minor bounds it above, `mult_2 = 10` bounds it below). Pinning it
  needs a Smith normal form, which this experiment does not compute.
* q = 5 and q = 7 are not enumerated; no board beyond the five is touched.
