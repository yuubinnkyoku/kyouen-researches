# Fourth-moment plane-intersection sieve for m-ovoids of W(3,q)

Date: 2026-12-01.  Independent run, directory
`research/experiments/m-ovoid-moment-sieve-20261201/independent_moment4/`.
No git command was run; no existing file was changed; all new files live in this directory.

Artifacts: `run_moment4.py` (exact computation, `fractions.Fraction` / `math.comb`),
`run.log` (stdout), `result.json` (per-`(q,m)` records + `flags`).

## 1. Setup

`W(3,q)` is the rank-2 symplectic polar space in `PG(3,q)`.  Its point set is **all** of
`PG(3,q)`; its lines are the totally isotropic (Lagrangian) `PG`-lines.  Hence

```
#points = #lines = #planes = Pi = (q^2+1)(q+1) = (q^4-1)/(q-1),
#lines through a point    = q+1,
#planes through a point   = q^2+q+1,
#planes through a PG-line = q+1.
```

A plane `H` of `PG(3,q)` is the polar `P^perp` of a unique point `P`, and `H` is partitioned
by the `q+1` lines of `W(3,q)` through `P`.  For an m-ovoid `S` (every line of `W(3,q)`
meets `S` in exactly `m` points, so `|S| = m(q^2+1)`):

| case | size of `S ∩ H` | number of such planes |
|---|---|---|
| `P ∈ S` | `k1 = 1 + (q+1)(m-1)` | `a = |S| = m(q^2+1)` |
| `P ∉ S` | `k2 = m(q+1)` | `Pi - a = (q+1-m)(q^2+1)` |

(For `P ∈ S` the `q+1` lines through `P` each contain `P` plus `m-1` further points, and they
partition `H`.  For `P ∉ S` each of them contains `m` points of `S`, none equal to `P`.)

Define the moments

```
M_j = a*C(k1,j) + (Pi-a)*C(k2,j) = sum over planes H of C(|S ∩ H|, j).
```

Double counting pairs `(H, T)` with `T` a `j`-subset of `S` and `T ⊂ H` gives the other side.

For `m = q+1` (the whole point set) one has `Pi - a = 0`, so the `k2` term carries weight 0
(and indeed then `k2 = (q+1)^2 > q^2+q+1`; it is unused).

## 2. `j = 1, 2` — identities, no information

* `j = 1`: every point lies on `q^2+q+1` planes, so `M_1 = |S|(q^2+q+1)`.
* `j = 2`: every pair of points spans a line lying on `q+1` planes, so `M_2 = C(|S|,2)(q+1)`.

Both were verified exactly for `q ∈ {3,5,7,9,11}`, `m = 1..q+1`: **40/40 pass**.  Both hold
for *any* point set, so they impose no restriction on `(q,m)`.

## 3. `j = 3` — the collinear-triple count `t3`

Three collinear `PG`-points lie on `q+1` planes; three non-collinear points lie on exactly one
plane (they span it).  Therefore

```
M_3 = C(|S|,3) + q*t3,      t3 = (M_3 - C(|S|,3))/q,
```

where `t3` is the number of `PG`-collinear triples of `S` (triples on **any** `PG`-line,
isotropic or not — the plane count does not distinguish the two kinds).

Checks:

* (a) **integrality**: `t3` is a non-negative integer for all 40 grid points (and for a
  robustness check also for `q = 13,17,19,23`, all `m`).  No obstruction.
* (b) **lower bound** `t3 ≥ Pi*C(m,3)`: every one of the `Pi` lines of `W(3,q)` carries exactly
  `m` points of `S`, hence `C(m,3)` collinear triples, and a triple determines its line, so
  these are `Pi*C(m,3)` distinct triples.  All 40 pass; equality holds exactly for `m = 1`
  (where `t3 = 0`).
* (c) **upper bound** `t3 ≤ C(|S|,3)`: all 40 pass (automatic, since `t3` counts a family of
  triples).

The excess `t3 - Pi*C(m,3)` measures collinear triples of `S` on **non-isotropic**
`PG`-lines; nothing in the moment identities controls it.

## 4. `j = 4` — coplanar 4-subsets

Four points lie on `q+1` planes iff all four are collinear; on exactly 1 plane iff they are
coplanar but span a plane (equivalently: they contain a non-collinear triple); on 0 planes iff
they span a 3-space.  Hence, with

