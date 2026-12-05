# w37-thas-envelope-20261205

Two things live here: the table that motivates the attack, and the two pieces of
work that came out of it. The knowledge lives in
`research/knowledge/items/` (K1686); this directory is the primary source.

## The table that motivates it

Point side of the m-ovoid problem for `W(3,q)`, from
`../w37-dualside-census-20261205/output/census_q{3,5,7}.log`:

| q | feasible m | infeasible m |
|---|---|---|
| 3 | 0, 2, 4 | 1, 3 |
| 5 | 0, 2, 3, 4, 6 | 1, 5 |
| 7 | 0, 2, 4, 6, 8 (BLP Cor 5.2 for even m) | 1, 7 (Thas + complement) |

The infeasible set is `{1, q}` in both decided cases, and `q+1-1 = q` means the
two entries are one statement: Thas's no-ovoid theorem. So at `q = 7` the pair
`m = 3, 5` is the first point-side case that Thas does not reach. That is Q9.1.

## quadrangle_ledger.py

Closes the quadrangle class. Builds all 2850 lines of `PG(3,7)` from point pairs
and splits them into the 400 isotropic and 2450 non-isotropic ones (asserted),
then measures the load of the real `q = 7` objects at `m = 4` and `m = 6`.

Two results:

- **No Pasch exists in any m-ovoid**, for every `m` and `q` (proof in the file
  docstring). So the Pasch count carries no information.
- Two moment identities for the non-isotropic line loads are forced and were
  verified against the objects that exist:

  ```
  sum_N |S cap N|      = |S| q^2
  sum_N C(|S cap N|,2) = C(|S|,2) - (q+1)(q^2+1) C(m,2)
  ```

  At `m = 4` the prediction is 9800 / 17500 and the measurement is 9800 / 17500;
  at `m = 6` it is 14700 / 38850 and the measurement agrees exactly.

Also records a correction: the natural guess "the common neighbours of a
non-collinear pair lie on the non-isotropic line through them, which meets
`W` in at most 2 points, hence `mu <= 2`" is false twice over. Every point of
`PG(3,q)` is isotropic for an alternating form, so no quadratic structure bounds
a non-isotropic line; and the common neighbours lie on the perpendicular line
`(ps)^perp`, not on `ps`. Measured `mu` reaches 6 at `m = 4` and 8 at `m = 6`.

Consequence: `m = 3` gives mean load exactly 3, second moment 9975 and variance
2.142857, all consistent. The quadrangle class excludes nothing.

## long_m3.py

Long, symmetry-broken exact-3 run. The breaks are lossless: `PSp(4,7)` is
transitive on the 400 points so some translate of any 3-ovoid contains the fixed
point `p0`; and the subgroup fixing `p0` and a fixed isotropic line `L` through
it acts on `L` fixing `p0` as a group of order 7, transitive on the 7 remaining
points, so one of the two other `S`-points on `L` can be placed at a fixed `q0`.
`break1_control` repeats the run with only the first break, so the second claim
is testable rather than assumed.

Measured so far: `break2_plain` at a 1500 s limit returns `status = limit` with
no incumbent. That is neither existence nor infeasibility; it is a null result
and is recorded as one.

## Re-running

Plain `python` is required: the locked `uv` environment has no numpy.

```sh
python research/experiments/w37-thas-envelope-20261205/quadrangle_ledger.py
python research/experiments/w37-thas-envelope-20261205/long_m3.py 1500
```
