# Round 76 — the local models of `M(W(3,3))`: the canonical join factorization

Round 71 decided, for each of the nine isomorphism types of link in the
maximum-cap subcomplex `M(W(3,3))`, whether it is a **suspension**: a join with
`S⁰`. Four were, five were not, and the five were left as "not a suspension",
which is a negative statement. This round tests **every join**, not just joins
with `S⁰`, and gets a positive structure: the five undecided types are
**join-prime**, and several of them are the local models that carry the manifold
structure.

## The factorization is canonical

Let `X` be a finite simplicial complex on a vertex set `V`. Call `X` a join
`A * B` when its facets are exactly `{f_A ∪ f_B}` over facets `f_A` of `A` and
`f_B` of `B`. A set is a **minimal non-face** when it is not a face but every
proper subset is.

> **Theorem.** Join the two vertices `u, v` when they lie in a common minimal
> non-face. Then `X` is the join of the subcomplexes induced on the connected
> components `C₁, …, Cᵣ` of that graph, and this is the **finest** join
> decomposition: every other decomposition coarsens it.

*Proof.* A union of faces, one from each `Cᵢ`, is a face: if it were not, it
would contain a minimal non-face, which lies inside one component by
construction. Conversely every face splits along the components because it
contains no minimal non-face. So the facets are exactly the unions, i.e. `X` is
that join; and since the minimal non-faces are intrinsic, the components are too,
so the factor multiset of the finest decomposition is an invariant of `X`. ∎

Uniqueness holds for the *finest* decomposition only: `Δ²` is both `Δ¹ * Δ⁰` and
the join of three points, since in both readings the facet set is `{012}`. So the
join rank is well defined only as the number of factors of the finest
decomposition, which is what the census below reports.

Two consequences matter here. First, that **join rank** is an invariant of the
complex finer than the f-vector: round 71's 8-vertex `S²` and `ΣC₆` have the same
f-vector `(8,18,12)` and different join structure. Second, a join of spheres is a
sphere, so every positive factorization is a proof of sphere-ness with no
computation.

The search for minimal non-faces is finite: every minimal non-face `S` has `S − v`
a face for each `v ∈ S`, hence `S ⊆ F ∪ {v}` for some facet `F` and some `v ∈ S`
outside `F`. So it suffices to scan the sets `F ∪ {v}`.

## The engine, and two defects it caught

- **The first version tested `F ⊆ S` instead of `S ⊆ F`** and therefore reported
  every subset of a facet as a non-face: the 16-cell came out join-prime. The
  16-cell is `S⁰ * S⁰ * S⁰ * S⁰` by round 71's independent proof, so the
  contradiction located the bug. The fixed engine returns exactly its four
  antipodal pairs as minimal non-faces.
- **`facets_of` compared every face with every other face**, which is `|faces|²`
  subset tests: 72 seconds for `M` and several minutes per call for `Δ`, enough to
  stall the first run twice. A face is maximal iff no single-vertex extension is a
  face, which is exact because a simplicial complex is closed under subsets, and
  costs `|faces| · |V|`. `M` now builds in 0.6 s.

## Controls

Fixed before the census, each with an answer known by hand:

| control | requirement | result |
|:--|:--|:--|
| 16-cell | four factors of two vertices | `[2,2,2,2]`, minimal non-faces = the 4 antipodal pairs |
| octahedron | three factors | `[2,2,2]` |
| `C₄` | two factors | `[2,2]` |
| `C₅` | join-prime (odd cycle) | one factor |
| simplex boundary | join-prime | one factor |
| `C₆` | join-prime (a 6-cycle is not a join) | one factor |
| torus, `RP²`, triangle, two spheres at a point | **not** spheres | all rejected |
| `RP²` orientability | not orientable | rejected |

The reconstruction is checked as well: `join_check` rebuilds the facet set from
the factors and compares it with the original, so a factorization is never
accepted on a rank count alone.

## The nine link types

`M` has 39 964 faces and 2 880 facets of size 7. The link of a `k`-face is
`5 − k` dimensional, so the nine types line up exactly with the face counts:

| type | dim | vertices | facets | multiplicity | join factors | factor |
|:--|--:|--:|--:|--:|:--|:--|
| `1/27` | 5 | 27 | 504 | 40 | `[27]` | **prime** |
| `2/18` | 4 | 18 | 112 | 540 | `[18]` | **prime** |
| `3/12` | 3 | 12 | 33 | 2 880 | `[12]` | **prime** |
| `3/8` | 3 | 8 | 16 | 360 | `[2,2,2,2]` | 16-cell |
| `4/8` | 2 | 8 | 12 | 6 480 | `[8]` | **prime** |
| `4/6` | 2 | 6 | 8 | 2 880 | `[2,2,2]` | octahedron |
| `5/4` | 1 | 4 | 4 | 8 640 | `[2,2]` | `C₄` |
| `5/5` | 1 | 5 | 5 | 5 184 | `[5]` | **prime** |
| `6/2` | 0 | 2 | 2 | 10 080 | `[2]` | `S⁰` |

The multiplicities sum to 37 084 = 39 964 − 2 880, the number of nonempty links,
and the columns reproduce the face counts of `M`:

```
f(M) = (40, 540, 3240, 9360, 13824, 10080, 2880)
f₁ = 540 = 540             f₂ = 3240 = 2880 + 360
f₃ = 9360 = 6480 + 2880    f₄ = 13824 = 8640 + 5184
```