* `N4` = number of coplanar 4-subsets of `S`,
* `C4` = number of 4-collinear 4-subsets of `S` (on any `PG`-line),

the exact identity is

```
M_4 = N4 + q*C4         (not simply M_4 = N4: 4-collinear subsets are counted q+1 times).
```

Since `C4 ≥ Pi*C(m,4)` (the `W(3,q)`-lines alone give that many, and a 4-collinear set
determines its line), one gets `N4 ≤ M_4 - q*Pi*C(m,4)`.

### Lower bound `LB4`

For a `W(3,q)`-line `L` the 4-subsets of `S` containing at least 3 points of `S ∩ L` number

```
C(m,3)*(|S|-m)  +  C(m,4)      (3 on L + 1 off, or 4 on L).
```

Summing over all `Pi` lines of `W(3,q)`:

```
LB4 = Pi*[ C(m,3)*(|S|-m) + C(m,4) ].
```

**No overcounting lemma.**  A 4-set `T` has at most one line containing 3 or more of its
points: two distinct 3-subsets of a 4-set share 2 points, so two lines each carrying 3 points
of `T` would share 2 points and coincide.  (If `|T ∩ L| = 4` the same argument applies.)
Hence the sum is an exact count, not merely a bound, of the 4-subsets of `S` containing 3
collinear points on a `W(3,q)`-line, and every such 4-subset is coplanar.  Therefore

```
LB4 ≤ N4 ≤ M_4 - q*Pi*C(m,4) ≤ M_4,
```

and `LB4 > M_4` would prove non-existence.  **No grid point has `LB4 > M_4`.**  For `m ≤ 3`,
`C(m,4) = 0`, so `LB4` is the sharp form of this particular bound.

### Residual freedom (requirement 4)

Split the 4-subsets of `S` into: `B0` = coplanar with no 3 collinear (4-arcs in their plane),
`E3_W` / `E3_N` = exactly 3 collinear on an isotropic / non-isotropic line, and
`C4_W` / `C4_N` = 4 collinear on an isotropic / non-isotropic line.  With `E3_W = LB4 - Pi*C(m,4)`
and `C4_W = Pi*C(m,4)` (both exact, by the same uniqueness argument), the identity

```
M_4 - LB4 = B0 + E3_N + q*Pi*C(m,4) + (q+1)*C4_N
```

holds (verified numerically on two concrete `W(3,3)` m-ovoids below).  All terms on the right
are non-negative, so the sharp necessary condition is

```
M_4 - LB4 - q*Pi*C(m,4) = M_4 - LB4_refined ≥ 0,
LB4_refined = Pi*[ C(m,3)*(|S|-m) + (q+1)*C(m,4) ] .
```

This holds for all 40 grid points (and for `q = 13,17,19,23`).  The gap
`M_4 - LB4_refined` is the room available for `B0` (coplanar 4-arcs) plus non-isotropic-line
collinear configurations.  The moment identities do **not** determine `B0`, `E3_N` or `C4_N`;
the numbers are consistent, but the sieve cannot decide existence.  In the grid the raw slack
`M_4 - LB4` is always a large fraction of `M_4`, so the bound is nowhere near sharp.

## 5. Concrete `W(3,3)` verification and the `m = 3` sanity check

`W(3,3)`: 40 points, 40 lines of 4 points, 40 planes of 13 points, 130 `PG`-lines.

* **`m = 1` (ovoid, 10 points): does NOT exist.**  Exhaustive exact-cover search over the
  40 lines (each line exactly one point) closes with no solution.  This matches the classical
  fact that `W(3,q)` has no ovoids for odd `q` (and the repository's independent exhaustive
  results for `W(3,3)` and `W(3,5)`).
* **`m = 3` (30 points): does NOT exist**, because a 3-ovoid is exactly the complement of a
  1-ovoid (each line has 4 points, so `4 - 1 = 3`).
* **`m = 2` (20 points): exists** (432 hemisystems; a local search found one).  Direct check:
  plane intersections are `{5, 8} = {k1, k2}`, `M_1..M_4 = 260, 760, 1320, 1500` all match the
  formula, `t3` actual `= 60 =` formula, and `M_4 = 1500 = N4 + 3*C4 = 1470 + 3*10`.
