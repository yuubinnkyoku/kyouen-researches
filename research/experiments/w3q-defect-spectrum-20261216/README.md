# Round 112: impurity and the defect spectrum of the cap complex

Round 111 closed the cap complex's combinatorial structure: `Delta` is the clique
complex of the non-collinearity graph, it is not flag inside `M`, and the defect
is exactly the set of maximal caps that are not maximum. Two things it left open
are closed here, and one it did not raise turns out to matter.

## What this round shows

**1. The `Delta` side of round 110 was decided by impurity, not by links.**
A closed `Z`-homology `d`-manifold is pure. If `sigma` is a maximal face of size
`s+1 < d+1` then `lk(sigma)` is empty, so all its reduced homology vanishes, while
the definition demands `H~_{d-s-1}(lk sigma) = Z` in the non-negative degree
`d-s-1`. `Delta` has a defect cap on every board, so `Delta` has two facet sizes,
so `Delta` is a homology manifold of no dimension. The link census round 110 spent
on the `Delta` side was unnecessary for that verdict. It remains necessary for `M`,
which is not flag and so does not admit the vertex-link reduction.

**2. The defect is an equivariantly homogeneous object with two identifications.**
Each defect size is a single orbit of the full collinearity group, with a constant
collinearity profile, on all four boards. Two of the four are identified:
the doily's 20 defect 3-caps are the triads `{ab, ac, bc}` and the points collinear
with all of one are the complementary triad; `W(3,3)`'s 90 defect 4-caps are
*exactly the 90 non-isotropic lines of `PG(3,3)`*, verified as a set equality
against a coordinate enumeration. `GQ(2,4)` and `H(3,4)` remain unidentified.

**3. The defect accounts for `Delta`'s excess homology.** `Delta = M union Y` as
face sets, with `Y` the defect complex, so Mayer--Vietoris applies, and in every
degree where both hypotheses hold,

    beta_k(Delta) = beta_{k-1}(M cap Y) - beta_{k-1}(M) - beta_{k-1}(Y).

Round 111's `beta_3(Delta) = 89` becomes `beta_2(M cap Y) - beta_2(M) = 90 - 1`.
Every applicable degree matches on all four boards.

**4. The smallest maximal cap is `max(s,t) + 1`** on all four boards. This is an
observation from four cases, not a theorem.

## How it is measured

`defect.py` builds, per board: the facets by containment (not by taking the top
level, which is wrong once the complex is impure), the defect, the defect orbits
under the board's full collinearity group, the profiles, `Y` and `M cap Y`, and
the Mayer--Vietoris table. Homology is exact integral Smith normal form on the
three small boards and `F_2` on all four; the two small complexes are checked for
torsion by comparing the integral free ranks with the `F_2` dimensions.

Gates, all independent of the thing they gate:

| gate | how |
|:--|:--|
| `alpha` | exact maximum independent set by branch and bound with a greedy-colouring bound. The cap enumeration is cut off at `alpha`, so checking against it would be circular. 5, 6, 7, 9 match. |
| the impurity check is not vacuous | the same function must return `contradiction = false` at a top-dimensional facet, where the required degree is `-1`. |
| facet sizes | a one-vertex extension test, not the last level. Four mutation-driven tests. |
| orbit bookkeeping | orbit length x stabiliser = `|G|` on every orbit. |
| profile is constant on an orbit | recomputed per orbit member. |
| `W(3,3)` identification | the 90 caps compared as sets against the non-isotropic lines rebuilt from `GF(3)` coordinates, not against a count. |
| Mayer--Vietoris | the `W(3,3)` value 89 is round 111's independent computation; the identity is also made to fail on a deliberately wrong `Delta` so that agreement means something. |

## Two corrections caught by the audits

* The round first claimed the `W(3,3)` defect caps *span a plane* and are 4-arcs.
  Both opencode models independently rejected this: `perp` has 4 points, so
  `P((span C)^perp)` has 4 points, so `dim span C = 2` -- a projective **line**.
  The identification as non-isotropic lines is the correct statement, and the
  coordinate enumeration confirms it as a set equality.
* The Mayer--Vietoris identity was first stated with the single hypothesis
  `H_{k-1}(Delta) = 0`. The driver's own table refuted that at `W(3,3)`, `k = 6`,
  where `H_6(M) = Z` maps isomorphically to `H_6(Delta)`; the `H_k(M) = H_k(Y) = 0`
  hypothesis was missing. It is now stated and reported per degree.

## Files

* `defect.py` -- the driver. Writes `output/defect-spectrum.json`.
* `test_defect.py` -- 38 tests. `DEFECT_MODULE` names the module so `mutate.py` can
  re-run the suite against a gutted copy.
* `mutate.py` -- 15 mutations, each of which must fail at least one test.
  `DEFECT_BOARDS` narrows the sweep to `doily|W(3,3)` so each mutant costs about
  half a minute; the artifact is always built from all four boards.
* `brief.md` -- the five claims and measured values sent verbatim to both models.
* `output/audit-deepseek.log`, `output/audit-muse.log` -- the two audits.

## Limits

* `H(3,4)`'s `Y` has 68,445 faces; its integral Smith normal form is out of budget,
  and its `beta_4(Delta) = 387` has no applicable Mayer--Vietoris degree, so the
  excess there is unexplained.
* The geometry of the `GQ(2,4)` and `H(3,4)` defects is open.
* `minimal maximal cap = max(s,t) + 1` is four examples. `W(3,4)` (`alpha = 17`,
  2.49M faces) is out of budget.
* "A thick `GQ(s,t)` is never well-covered" holds on four boards; no general proof
  or reference is confirmed. `s = 1` is `K_{t+1,t+1}`, which *is* well-covered, so
  thickness is essential. An audit reports a thesis (Bese, "The well-covered
  dimension of the adjacency graph of generalized quadrangles") proving it under an
  extra regularity hypothesis; neither the thesis nor the hypothesis was read here.
