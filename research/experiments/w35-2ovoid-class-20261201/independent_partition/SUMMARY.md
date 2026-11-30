# W(3,5) = GQ(5,5): explicit partition into three disjoint 2-ovoids

Independent run, 2026-12-01. Directory:
`research/experiments/w35-2ovoid-class-20261201/independent_partition/`.

**Headline: the partition was verified.** The 156 points of W(3,5) split into three
pairwise disjoint 52-point 2-ovoids, each meeting all 156 lines in exactly 2 points.
The three parts are **not** all in the same orbit: the induced collinearity graphs
of `S1` and `S2` share one exact isomorphism invariant, while `S3` differs, and a
difference of an isomorphism invariant proves a different `Sp(4,5)`-orbit.

## 1. Board

Built from the definition (1-dimensional subspaces of `F_5^4`, the alternating form
`B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 mod 5`, lines = totally isotropic 2-spaces),
point index = position in the sorted list of canonical representatives (first non-zero
coordinate normalised to 1) — the same convention as the stored `S1`.

| check | value |
|---|---|
| points | 156 |
| lines | 156 |
| points per line | 6 |
| lines per point | 6 |
| collinear (orthogonal) point pairs | 2340 = 156·15 |
| non-collinear point pairs | 9750 |
| two points on exactly one line | yes |
| line-meet histogram | `{0: 9750, 1: 2340}`, max 1 |
| all lines totally isotropic | yes |
| collinearity degree of every point | 30 |

Two independent constructions were used and agree: (a) the span of any orthogonal pair
is a totally isotropic 2-space, deduplicated (`partition.py`); (b) every 2-subset is
expanded to its span and kept only if all 15 inner products inside the span vanish
(`crosscheck.py`, `examples.py`).

## 2. The three parts

* `S1` — read from
  `research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json`
  (52 indices), re-verified here as a 2-ovoid. Line histogram `{2: 156}`.
* `S2` — found by an exact DFS **with unit propagation restricted to the 104-point
  complement of `S1`**. Every line already carries 2 points of `S1`, so on the
  complement each line has exactly 4 allowed points and `S2` must take exactly 2 of
  them; propagation fires whenever a line has 2 chosen points (the rest are out) or
  when its remaining candidates are exactly the number still needed (all in). The
  search chose, at each node, the most constrained line and branched over the
  2-subsets of its remaining candidates. First solution after **8 nodes / 0.002 s**,
  well inside the 180 s cap. Verified: 52 points, line histogram `{2: 156}`.
* `S3` — the forced remainder (52 points). Verified: line histogram `{2: 156}`.

`S2` indices:

```
1 2 4 5 7 8 11 13 17 18 19 29 32 33 40 47 49 50 51 54 58 60 63 65 71 74 75 79 83
85 86 95 99 100 102 104 108 110 111 113 114 118 119 120 132 134 136 138 139 143 147 148
```

`S3` indices:

```
3 9 10 12 14 15 21 22 23 25 26 30 34 35 37 39 41 42 43 45 46 48 52 57 59 62 64 66 68
69 72 76 77 78 81 84 89 94 101 105 106 109 121 124 127 128 131 135 141 142 152 155
```

(`S1` = the 52 indices of the stored file; the three lists together are exactly
`0..155`.)

### Disjointness and cover

| S1∩S2 | S1∩S3 | S2∩S3 | |S1∪S2∪S3| | cover verified |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 156 | **yes** |

## 3. Line histograms

| part | line intersections | 2-ovoid |
|---|---|---|
| S1 | `{2: 156}` | yes |
| S2 | `{2: 156}` | yes |
| S3 | `{2: 156}` | yes |

## 4. Common-neighbour histograms of the induced collinearity graphs

For a part `S`, `N_S(v)` = points of `S \ {v}` collinear with `v`; the histogram is
over all `C(52,2) = 1326` unordered pairs `{u,v} ⊂ S` of `|N_S(u) ∩ N_S(v)|`.
Recomputed twice by different code (bitmask popcounts in `partition.py`, plain
adjacency lists in `crosscheck.py`) with identical results.