* **`m = 4` (all 40 points): exists** (trivially).  `M_1..M_4 = 520, 3120, 11440, 28600` match;
  `t3 = 520` matches; `M_4 = 28600 = N4 + 3*C4 = 28210 + 3*130`.

Concrete decomposition checks (`M_4 - LB4 = B0 + E3_N + q*Pi*C(m,4) + (q+1)*C4_N`):

| object | `M_4` | `LB4` | `N4` | `C4` | `B0` | `E3_N` | `C4_N` | identity |
|---|---|---|---|---|---|---|---|---|
| `W(3,3)`, `m=2` (hemisystem) | 1500 | 0 | 1470 | 10 | 480 | 980 | 10 | 1500 = 480+980+0+4·10 |
| `W(3,3)`, `m=4` (all points) | 28600 | 5800 | 28210 | 130 | 9360 | 12960 | 90 | 22800 = 9360+12960+120+4·90 |

**`W(3,3)`, `m = 3` is a genuinely non-existent case, and the sieve does NOT flag it**
(`M_4 = 8730`, `LB4 = 1080`, `t3 = 220 ≥ Pi*C(3,3) = 40`).  This proves the fourth-moment
sieve is **not sharp**: it is a necessary condition only, and for `W(3,3)`, `m=3` the
hypothetical moment values are perfectly consistent.  The missing obstruction (non-existence
of the underlying ovoid) is invisible to second-, third- and fourth-moment data.

`W(3,5)`: `m = 2` and `m = 3` both pass (`LB4 = 0` for `m = 2`; for `m = 3`,
`M_4 = 294450 > LB4 = 11700`, `t3 = 1976 ≥ 156`), as they must, since these m-ovoids exist.

## 6. Grid table

All values exact.  `Pi = (q+1)(q^2+1)`, `|S| = m(q^2+1)`, `LB4 = Pi*[C(m,3)(|S|-m) + C(m,4)]`.
"t3 int" = `(M_3 - C(|S|,3))/q ∈ Z`.  "slack" = `M_4 - LB4`.  No flag was raised.

