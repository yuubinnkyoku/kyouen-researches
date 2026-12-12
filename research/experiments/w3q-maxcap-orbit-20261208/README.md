# Maximum partial ovoids of `W(3,q)`: exact counts and orbits

Round 50 determined *how large* the largest cap of `W(3,q)` is
(`mu = 5, 7, 18` for `q = 2, 3, 5`). This experiment asks a different question:
**what shape are they, and how many are there?** It enumerates every maximum cap
exactly and splits them into orbits under the full group that acts on the points.

The motivation is that "the maximum size is 18" leaves the extremal object
unidentified. Two extremal families that look identical at the level of size can
be completely different objects: one may be a single rigid orbit, the other may
scatter into thousands of inequivalent solutions. Size alone cannot tell which.

## Results

| `q` | maximum size `mu(q)` | all maximum caps | orbits under `G` | stabiliser |
|---:|---:|---:|---:|---:|
| 3 | 7 | **2880** | **1** | 18 |
| 5 | 18 | see `output/maxcap_q5.json` | see same | see same |

At `q = 3` the extremal partial ovoid of `W(3,3)` is therefore **unique up to
symmetry**: the group `G = GSp(4,3)/F_3^*` of order 51,840 acts transitively on
the 2880 maximum caps. Every maximum cap is a relabeling of every other; there is
no second, inequivalent extremal configuration.

## Method

A cap is a point set with no two members collinear, i.e. an independent set of the
**collinearity graph**. That graph is sparse (`q(q+1)`-regular, degree 12 at
`q=3`), which is what makes the colour bound useful. The same problem phrased on
the dense non-orthogonality graph has a vacuous bound, which is why the search is
run on collinearity.

The enumeration is the colour-ordered branch and bound ("Tomita") run to
exhaustion for a fixed target size `K` instead of stopping at the first maximum:

* classes are built by colouring the **complement** of the collinearity graph, so
  each class is a set of pairwise *collinear* points -- a subset of a line -- and
  an independent set meets each class at most once, hence `#classes >= alpha`.
  Colouring the graph itself instead makes a class an independent set and the
  count bounds nothing. **This was a real bug here**: it made the search return
  6508 caps of size 4 at `q=3` where the true count is 9450, and it is invisible
  because the program still reports `complete`.
* vertices are tried in reverse colour order and each set is emitted only at its
  last vertex in that order, so nothing is listed twice.
* the whole enumeration runs on the caps through a single point `p0`: `G` is
  transitive on the 40 (resp. 156) points, so counting incidences gives
  `N = (#caps through p0) * v / K` exactly. This is an identity, not an estimate,
  and its integrality is checked.

Orbits are merged exactly. Two caps through `p0` are in the same `G`-orbit iff
some group element maps one to the other; that element need not fix `p0`, so the
orbits of `Stab(p0)` are finer than the `G`-orbits and must be merged. For
`x` in `S`, take `t_x` with `t_x(p0) = x`; then `t_x^-1(S)` contains `p0` and is
in the same `G`-orbit as `S`. Union-find over these identifies the `G`-orbits
exactly, and the direct closure method is used as a cross-check at `q = 3`.

## Verification

`python -m unittest test_capenum -v` -- 10 tests, all passing:

* point counts `(q+1)(q^2+1)` and degrees `q(q+1)` for `q = 2,3,5`;
* caps of size 4 and 5 at `q=3` against brute force over all `C(40,k)` subsets
  (9450 and 13824): a pruning bug would show up here as a mismatch;
* all 2880 maximum caps against an independent "extend by larger index" recursion
  with no bound at all;
* the colour count never falls below `alpha`;
* `schreier_sims_order` against `C3`, `C5`, `S5` where the answers are known;
* the generator set spans a group of order `q^4(q^2-1)(q^4-1)` -- `|Sp(4,q)|` --
  at both `q = 3` and `q = 5`, so it is *not* an assumed generating set. (The four
  transvections along a hyperbolic basis alone generate only order 288 at `q=3`;
  the four mixed vectors `e_i + e_j` are needed, and they give `PSp`, then one
  non-square similarity supplies the index-2 part.)
* transvections preserve collinearity.

## Reproduction

```
python capenum.py 3 5        # writes output/maxcap_q3.json, output/maxcap_q5.json
python -m unittest test_capenum -v
```

Outputs are deterministic (sorted keys, byte mode, LF only) so their sha256 is
pinnable.

## Scope

Prime `q` only, `q` up to 5. The `q=7` case has `v = 400` points and maximum size
33-43; enumerating its maximum caps is far beyond this, so nothing is claimed
there. `q = 2` is degenerate (`W(3,2)` is the doily and its ovoids are classical).
