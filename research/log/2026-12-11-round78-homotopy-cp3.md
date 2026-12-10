# Round 78: the maximum-cap complex is a CP³ up to homotopy

## Where this started

Rounds 61–77 built a list of invariants of `M(W(3,3))`: `χ = 4`, the mod 2 ring
`F_2[a]/(a⁴)`, `π₁ = 1`, `ι = −1`, and finally that it is a closed topological
6-manifold. Every one of those agreed with `CP³`, and K2033 had explicitly
written down the caveat that agreement of Betti numbers and the ring does not
determine the homotopy type. The invariant that was missing was not another
cohomology group; it was **torsion**, which no `F_p` rank can see.

The move this round is not computational. K2067 had already built the
classifying map of the primitive generator of `H²(M;Z)` and computed its
degree, `−1`. A degree-one map between closed oriented n-manifolds has a
transfer, so it induces a **split surjection** on integral homology. A split
surjection between abstractly isomorphic groups is an isomorphism. So the
homotopy type was one torsion group away from being determined: `H_*(M;Z)`
being free in the right degrees would make the map a homology isomorphism, and
`π₁ = 1` would make it a homotopy equivalence by Whitehead.

So the round is: diagonalise `M` itself, not just its links.

## The computation

Round 66's acyclic matching and Schur-signed Morse differential, round 77's
Smith normal form. `M(W(3,3))`: 39,964 faces, 1,132 critical cells, largest
block 396 × 205, five SNFs, **no invariant factor above 1**, 51 s total.
`H_*(M;Z) = Z` in degrees 0, 2, 4, 6 and 0 elsewhere. Six complexes (doily,
GQ(2,4), W(3,3) at both Δ and M) are all torsion-free; `Δ(W(3,3))` has
`H₃ = Z^89`, `H₄ = Z`, `H₆ = Z` and is not a `CP³`.

The independence check that matters: a second acyclic matching
(`augment_budget=0`, `rng_seed=11`) gives a different critical vector,
`[1,0,50,236,467,432,154]` instead of `[1,0,48,205,396,359,123]`, and the same
groups. The driver fails if the two matchings coincide, so the check cannot go
vacuous. The SNF is deterministic; what this tests is that the compression does
not move the homology.

## The result

`M(W(3,3)) ≃ CP³`. Consequences: the integral ring is `Z[ι]/(ι⁴)`, so round
67's mod 2 ring gets its integral lift for free; `π₂ = Z` and `π_i = 0` for
`3 ≤ i ≤ 6`; `w(TM) = 1` by Wu's formula, so all Stiefel–Whitney numbers vanish
and the spin structure is unique.

What is **not** claimed: homeomorphism or diffeomorphism with `CP³`. A homotopy
equivalence does not upgrade for free; in dimension 6 that is a surgery
question about the structure set of `CP³`, and it is left open. Nor is the
triangulation claimed PL: the 540 four-dimensional links are integral homology
spheres, but whether they are PL standard is the four-dimensional PL Poincaré
problem.

## Failed or abandoned

* A perfect discrete Morse matching was the previous round's failed idea;
  this round did not retry it. The quota obstruction is recorded in K2091.
* `H(3,4)` was not diagonalised: its blocks are 5,310 × 2,334 and round 66
  needed 46 s for a rank alone. Its free ranks already differ from `CP³`'s and
  torsion cannot change a rank, so nothing is lost for the comparison.

## A defect found in round 77's own control battery

Round 77's `test_torus` was 14 triangles with one facet duplicated and one edge
in four triangles — not a closed surface — and its expected homology had been
read off the run rather than derived, so it certified nothing. Replaced by the
3 × 3 grid torus (9 vertices, 27 edges, 18 triangles, every edge in exactly
two) with `H_* = Z, Z², Z`, and `test_cp3.py` now pins the old fixture as
not-a-surface so it cannot return under that name. This is the second time a
control has been the weak point rather than the computation; the lesson is that
a fixture's expected value must be derived before it is recorded.

## Environment note

Importing the round-66 module chain leaves `h34-saturation-20261208` on
`sys.path` (via `cap-exchange-rigidity-20261209/exchange.py`), so a plain
`import run` inside an experiment directory can resolve to another round's
driver. This round's tests load `run.py` by path under a unique module name.

## Open

* Is the homotopy equivalence smoothable / PL? That is the structure-set and
  Kirby–Siebenmann question, not touched here.
* The links of dimension 4: are they PL standard? Equivalent to a case of the
  four-dimensional PL Poincaré conjecture.
* The other boards at `q = 5` and `q = 7` are untouched by this round; so is
  `W(3,4)` and `H(3,9)`.

## Audit of round 76, and the corrections

A time-boxed adversarial audit of K2079/K2080 (round 76) returned twelve
findings. Six were major and all six are now fixed:

* **K2080's title was false.** It said "all 37,084 links are spheres in
  dimension at most 4"; 40 of them are dimension 5 and were a conditional
  verdict. The title and claim 1 now say 37,044 links for `dim σ ≥ 1` and name
  the 40 vertex links as the exception.
* **The census sentence counted the wrong set.** It quoted the 37,084 breakdown
  (including `smale_dim5: 40`) as evidence for a claim about 37,044 links, and
  counted the 40 as "no failures" although their sphere status was then open.
  Corrected.
* **`certify_sphere` returned `sphere=True` for dimension 5.** Smale also needs
  `H₂(L;Z) = 0`, which round 76 did not have. It now returns `sphere=None`,
  `conditional=True`, and the artifact carries `link_census.conditional` with
  the 40 faces. Proven verdicts are unchanged; the SHA pin moved from
  `008d2199…` to `7ea6810c…` in both items and the test.
* **K2079 called the 27-vertex link a sphere.** True now (K2090), unsupported
  then. The text marks the conditionality and names K2090.
* **`join_exact` is tautological at rank 1**, which is exactly where it was
  quoted (both `M` and `Δ` have one factor). The text now says so and points at
  the informative datum, the minimal-non-face counts 330 and 240. The misnamed
  `test_join_check_rejects_a_false_split` is renamed and documents the
  tautology instead.
* **The five join-prime types rest on representatives.** The classes hold up to
  8,640 and 6,480 members, and the `4/8` class shares its f-vector `(8,18,12)`
  with `ΣC₆`, which has join rank 2 — so one suspension among the 6,480 would
  break that table row. The title and aliases now say "representatives", and
  the limitation is stated as being *inside* the claim, not outside it.

Also fixed: the alias asserting an unproven "iff"; the missing supersession
link from K2080 to K2090; the test count (27); the undefined type label; the
`Δ` vs `M` face-count convention; and the "two spheres sharing one vertex"
fixture, which was two triangles and failed purity rather than the vertex
connectivity it was named for. Added controls that actually reach the
`freedman_dim4` and `smale_dim5` verdicts (`∂Δ⁵` and `∂Δ⁶`), and the negative
controls now assert *which* branch they reach.

Left open, stated rather than papered over: the per-link join rank for all
37,084 links (the link construction is `O(|faces|)` per call, so this needs an
indexed link builder first), and controls for the `homology_fails`,
`pi1_fails` and `link_fails` branches. The `not_orientable` branch is not
reachable from small fixtures at all, and the test now records why.