**The five types round 71 could not decide by suspension are exactly the five
join-prime types with at least three vertices.** So the answer to round 71's open
question is not "these five are strange" but "these five are the join-prime
local models"; decomposability was the wrong axis to expect.

## The link chain

The vertex links of each type, by dimension and vertex count:

```
1/27 (dim 5)  ->  27 links of 2/18 (dim 4)
2/18 (dim 4)  ->   2 links of 3/8  + 16 links of 3/12   (dim 3)
3/12 (dim 3)  ->   3 links of 4/6  +  9 links of 4/8    (dim 2)
3/8  (dim 3)  ->   8 links of 4/6                       (dim 2)
4/6  (dim 2)  ->   6 links of 5/4                       (dim 1)
4/8  (dim 2)  ->   4 links of 5/4  +  4 links of 5/5    (dim 1)
5/4  (dim 1)  ->   4 links of 6/2                       (dim 0)
5/5  (dim 1)  ->   5 links of 6/2                       (dim 0)
```

Every entry is a homology sphere over `F_p` for all 25 primes `p ≤ 97`, and every
entry of dimension ≥ 2 has trivial `π₁` (edge-path Tietze elimination).

The census is not representative-based. Every one of the 37 084 nonempty links is
put through the certifier individually — grouping by f-vector would not be enough,
because round 71 has an explicit pair of complexes with the same f-vector that are
not isomorphic. The result, with zero failures:

```
dim 5  smale_dim5      40        dim 2  surface      9360
dim 4  freedman_dim4  540        dim 1  cycle       13824
dim 3  poincare_dim3 3240        dim 0  S0          10080
```

## Sphere certificates

The chain is certified from the bottom up. Each step is a named theorem applied
to finite data; none is a numerical coincidence.

- **dimension 0, 1, 2 — elementary.** Two isolated points; a cycle; a connected
  closed surface with `χ = 2`, which is `S²` by the classification of surfaces.
- **dimension 3 — Poincaré.** A closed orientable 3-manifold whose reduced
  homology is that of `S³` and whose `π₁` is trivial is `S³`.
- **dimension 4 — Freedman.** A closed 4-manifold homotopy equivalent to `S⁴` is
  homeomorphic to `S⁴`.
- **dimension 5 — Smale.** A closed simply connected homology 5-sphere is
  homeomorphic to `S⁵`.

In dimensions 3 and 4 the integral homology costs nothing extra: Poincaré duality
replaces `H_i` by `H^{n−i}`, and `π₁ = 1` kills the torsion. For `n = 3`,
`H_2 ≅ H^1 = Hom(H_1, Z) ⊕ Ext(H_0, Z) = 0`. For `n = 4`, `H_2 ≅ H^2 = Hom(H_2, Z)`,
so `H_2` is free, and `β_2 = 0` over `F_2` gives `H_2 = 0`. In dimension 5 the same
argument returns `H_2 ≅ Ext(H_2)`, which is consistent with any torsion group, so
**the torsion of `H_2` of the 27-vertex type is not excluded** — only its `p`-parts
for `p ≤ 97` are. That is the same standing caveat as rounds 66, 71 and 74.

## What the chain implies for `M`

A point in the interior of a `k`-face has link `lk(σ)` with `dim = 5 − k`. So:

> **`M(W(3,3))` is a topological 6-manifold at every point except possibly its
> 40 vertices.**

The `k = 2` links are 3-dimensional (Poincaré), the `k = 1` links are
4-dimensional (Freedman), and everything below is elementary. Only the vertex
links are 5-dimensional, and they are all the single type `1/27`: a closed
5-manifold with the homology of `S⁵` over all `p ≤ 97` and `π₁ = 1`. By Smale it is
`S⁵` — hence `M` is a topological 6-manifold — **provided `H_2(1/27; Z) = 0`**,
which is exactly the group the `p ≤ 97` scan cannot settle.

So the honest statement is: every link of `M` in dimension ≤ 4 is a sphere, and
`M` is a topological 6-manifold off a finite set of 40 points, with the question
reduced to one explicit 27-vertex complex.

## The cap complex itself is join-prime

Both `Δ(W(3,3))` (40 055 faces, 2 970 facets) and `M` (39 964 faces, 2 880
facets) have join rank 1 with the reconstruction exact: one factor on all 40
points, 240 and 330 minimal non-faces respectively. The join structure of this
geometry lives entirely in the links, not in the complex.

## Reproduce

```
cd research/experiments/w33-link-join-primes-20261211
uv run --locked python run.py            # 83 s, writes output/joinprime.json
uv run --locked python -m unittest test_joinprime -v
```

The artifact is `output/joinprime.json`, `sha256` printed by `run.py` and pinned
in K2079. Two consecutive runs are byte-identical.

## Limits

- `H_2` of the 27-vertex type is not settled integrally, so `M` is a topological
  manifold only modulo that group. Closing it needs a Smith normal form of the
  936 × 1728 boundary matrix, which is out of reach for exact arithmetic here.
- The join factorization is an invariant of the *triangulation*, not of the
  homotopy type: a different triangulation of `S⁵` can be join-prime. The census
  is therefore a statement about these complexes, not about the spaces.
- `W(3,4)`, `H(3,9)` and the other boards are untouched; the fifth board's
  `M(Q(4,3))` has no vertex links of this kind, since it is not a manifold.
- Round 71's `S⁰`-depth of `6/2` is 1 and its join rank here is also 1: `S⁰` is a
  single join factor, not a join of two factors. Counted as "nontrivial joins"
  there are three, not four.
