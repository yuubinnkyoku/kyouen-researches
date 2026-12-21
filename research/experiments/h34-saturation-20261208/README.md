# H(3,4): the complete maximal-cap spectrum of a Hermitian quadrangle

Rounds 50-54 built the extremal theory of saturated (maximal) partial ovoids on
the symplectic board `W(3,q)` and its dual `Q(4,q)`.  Both have order `(q,q)`,
so nothing measured there separates statements about generalized quadrangles
from statements about symplectic ones.  This experiment crosses to the other
classical rank-2 family, the Hermitian surface `H(3,q^2)`, of order `(q^2,q)`,
and settles its spectrum completely at `q = 2` (45 points, 27 lines).

## Result

Maximal caps, both sides of the same quadrangle, exhaustive:

| board | order | vertices | maximal sizes (`size: count`) |
|---|---|---:|---|
| `H(3,4)` points | (4,2) | 45 | **5: 216, 7: 4320, 9: 200** |
| `GQ(2,4)` points = maximal partial spreads of `H(3,4)` | (2,4) | 27 | **5: 216, 6: 72** |

Forbidden on the point side: `6, 8` and everything above 9.  Every stratum has
a **single** neighbourhood profile, so no stratum splits by profile:

| size | `n_1, n_2, n_3` | forced? |
|---:|---|---|
| 5 | `30, 0, 10` | yes, `k = s+1` (Theorem D) |
| 7 | `9, 12, 17` | no |
| 9 | `0, 0, 36` | yes, `k = st+1` (each outside point sees `t+1`) |

The 200 ovoids split `40 + 160`: the 40 are exactly the sections of `H(3,4)`
by the 40 Hermitian planes (planes whose section is a unital, size 9; the other
45 planes cut 13 points), and the remaining 160 span all of `PG(3,4)`.  There
are **0 spreads**, so `H(3,4)` has no spread although it has ovoids.

## Calibration

Nothing here is self-certified.

* The dual side `{5: 216, 6: 72}` is published: arXiv:2211.16580 Sec. 4.1
  reports exactly 216 maximal skew sets of size 5 and 72 of size 6 for `q = 2`.
  It is reproduced here through an independent construction.
* The ovoid count 200 and the `40/160` split are published (Brouwer-Wilbrink;
  quoted in Saniga, arXiv:1001.0659, as plane ovoids and tripods).
* The doily `GQ(2,2)` is recomputed as `K(6,2)` and gives `{3: 20, 5: 6}`,
  matching `K1462` — an item written against a different code base.
* `K1517`'s independent table is reproduced: 45 points / 27 lines at `q = 2`,
  280 / 112 at `q = 3`, and its perp-union value `2st+s+1` (21 and 64).
* Every enumerated cap is re-checked for maximality, the cap property, the
  three moment identities, and the defect identity `(t+1)Q(k)`, on all 5,050
  caps across the three boards.
* The census is re-derived by an unpruned `all_caps` + maximality filter and
  must agree exactly (`test_h34.IndependentEnumeration`).
* Two runs are byte-identical; `output/h34.json` is pinned below.

## The theorem this measurement sits inside

Three moment identities hold for a maximal cap `C` of any `GQ(s,t)`
(`i` = number of members of `C` a point outside `C` sees, so `i <= t+1`):

```
sum n_i = v - k        sum i n_i = k s (t+1)        sum C(i,2) n_i = (t+1) C(k,2)
```

The weight `(i-1)(i-t-1) <= 0` is a combination of them:

```
sum (i-1)(i-t-1) n_i = 2*sum C(i,2)n_i - (t+1)*sum i n_i + (t+1)*sum n_i
                     = (t+1) (k-(s+1)) (k-(st+1))  <=  0,
```

