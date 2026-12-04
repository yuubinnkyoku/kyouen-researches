# Size monoid of m-ovoids of W(3,q)

Verifies the structural claims of K1611 and rebuilds the BLP Corollary 5.2 partition
from scratch in the cases where that is cheap.

## What is checked

| Section | Check | Result |
|---|---|---|
| A | W(3,2) complete census, exhaustive DFS: m=1, m=2 | 6 and 6 (matches 1 + 6x + 6x² + x³) |
| A | W(3,3) m=1, exhaustive DFS | 0 (no ovoids, as Thas requires for odd q) |
| A | W(3,3) m=2 | exhibited, 20 points, verified |
| A | W(3,3) m=3 | 0, via the complement bijection to m=1 |
| B | BLP Cor 5.2 partition, rebuilt from scratch at q=3 | 2 parts x 20 points, covers all 40 |
| B | BLP Cor 5.2 partition, rebuilt from scratch at q=5 | 3 parts x 52 points, covers all 156 |
| B | W(3,7) stored 4-part partition (independent verification) | 4 x 100 points, each a 2-ovoid, disjoint, covers all 400 |
| B | W(3,7) all 15 non-empty unions of parts | every union of r parts is a 2r-ovoid, witnessed m = {2,4,6,8} |
| C | model vs every complete census (q = 2,3,4,5) | all four match exactly |

Geometry is rebuilt from coordinates in `semigroup.py` (symplectic form
`B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`, points are 1-dim subspaces, lines are totally
isotropic 2-spaces, canonical first-nonzero-equals-one labelling).  The q=7 point
labelling must agree with the stored partition file; the assertions on each part
being a 2-ovoid plus a partition fail loudly if it does not.

## Reproduction

```sh
cd research/experiments/w37-ovoid-size-semigroup-20261204
python -u semigroup.py
```

Runtime 5.7 s on the reference machine.  Output is written to `result.json`.

## Not attempted

- A full re-count of the 432 two-ovoids of W(3,3): the point-branching DFS does not
  finish in budget and the line-branching DFS also stalls.  The count itself is
  already established independently by K1599 with two implementations, so it is
  cited, not recomputed.  Existence at q=3 and the m=3 emptiness are both verified.
- Constructing a 3-ovoid of W(3,5) (78 points) by randomised DFS: exceeds budget.
  It is not needed: the containment claims are proofs, not computations, and the
  existence of the 605,800,000 three-ovoids is K1599's complete census.

## Files

- `semigroup.py` — verifier (from-scratch geometry, DFS, model table).
- `result.json` — raw output.
