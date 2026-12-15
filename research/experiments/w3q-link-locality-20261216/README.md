# w3q-link-locality-20261216

Round 110.  Rounds 88 and 101--109 built an equivariant machine around a finite group `H`
acting on the cap complex: `C_H`, `C^H`, `D = ker t`, `L`, `Q`, and the character twist of
them all.  Every one of those is a *global* object — it needs the dense differential and a
Smith normal form on the whole complex.  This round asks the orthogonal question, what the
complex looks like **near a face**, and that turns out to be both cheap and independent of
`H`.

## The structure: `Delta` is a clique complex

On a generalised quadrangle two points are either collinear or not, so a point set is a cap
exactly when no two of its members are collinear.  Let `G` be the graph on the points that
joins `u` to `w` when `u != w` and they are **not** collinear.  Then a cap is exactly a
clique of `G`, so

```
Delta  =  the clique complex (the flag complex) of G,
```

a complex determined by its 1-skeleton.  Verified face-for-face against the independently
enumerated cap lists on all four boards: 191, 2,763, 40,054 and 102,125 faces agree
exactly.  The corpus has never recorded this; `flag complex`, `clique complex` and
`Gorenstein` have zero occurrences in `research/knowledge/items/`, and the two items that do
compute links (`K2033`, `K2034`) mention neither `clique` nor `flag`.

Three consequences are used below.

1. **Links are cap complexes.**  `lk_Delta(sigma) = {tau : sigma u tau in Delta}` is the
   clique complex of the graph induced on the common non-neighbours of `sigma`, so a link is
   again a cap complex — of a smaller and in general unrelated graph, not of a quadrangle.
   This is what makes the link computable: one clique enumeration on an induced subgraph, no
   Smith form on the ambient complex.

2. **Links of links are links**, exactly: `lk_{lk_Delta(sigma)}(v) = lk_Delta(sigma u {v})`.
   This is a set identity, and it holds for *any* simplicial complex — the flag hypothesis is
   not needed for it.  It is checked on real boards against the independent
   `generated_complex` path, not just asserted.

3. **The manifold criterion.**  `X` is a `Z`-homology `d`-manifold iff `dim X = d` and
   `H~_i(lk_X sigma) = 0` for `i < d-1-|sigma|` and `= Z` for `i = d-1-|sigma|`, for every
   **nonempty** `sigma` — the empty face is excluded, since including it would force `X` to
   be a sphere and would fail on the torus.  Combined with 2, this gives: `X` is a
   `Z`-homology `d`-manifold iff every **vertex** link is a `Z`-homology `(d-1)`-sphere.  The
   proof is two lines — for `sigma = {v} u tau`, `lk_X(sigma) = lk_{lk_X(v)}(tau)`, and a
   `(d-1)`-homology sphere's nonempty links are the spheres the definition asks for.

   This proposition is **definition-unwinding plus one identity, not a new theorem**, and it
   is recorded as such.  Its value is that it makes the local test a one-orbit computation
   instead of a face-by-face one.

4. **`M` is not flag.**  `M` is the span of the maximum caps, so
   `lk_M(sigma) = {m minus sigma : m a maximum cap containing sigma}` — residual complexes of
   a hypergraph, not cliques of a graph.  The vertex-link reduction therefore does **not**
   apply to `M`, and `M`'s manifoldness has to be measured orbit by orbit.  That asymmetry is
   the computational content of the round.

## What the census says

One representative per `H`-orbit of faces, the link built explicitly, collapsed by elementary
collapses, and read by exact Smith normal form when the core is at most 1,000 faces;
otherwise by exact mod 2 Betti numbers.  The two verdicts are counted separately everywhere,
because they are not equally strong: a mod 2 Betti number differing from a sphere's *proves*
the link is not a sphere, while agreement does not prove that it is.

| board | `alpha` | `Delta` orbits (defect) | `M` orbits (defect) | faces with a sphere link | `\|M\|` |
|:--|--:|--:|--:|--:|--:|
| doily (15 points) | 5 | 6 (5) | 5 (4) | 6 | 171 |
| `GQ(2,4)` (27 lines) | 6 | 7 (6) | 6 (5) | 72 | 2,547 |
| `W(3,3)` (40 points) | 7 | 12 (4) | 11 (**0**) | 39,024 | 39,964 |
| `H(3,4)` (45 points) | 9 | 29 (27) | 23 (21) | 200 | 71,885 |

Three statements survive the table.

**(a) `Delta` is a `Z`-homology manifold for no board.**  On every one of the four the vertex
orbit already fails, with explicit homology: the doily's `lk_Delta(v)` is a wedge of three
circles (`H~_1 = Z^3`, 8 vertices, 34 faces), `GQ(2,4)`'s has `H~_3 = Z^9`, and the two large
boards fail in several degrees at once.

