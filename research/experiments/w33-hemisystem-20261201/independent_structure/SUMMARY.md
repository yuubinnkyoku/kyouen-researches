# Hemisystems of W(3,3) = GQ(3,3) — exhaustive enumeration and structure

Experiment: `research/experiments/w33-hemisystem-20261201/independent_structure/`
Date: 2026-12-01. Everything below is computed from scratch in this directory
(own board construction, own rational Gaussian elimination, own exhaustive DFS,
own enumeration of Sp(4,3)). No git command was run; no file outside this
directory was created, modified or deleted.

Files:

| file | content |
| --- | --- |
| `hemisystem.py` | board, exact count (3 independent methods), structure of a hemisystem, Sp(4,3) orbit/stabiliser, writes `result.json` |
| `enrich.py` | imports `hemisystem`, adds stabiliser identification, induced-graph spectrum, pair counts; writes `structure_extra.json` |
| `result.json` | all required keys (see table at the end) |
| `structure_extra.json` | refined group- and graph-theoretic data |
| `SUMMARY.md` | this file |

Runtime: `python hemisystem.py` 3.0 s, `python enrich.py` 6.0 s (pure Python 3.12,
no third-party code in the main computation; `sympy` is used only for the exact
characteristic polynomial of the 20-vertex induced graph).

---

## 1. The board (verified)

Points are the 40 one-dimensional subspaces of `F_3^4`, each stored by its
normalised representative (first non-zero coordinate equal to 1).
`B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 3)`; lines are the totally isotropic
2-spaces.

Checked and true:

* 40 points, 40 lines; every line has exactly 4 points; every point is on exactly 4 lines.
* Two distinct points lie on **at most one** line (max = 1, 0 pairs with 2 lines);
  240 collinear pairs = 40·12/2, so the collinearity graph is 12-regular.
* Every point is absolute (`B(x,x) = 0`); every line is totally isotropic;
  `B` is alternating and non-degenerate.
* 130 two-dimensional subspaces in total = Gaussian binomial `[4 choose 2]_3`;
  40 of them are isotropic (= the lines), **90 are non-isotropic**. Each of the 90
  consists of 4 pairwise non-collinear points and is a **maximal** partial ovoid of
  size 4 (verified: no 5th point is non-collinear with all four).
  Hence the "90 maximal partial ovoids of size 4" of the task are exactly the
  non-isotropic 2-spaces.
* The collinearity graph is srg(40,12,2,4).

## 2. Exact enumeration

`A` = 40×40 point–line incidence matrix, and we solve `A x = 2·1` with `x ∈ {0,1}^40`.

* `rank_Q(A) = 25`, so the solution space of `A x = 2·1` is an affine space of
  dimension **15**. (Consistent with `A A^T = A_coll + 4I` and the point-graph
  eigenvalues 12, 2^24, (-4)^15, giving rank 25.)
  `x = (1/2)·1` is a particular solution because every line has 4 points.
* `rank_{GF(2)}(A) = 25` as well, so `dim ker_{GF(2)}(A) = 15`; since
  `A x = 2·1 ⟹ A x ≡ 0 (mod 2)`, every hemisystem is a 0/1 vector of this
  15-dimensional binary kernel.

Three **independent** complete enumerations were run and all give the same answer:

| method | count |
| --- | --- |
| 1. exhaustive DFS over points with unit propagation on the 40 line constraints (2655 search nodes) | 432 |
| 2. brute force over all 2^15 = 32768 elements of `ker_{GF(2)}(A)`, filtering by exact line sums | 432 |
| 3. all 2^15 0/1 assignments of the 15 free coordinates of the rational affine solution space, back-substituting the pivots exactly (integer-scaled RREF) | 432 |

**There are exactly 432 hemisystems.** They are listed in full in
`result.json → "hemisystems"` (432 × 20 point indices).

## 3. Structure of a hemisystem

Representative (index list, indices are positions in the sorted normalised
point list):

```
S = [1,2,3,5,6,9,10,12,14,15,17,19,20,23,24,26,27,28,31,32]
  = (0010),(0011),(0012),(0101),(0102),(0112),(0120),(0122),(1001),(1002),
    (1011),(1020),(1021),(1101),(1102),(1111),(1112),(1120),(1200),(1201)
```

All 432 hemisystems have identical intersection histogram and identical
collinearity degree sequence (checked for every one of them).

**(a) Line-intersection histogram** `[#lines with |S∩L| = 0,1,2,3,4]`

```
[0, 0, 40, 0, 0]
```

i.e. every one of the 40 lines meets `S` in exactly 2 points.

**(b) Induced subgraph on S in the collinearity graph**

Degree sequence `[4,4,...,4]` (20 entries), i.e. `S` induces a **4-regular graph
on 20 vertices with 40 edges**, because each point of `S` lies on 4 lines and each
of those lines contributes exactly one further point of `S`.

