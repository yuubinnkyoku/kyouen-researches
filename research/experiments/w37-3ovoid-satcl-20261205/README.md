# w37-3ovoid-satcl-20261205

Cardinality-constraint SAT (pysat: CaDiCaL195, Glucose4) for both sides of the
m-ovoid problem, using the polarity rows of `w37-3ovoid-plane-20261205`.

Knowledge item: `K2903`.

Requires `python -m pip install python-sat` (python-sat 1.9.dev27 was used).

## Encodings

Point side (`q91_cnf.py`, variables = 400 points, `x_p`):

* (L) every isotropic line: exactly `m` of its `q+1` points — totalizer.
* (P) every point `p`: `sum_{x in p^perp} x_x = (q+1)m - q*x_p`, imposed as two
  guarded cardinality rows on the 56 points of `p^perp - {p}`
  (`x_p -> sum = 16`, `~x_p -> sum = 24` at `q=7, m=3`).
* (PP) every pole pair `(M, M^perp)`: `|S∩M| + |S∩M^perp| = 2m` (redundant).
* (SB) `x_0 = 1` (lossless: PSp(4,q) is transitive on points).

Line side (`dual_cnf.py`, variables = 400 isotropic lines, `y_L`): for every
point `p`, exactly `m` of the `q+1` lines through `p` (`A^T y = m·1`), plus
`y_0 = 1` (transitive on lines).  This is `m`-ovoids of `Q(4,q)`.

## Calibration (all known answers reproduced)

| side | q,m | answer | solver | time | conflicts | solution |
|---|---|---|---|---|---|---|
| point | 3,3 | UNSAT | cadical195 | 0.44 s | 47 | — |
| point | 3,2 | SAT | cadical195 | 0.27 s | 4 | 20 pts |
| point | 5,3 | SAT | cadical195 | 1.93 s | 153 | 78 pts (verify.py a–e pass) |
| point | 7,4 | SAT | glucose4 (L+PP) | 2.97 s | 216 | 200 pts (verify.py a–e pass) |
| point | 7,2 | SAT | glucose4 (L+PP) | 85.17 s | 9488 | 100 pts |
| line | 3,3 | SAT | cadical195 | 0.01 s | 0 | 30 lines (= spread complement) |
| line | 5,2 | SAT | cadical195 | 0.04 s | 10 | 52 lines |
| line | 7,1 | SAT | cadical195 | 0.09 s | 0 | 50 lines (= spread) |
| **line** | **7,2** | **SAT (new)** | cadical195 | **18.56 s** | 73202 | **100 lines** |

The line-side row `(7,2)` was recorded as a time limit in
`w37-dualside-census-20261205/output/census_q7.json` (K1663).  All 400 points
lie on exactly 2 of the 100 lines (recomputed from the model).  The
intersection graph of the 100 lines is 8-regular (each line meets 8 others of
the cover) and **not bipartite**, so the cover does not split into two disjoint
spreads — consistent with spreads of W(3,q) pairwise intersecting for prime q.

## What did not work

* The totalizer encoding of the 57-variable plane rows is large and weak in
  CDCL: at q=7 the CNF has 544,400 variables and 3,032,801 clauses, and
  Glucose4 did not decide the **known** (7,4) instance in 140 s (~15k conflicts)
  while the MILP (K1680) solves it in 1.39 s / 1 node.  The LP relaxation of
  the same rows is far stronger than their cardinality encoding.
* Point side `(7,3)`: no answer in 900 s with Glucose4 on (L)+(PP) (126,680
  conflicts in the last logged window) nor with CaDiCaL195 on (L) alone.
* Line side `(7,3)`: CaDiCaL195 on the 42,401-clause dual CNF: no answer in
  900 s.

pysat's `interrupt()` did not stop CaDiCaL or Glucose in this build, so limits
are enforced with the shell `timeout`; a monitor thread prints live stats for
Glucose.

## Re-running

```sh
python dual_cnf.py --q 7 --m 2 --out output/dual_q7_m2.json
python q91_cnf.py --q 7 --m 4 --no-planes --polar --solver glucose4
python q91_cnf.py --q 5 --m 3 --solver cadical195
```