| q | m | \|S\| | t3 | t3 int | t3 ≥ Π·C(m,3) | t3 ≤ C(\|S\|,3) | M4 | LB4 | LB4 ≤ M4 | slack | flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 1 | 10 | 0 | yes | yes (0) | yes | 30 | 0 | yes | 30 | - |
| 3 | 2 | 20 | 60 | yes | yes (0) | yes | 1500 | 0 | yes | 1500 | - |
| 3 | 3 | 30 | 220 | yes | yes (40) | yes | 8730 | 1080 | yes | 7650 | - |
| 3 | 4 | 40 | 520 | yes | yes (160) | yes | 28600 | 5800 | yes | 22800 | - |
| 5 | 1 | 26 | 0 | yes | yes (0) | yes | 1950 | 0 | yes | 1950 | - |
| 5 | 2 | 52 | 520 | yes | yes (0) | yes | 53300 | 0 | yes | 53300 | - |
| 5 | 3 | 78 | 1976 | yes | yes (156) | yes | 294450 | 11700 | yes | 282750 | - |
| 5 | 4 | 104 | 4784 | yes | yes (624) | yes | 955656 | 62556 | yes | 893100 | - |
| 5 | 5 | 130 | 9360 | yes | yes (1560) | yes | 2357030 | 195780 | yes | 2161250 | - |
| 5 | 6 | 156 | 16120 | yes | yes (3120) | yes | 4908540 | 470340 | yes | 4438200 | - |
| 7 | 1 | 50 | 0 | yes | yes (0) | yes | 24500 | 0 | yes | 24500 | - |
| 7 | 2 | 100 | 2100 | yes | yes (0) | yes | 558600 | 0 | yes | 558600 | - |
| 7 | 3 | 150 | 8100 | yes | yes (400) | yes | 3013500 | 58800 | yes | 2954700 | - |
| 7 | 4 | 200 | 19800 | yes | yes (1600) | yes | 9722000 | 314000 | yes | 9408000 | - |
| 7 | 5 | 250 | 39000 | yes | yes (4000) | yes | 23938500 | 982000 | yes | 22956500 | - |
| 7 | 6 | 300 | 67500 | yes | yes (8000) | yes | 49839000 | 2358000 | yes | 47481000 | - |
| 7 | 7 | 350 | 107100 | yes | yes (14000) | yes | 92521100 | 4816000 | yes | 87705100 | - |
| 7 | 8 | 400 | 159600 | yes | yes (22400) | yes | 158004000 | 8808800 | yes | 149195200 | - |
| 9 | 1 | 82 | 0 | yes | yes (0) | yes | 154980 | 0 | yes | 154980 | - |
| 9 | 2 | 164 | 5904 | yes | yes (0) | yes | 3232440 | 0 | yes | 3232440 | - |
| 9 | 3 | 246 | 22960 | yes | yes (820) | yes | 17202780 | 199260 | yes | 17003520 | - |
| 9 | 4 | 328 | 56416 | yes | yes (3280) | yes | 55284400 | 1063540 | yes | 54220860 | - |
| 9 | 5 | 410 | 111520 | yes | yes (8200) | yes | 135943700 | 3325100 | yes | 132618600 | - |
| 9 | 6 | 492 | 193520 | yes | yes (16400) | yes | 282895080 | 7982700 | yes | 274912380 | - |
| 9 | 7 | 574 | 307664 | yes | yes (28700) | yes | 525100940 | 16301600 | yes | 508799340 | - |
| 9 | 8 | 656 | 459200 | yes | yes (45920) | yes | 896771680 | 29813560 | yes | 866958120 | - |
| 9 | 9 | 738 | 653376 | yes | yes (68880) | yes | 1437365700 | 50316840 | yes | 1387048860 | - |
| 9 | 10 | 820 | 895440 | yes | yes (98400) | yes | 2191589400 | 79876200 | yes | 2111713200 | - |
| 11 | 1 | 122 | 0 | yes | yes (0) | yes | 664290 | 0 | yes | 664290 | - |
| 11 | 2 | 244 | 13420 | yes | yes (0) | yes | 13138180 | 0 | yes | 13138180 | - |
| 11 | 3 | 366 | 52460 | yes | yes (1464) | yes | 69307590 | 531432 | yes | 68776158 | - |
| 11 | 4 | 488 | 129320 | yes | yes (5856) | yes | 222140040 | 2835768 | yes | 219304272 | - |
| 11 | 5 | 610 | 256200 | yes | yes (14640) | yes | 545684650 | 8864520 | yes | 536820130 | - |
| 11 | 6 | 732 | 445300 | yes | yes (29280) | yes | 1135072140 | 21279240 | yes | 1113792900 | - |
| 11 | 7 | 854 | 708820 | yes | yes (51240) | yes | 2106514830 | 43451520 | yes | 2063063310 | - |
| 11 | 8 | 976 | 1058960 | yes | yes (81984) | yes | 3597306640 | 79462992 | yes | 3517843648 | - |
| 11 | 9 | 1098 | 1507920 | yes | yes (122976) | yes | 5765823090 | 134105328 | yes | 5631717762 | - |
| 11 | 10 | 1220 | 2067900 | yes | yes (175680) | yes | 8791521300 | 212880240 | yes | 8578641060 | - |
| 11 | 11 | 1342 | 2751100 | yes | yes (241560) | yes | 12874939990 | 321999480 | yes | 12552940510 | - |
| 11 | 12 | 1464 | 3569720 | yes | yes (322080) | yes | 18237699480 | 468384840 | yes | 17769314640 | - |

## 7. Conclusion

* `j = 1, 2` identities: all 40 grid cases exact (and they are identities for any point set).
* `t3` is a non-negative integer in every grid case; `Pi*C(m,3) ≤ t3 ≤ C(|S|,3)` in every case.
  Equality on the lower side only for `m = 1`.
* `M_4 ≥ LB4` and `M_4 ≥ LB4_refined` in every grid case; without the `q+1` correction for
  4-collinear subsets the naive inequality `N4 ≤ M_4` still holds, so the safe bound is
  `LB4_refined ≤ N4 ≤ M_4 - q*Pi*C(m,4)`.
* **`flags = []`.**  No `(q,m)` in `{3,5,7,9,11} × {1..q+1}` is proved non-existent by this
  sieve.  In particular the known-existing `W(3,5)` cases `m = 2, 3` are not flagged, and the
  known non-existing `W(3,3)` case `m = 3` is also not flagged — the sieve is necessary but
  not sharp.  The residual freedom is the coplanar-4-arc count `B0` together with
  non-isotropic-line collinear configurations, which the moments do not determine.