Further invariants of this induced graph (exact, `enrich.py`):

* connected, 20 vertices, 40 edges, **triangle-free** (0 triangles),
  30 four-cycles, girth 4, diameter 3;
* characteristic polynomial
  `(λ-4)(λ-2)^5(λ+1)^8(λ²+2λ-4)^3`,
  spectrum `4^1, 2^5, (-1)^8, (-1±√5)^3`  (the `√5` block has multiplicity 3 each);
* common-neighbour distribution: 0 for every edge; over the 150 non-edges
  `{cn=0: 60, cn=1: 60, cn=2: 30}` — so it is **not** strongly regular;
* triangle-freeness is notable: in srg(40,12,2,4) every edge lies in exactly
  2 triangles, so for every internal edge of `S` both common neighbours lie in `S^c`.

**(c) Self-polar?**

The symplectic polarity `⊥ : p ↦ p^⊥` maps a point to a **plane** and every
isotropic 2-space satisfies `L^⊥ = L`. Computed facts:

* all 40 points are absolute (`p ∈ p^⊥`), all 40 lines are absolute (`L^⊥ = L`);
* consequently the correlation `p ↦ p^⊥` is, after the standard self-duality of
  W(3,3) (a plane `V` is sent back to `V^⊥`, a point), the **identity** on the
  point set. So "`S` is invariant under the polarity" is **vacuous** here — it
  holds for all 432 hemisystems and distinguishes nothing. That is a genuine
  degeneracy of W(3,3) (all points and all lines absolute), not an omission.
* `S` is **not** perp-closed: `|S ∩ p^⊥| = 5` for every `p ∈ S` (that is
  `p` plus its 4 collinear `S`-partners) and `|S ∩ p^⊥| = 8` for every `p ∉ S`.
  No point's perp contains more than 5 points of `S`.
* `⊥S = {x : B(x,p) = 0 for all p ∈ S} = ∅`; `S` spans all of `F_3^4`
  (span dimension 4), so the perpendicular of the whole hemisystem is empty.
* The meaningful "polar symmetry" that does exist is **complement symmetry**:
  `S^c` is again a hemisystem, it lies in the same Sp(4,3)-orbit, and there are
  exactly **60** group elements mapping `S` onto `S^c` (and 60 fixing `S`).
  Hence the setwise stabiliser of the pair `{S, S^c}` has order **120**.

**(d) The 4 lines through each point**

For **every** one of the 40 points `p`, the multiset of the four numbers
`|S ∩ L|` over the four lines `L` through `p` is `{2,2,2,2}` — there is no
`2+2` splitting and no other pattern, in either case:

* `p ∈ S`: each of the 4 lines carries `p` plus exactly one further point of `S`;
* `p ∉ S`: each of the 4 lines carries exactly 2 points of `S`, none of them `p`.

The genuine 4/8 split is on the 12 collinear points: `p ∈ S` ⟹ 4 of them in `S`
and 8 in `S^c`; `p ∉ S` ⟹ 8 in `S` and 4 in `S^c`. So only the two values
`4` and `8` occur for `|S ∩ (p^⊥ \ {p})|` over all 40 points.

**(e) Collinear partners of a point of S**

**4** (not 12, not 6): the 4 lines through `p` each meet `S` in 2 points, one of
them `p`, so `p` has exactly 4 `S`-neighbours; the same count follows from
`|S|·4 = 80 = Σ_L |S∩L| = 40·2`.

**(f) Non-isotropic 2-spaces (maximal 4-ovoids) inside S**

Exactly **10** of the 90 non-isotropic 2-spaces are contained in `S`
(the same number for every hemisystem, checked over the whole set):

```
[1,6,9,12]  [1,14,17,20]  [2,5,9,10]  [2,23,27,28]  [3,15,17,19]
[3,24,26,28]  [5,14,24,31]  [6,15,23,31]  [10,20,26,32]  [12,19,27,32]
```

Each of the 20 points of `S` lies in exactly 2 of them; of the 45 pairs of these
10 blocks, 20 meet in one point and 25 are disjoint.

## 4. Group action of Sp(4,3)

`Sp(4,3)` was generated from **4 symplectic transvections**
`τ_v(x) = x + B(x,v)v` and its full permutation action on the 40 points was
enumerated by BFS; the generated group has order **25920 = 51840/2 = |PSp(4,3)|**
(the kernel `{±I}` acts trivially, so this is the full effective group).

| quantity | value |
| --- | --- |
| `|Sp(4,3)|` | 51840 |
| effective permutation group on 40 points | 25920 = PSp(4,3) |
| orbit of one hemisystem | **432** (all of them) |
| stabiliser order in PSp(4,3) | **60** |
| stabiliser order in Sp(4,3) | **120** |
| orbit · stabiliser | 432 · 60 = 25920 ✓ |
| number of orbits of hemisystems | **1** |
| number of complementary pairs `{S, S^c}` | 216 (= 25920/120) |