| part | common neighbours `0` | `1` | `2` | vertex degrees | edges | triangles |
|---|---|---|---|---|---|---|
| S1 | 684 | 504 | 138 | `{6: 52}` | 156 | 0 |
| S2 | 684 | 504 | 138 | `{6: 52}` | 156 | 0 |
| S3 | 780 | 312 | 234 | `{6: 52}` | 156 | 0 |

All three induced graphs are 6-regular, triangle-free, on 52 vertices with 156 edges
(so each part is a `(0,6)`-graph on 52 vertices), but they are **not** all isomorphic:
the pair-common-neighbour multiset is an exact isomorphism invariant (`S1,S2` have
`{0:684, 1:504, 2:138}`, `S3` has `{0:780, 1:312, 2:234}`), and the adjacency spectra
differ as well (largest deviation ≈ 0.986). Hence `S1 ≇ S3` and `S2 ≇ S3`, so the
partition members lie in **at least two different `Sp(4,5)`-orbits**.
`S1` and `S2` agree on every invariant computed (degree sequence, common-neighbour
multiset, triangles, edges, spectrum, WL hash), i.e. they are consistent with being in
one orbit — that is not a proof (an explicit group element was not exhibited).

### How robust is that?  Complete partner census

Two independent complete searches (2-subset line branching in `enumerate_partners.py`,
single-point IN/OUT branching in `complete_count.py`) agree:

* the stored `S1` has **exactly 4** disjoint 2-ovoids. They form two complementary
  pairs (if `S2` is a solution, so is `complement(S1∪S2)`), and in every partition
  containing `S1` the parts are `(A, A, B)` in the classes above — never homogeneous.
* starting instead from a **class-B** 2-ovoid, there are **54** disjoint partners, and
  those partitions are `(B, A, A)` (26) or `(B, B, B)` (28). So *homogeneous*
  partitions — all three parts sharing one invariant class — do exist (`examples.py`
  verifies one explicitly, `B`-class throughout).

Classes are labelled by the exact invariant above: `A = {0:684, 1:504, 2:138}`,
`B = {0:780, 1:312, 2:234}` (each with `{6: 52}` degrees). A difference proves
different orbits; agreement is only consistent with a common orbit, so "two classes"
should be read as "at least two orbits, with the census exhibiting exactly these two
invariant classes among the 2-ovoids disjoint from the two starting points".

## 5. Files

| file | content |
|---|---|
| `partition.py` | builds the board, verifies it, loads `S1`, DFS for `S2`, verifies `S3`, writes `result.json` |
| `result.json` | required deliverable: board, S1/S2/S3, flags, histograms, seconds (plus `dfs`, `induced_graphs`, `orbit_comparison`, ...) |
| `crosscheck.py` → `crosscheck.json` | second board construction, re-verification of every claim in `result.json` |
| `enumerate_partners.py` → `partners.json` | bounded enumeration of disjoint partners, per-solution invariant classes |
| `complete_count.py` → `complete_count.json`, `complete_count_from_classB.json` | complete point-branching census (exhaustive; 4 and 54 partners) |
| `classB_start.json` | the class-B 2-ovoid used as the second census start |
| `examples.py` → `examples.json` | explicit verification of an `(A,A,B)` and a `(B,B,B)` partition on the independent board code |

Reproduce (from this directory, any order, ≈ 6 s total):

```sh
python partition.py
python crosscheck.py
python enumerate_partners.py
python complete_count.py
python complete_count.py classB_start.json complete_count_from_classB.json
python examples.py
```

## 6. Caveats

* This is a finite computation for `q = 5`, not a re-proof of
  Bamberg–Law–Penttila (Combinatorica 29 (2009), Cor. 5.2) for general odd `q`.
  It confirms the `q = 5` instance and exhibits the partition explicitly.
* `S2` is *a* partner found by a complete search; the search is exhaustive (both
  branching schemes terminate with the same 4 solutions), so the census claims about
  the number of partners are complete statements, not sampling.
* The orbit conclusion rests on an exact integer invariant (common-neighbour
  multiset). Non-isomorphism is proven; isomorphism of `S1` and `S2` is not.
* Point indices are relative to the canonical sorted enumeration of `F_5^4`
  representatives; they match the stored `w35_ovoid.json`.