so `s+1 <= |C| <= st+1`, one quadratic with roots exactly `s+1` and `st+1`.
At either end the weight vanishes, forcing all mass onto `i = 1` and `i = t+1`;
the other two moments then force `n_{t+1} = s(s+1)/t` at `k = s+1` and
`n_{t+1} = v-k` (the ovoid profile) at `k = st+1`.  For `W(3,q)` this
specialises to `q+1 <= |C| <= q^2+1`, i.e. `K1831`'s floor; for `H(3,q^2)` to
`q^2+1 <= |C| <= q^3+1`.

`moment_floor` in the driver asks, for each `k`, whether the moment system has a
non-negative integer solution.  It is infeasible for every `k <= q^2` and
feasible at `k = q^2+1` with exactly the profile above, for `q = 2, 3, 4`:

| `q` | `v` | first feasible `k` | profile at `k = s+1` |
|---:|---:|---:|---|
| 2 | 45 | 5 | `30, 0, 10` |
| 3 | 280 | 10 | `240, 0, 0, 30` |
| 4 | 1105 | 17 | `1020, 0, 0, 0, 68` |

## What is not settled

* `q = 3` (`H(3,9)`, 280 points): Theorem D proves `10 <= k <= 28`; the minimum
  is **undecided**.  An exact decision at `k = 10, 11, 12` exceeded a 400,000
  node budget (8-25 s each), and greedy/repair local search bottoms out at 20,
  which is a heuristic upper bound only.  Do not read 20 as the minimum.
* The middle stratum `7 = q^2+q+1` is not explained geometrically here; only
  its size, count and profile are measured.
* The orbit decomposition of the 4,320 is not computed.
* No claim is made about `q >= 4`.  At `q = 2` the three published general
  bounds (minimum `s+1`, largest non-ovoid `q^3+1-q`, ovoid size `q^3+1`)
  happen to coincide with `5, 7, 9`, which is why this census is complete by
  literature plus counts; at `q >= 3` they do not coincide and a census would
  have to settle the gap itself.

## Files

| file | role |
|---|---|
| `herm.py` | `H(3,q^2)` and its dual over a real `GF(q^2)`: points, lines, adjacency, SRG parameters, GQ axioms |
| `gfext.py` | `GF(p^m)` tables, copied from `w3q-saturation-q4-20261208` |
| `sat.py` | bitset maximal-cap search, copied from `w3q-saturation-q4-20261208` with the symplectic-only constructors removed |
| `run.py` | the driver: censuses, plane sections, ovoid structure, spread count, moment floor, doily |
| `test_h34.py` | 15 tests: geometry, unpruned cross-check, literature values, defect algebra |
| `output/h34.json` | the pinned output |

## Manifest

```
284a3bcde324b74dc7e96b09851ef45174acea5a4c4b9652d0f738ecf40fff16  herm.py
baec43f84360654af424462bf6f2cf358a85138566e8b6a7d73bea58d2f5294d  gfext.py
3776cf8c33fe2062149029a8718a1864704853aef0fb75f3af84df95451fd581  sat.py
9a3360ce2228bda99f881f22f66f731e87aa0056ea286ffdd609888f4520dbfa  run.py
eba70e3add9d66d818d54e5e19dab2518a925352fdfb5c04703281493e62a352  test_h34.py
e46a45ed785dfb0b8e07c42bac4d39907f6d26cf66965df9fb8fcf4f6fdb0c2a  output/h34.json
```

`herm.py` records one irreducible polynomial per field: `x^2+x+1` over `GF(2)`
for `q = 2`, `x^2+1` over `GF(3)` for `q = 3`, `x^4+x+1` over `GF(2)` for
`q = 4`.  `field_for` asserts the tables are a field, so a wrong polynomial
fails loudly instead of returning a ring.

## Reproduce

```sh
cd research/experiments/h34-saturation-20261208
uv run --locked python herm.py          # geometry self-test at q = 2, 3
uv run --locked python run.py           # writes output/h34.json
uv run --locked python -m unittest test_h34 -v
```