Structure of the stabiliser (`enrich.py`):

* element-order profile `{1: 1, 2: 15, 3: 20, 5: 24}` ⟹ **Stab(S) ≅ A5**
  (order 60, 15 involutions, no elements of order 4 or 6);
* `A5` acts **transitively on the 20 points of S**, with point stabiliser of
  order **3**; the point stabiliser has orbits `1+3+3+3+3+3+3+1` on `S`
  (it fixes exactly 2 points of `S`), and on the 4 `S`-neighbours of a fixed
  point it fixes one and cyclically permutes the other three.
  This profile is exactly the one of `A5` acting by conjugation on its **20
  elements of order 3** (there the centraliser of a 3-cycle is `C3`, and that
  `C3` fixes the 3-cycle and its inverse and moves the other 18 in six 3-cycles),
  so `S` is naturally identified with the 20 elements of order 3 of `A5`.
* the setwise stabiliser of `{S, S^c}` has order **120** with element-order
  profile `{1: 1, 2: 25, 3: 20, 4: 30, 5: 24, 6: 20}` ⟹ **≅ S5**, containing
  `Stab(S) ≅ A5` with index 2.

**Consequently there is exactly one Sp(4,3)-orbit of hemisystems of W(3,3)**;
`S` and its complement are equivalent, and all 432 hemisystems are
`Sp(4,3)`-images of the single representative above.

## 5. Consistency identities (all checked numerically)

* `432 · 40 / 240 = 72`: every **collinear** pair of points lies in exactly
  72 hemisystems (computed: all 240 pairs give 72).
* `432 · 150 / 540 = 120`: every **non-collinear** pair lies in exactly
  120 hemisystems (computed: all 540 pairs give 120).
* `|S|·4 = 80 = 40·2` (incidence count), `|S| = 20`.
* complement closure: 432/2 = 216 pairs, `S ≠ S^c`.
* The DFS, the GF(2) brute force and the rational affine enumeration agree, so
  the count 432 is not an artefact of one search strategy.

## 6. Required `result.json` keys

| key | value |
| --- | --- |
| `board` | full board data + verification booleans + point labels + line list |
| `count_hemisystems` | `432` |
| `solution_space_dimension` | `15` |
| `line_intersection_histogram` | `[0,0,40,0,0]` |
| `collinearity_degree_sequence` | `[4]*20` |
| `collinear_partners_of_a_point` | `4` |
| `nonisotropic_2spaces_inside` | `10` |
| `orbit_size` | `432` |
| `stabiliser_order` | `60` (in PSp(4,3); `stabiliser_order_in_Sp43 = 120`) |
| `number_of_orbits` | `1` |
| `hemisystems` | full list of 432 sets of 20 point indices |

Extra keys: `rank_of_incidence_matrix_over_Q`, `rank_of_incidence_matrix_over_GF2`,
`kernel_over_GF2_dimension`, `gf2_cross_check`, `independent_counts`,
`orbit_sizes_of_hemisystems`, `per_point_line_splits`, `perp_and_polarity`,
`representative_S`, `nonisotropic_2space_facts`, `dfs_nodes`.

## 7. One-paragraph description

W(3,3) has **exactly 432 hemisystems**, forming a **single** orbit under
`Sp(4,3)` (effective group `PSp(4,3)` of order 25920) with stabiliser `A5` of
order 60 (120 in `Sp(4,3)`); equivalently there are 216 complementary pairs with
setwise stabiliser `S5`. Each hemisystem `S` is a 20-point set meeting every line
in exactly 2 points, so the induced collinearity graph on `S` is 4-regular with
40 edges, triangle-free, of girth 4 and diameter 3, with spectrum
`4, 2^5, (-1)^8, (-1±√5)^3`; each point of `S` has exactly 4 collinear partners
inside `S`, and the 12 collinear points of any point split 4|8 (`p ∈ S`) or 8|4
(`p ∉ S`); `S` contains exactly 10 of the 90 non-isotropic 2-spaces
(= maximal 4-ovoids), each point of `S` lying in exactly 2 of them; and `S` is
complement-symmetric (60 group elements swap `S` with `S^c`) but not
perp-closed (`|S ∩ p^⊥| = 5` for `p ∈ S`, and `⊥S = ∅`), the symplectic
polarity being trivial on the point set of W(3,3) because every point and every
line is absolute.

## Reproduce

```pwsh
cd research/experiments/w33-hemisystem-20261201/independent_structure
python hemisystem.py   # ~3 s, writes result.json, asserts all internal checks
python enrich.py       # ~6 s, writes structure_extra.json
```