**(b) `M` is a `Z`-homology manifold for exactly one board, `W(3,3)`.**  There all 11 face
orbits have sphere links — 10 of them by exact Smith form (`H~_4 = Z` on the edge orbit,
`H~_3 = Z` on the two triangle orbits, `H~_2 = Z`, `H~_1 = Z`, `H~_0 = Z`, empty on the
facets), and the vertex orbit by mod 2 only.  For the other three boards `M` is *decidedly
not* a manifold, and exactly: `lk_M(v)` of `GQ(2,4)` is `H~_2 = Z^31`, `lk_M(edge)` of
`H(3,4)` is `H~_1 = Z^9`, `lk_M(v)` of the doily is two points where a 3-sphere is required.
`K2034` could only use the necessary Betti condition `beta_d = 1, beta_i = beta_{d-i}` for
these boards; this is the first link-level verdict, and it is negative for all three.

**(c) The sphere-link locus is strictly inside the maximum cap span.**  Every face of `Delta`
whose `Delta`-link is a `Z`-homology sphere lies in a maximum cap — 6, 72, 39,024 and 200
faces respectively, with zero outside `M` on all four boards — but the converse fails badly,
so `R != M`.  The inclusion is not a theorem here: it is measured on four boards, and the
mechanism is only visible locally.

## The 90 trapped four-caps, again

`K2034` established that `Delta(W(3,3))` fails the manifold condition on exactly 1,030 faces,
the closure of the 90 maximal 4-caps, with mod 2 Betti vectors.  This round **reproduces
that** — same 1,030, same four failure sizes 40/540/360/90, same `f`-vector difference
945 vs 936 — which is a gate, not a result, and it is credited as such.  The increment is
integral: the 540 edges have `H = (Z, Z, 0, 0, Z)` exactly, so their link is integrally
`S^4 vv S^1` and not merely so modulo 2; the 360 triangles have `H_0 = Z^2` with exactly one
component carrying `H_3 = Z`; and the 40 vertex links remain mod 2, which is the one place
`K2033`'s mod 2 statement is not improved.

## Against myself

* The round's own brief said "the doily — the `GQ(2,4)` with 15 points".  Fifteen points is
  `GQ(2,2)`; `GQ(2,4)` has 27.  `muse-ember-1.1-free` caught this, and the number it was
  asked to check came out right anyway.
* `deepseek-v4.1-flash-free` reproduced the vertex-link control independently — 34 faces,
  `f = (1,8,16,8,2)`, `H~_1 = 3`, agreeing modulo 2, 3, 5, 7, 11 and 13 — but also reported
  that the doily's 30 four-faces have sphere links.  That is **wrong**, and the disagreement
  is decided by direct counting: every doily 4-face has exactly one extension to a 5-cap, so
  its link is a single point, and a point has vanishing reduced homology and is not `S^0`.
  The model used an unreduced convention; its `M` face count is 172 against the correct 171
  for the same reason.
* The first run of the driver classified every link by dimension alone, because the expected
  sphere dimension was written `alpha - 1 - k` where `k` is the level index and the level
  `k` holds faces of size `k + 1`.  The corrected value is `alpha - 2 - k`.  The symptom was
  visible — `exact 0` for every board — and the run was not believed.
* Timing a single link exposed a worse bug: `link_delta` takes a face **mask**, and the probe
  passed a vertex **index**, so vertex `0` became the empty face and `lk(0)` returned the
  whole complex.  `census` passes masks and was never affected, but the probe's first numbers
  were nonsense.  There is now a regression test that the link of a vertex is built on exactly
  its non-neighbours, and that `lk(empty) = Delta`.
* The mutation check found one mutation that is **not** a mutation: dropping the empty clique
  changes nothing, because `group_by_size` normalises the empty face away.  It was replaced by
  dropping the smallest vertex.
* The mutation check then found a real hole: `collapse` could be gutted to return `[]` with
  all 24 tests still green, because every census test reads the committed JSON instead of
  recomputing.  A test that the collapsed core has the same homology as the link, and is
  strictly smaller, was added; `collapse_deletes_everything` now fails it.  All seven
  remaining mutations are driven.

## Limits

* The `W(3,3)` vertex links (4,959 and 4,950 faces of dimension 5) are mod 2 only.  So `M`'s
  vertex orbit is an `F_2`-homology 5-sphere and its `Z`-homology is **not** pinned: odd
  torsion is not excluded, and `chi~ = -1` cannot exclude it because torsion does not enter
  the Euler characteristic.  `M(W(3,3))` is therefore a **mod 2** homology manifold in the
  strict sense, and a `Z`-homology manifold on 10 of its 11 orbits.
* The exact Smith limit is 1,000 faces per collapsed core.  Every link above it is marked
  `method: mod2` in `output/links.json`; the counts are in each board's `summary`.
* The `R` vs `M` inclusion is a measurement on four boards, not a proof, and no mechanism is
  offered for why a sphere-link face must lie in a maximum cap.
* `W(3,4)` is untouched.  Its cap complex is 2.49M faces, but its vertex links would be
  cheap, and nothing here rules that out; it was out of this round's budget.
* Torsion above the prime 2 is not probed anywhere.  Links whose exact homology was computed
  are torsion-free by inspection; links read mod 2 say nothing about `p >= 3`.
