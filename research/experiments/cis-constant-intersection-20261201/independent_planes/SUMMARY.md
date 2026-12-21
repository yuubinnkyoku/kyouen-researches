# Constant-intersection spectrum of the projective and affine planes

Experiment: `research/experiments/cis-constant-intersection-20261201/independent_planes`
Code: [`planes.py`](planes.py) — writes [`result.json`](result.json).
Run: `python planes.py` (~85 s; dominated by the exhaustive 2^25 scan of AG(2,5)).

## Question

For a board with `v` points, `b` lines, all lines of size `k`, all points on `r`
lines, all point pairs on `lambda` lines, and for each `t = 0..k`, determine

```
C_t = { S subset of points : |S cap B| = t for every line B }
```

and report the **spectrum** `{ t : C_t non-empty }` together with `|C_t|`.

Note `t = 0` gives `S = empty` and `t = k` gives `S = full point set`, so
`{0,k}` is always contained in the spectrum. The question is whether anything
else occurs.

## Boards and construction

Each board is built from scratch over a self-implemented field:

| field | implementation |
|---|---|
| GF(2), GF(3), GF(5) | prime field, elements `0..p-1` |
| GF(4) | `GF(2)[a]/(a^2+a+1)` (the irreducible polynomial is found by search and asserted irreducible; for `p=2, m=2` the search returns exactly `a^2+a+1`) |

* **PG(2,q)**: points = 1-dimensional subspaces of `GF(q)^3` (projective
  normalisation of the `q^3-1` nonzero vectors); lines = kernels
  `{a x + b y + c z = 0}` for nonzero `(a,b,c)` up to scalar. Gives
  `v = b = q^2+q+1`, `k = r = q+1`, `lambda = 1`.
* **AG(2,q)**: points = `GF(q)^2`; lines = `{a x + b y = c}` with `(a,b)` a
  normalised nonzero direction and `c` ranging over `GF(q)`. Gives
  `v = q^2`, `b = q^2+q`, `k = q`, `r = q+1`, `lambda = 1`.

Both point sets and line sets were enumerated by brute force over the field, so
the incidence matrix is not taken from a table: it is *observed*. The measured
`(v, b, k, r, lambda)` satisfy `bk = vr` and `r(k-1) = lambda(v-1)` for every
board (`design.parameters_verified = true` in `result.json`).

## Method

1. Build the `b x v` 0/1 incidence matrix `A`; measure `v, b, r, k, lambda`
   directly (line sizes, point degrees, common lines per point pair).
2. `rank_Q(A)` by exact Gaussian elimination with `fractions.Fraction`.
3. For each `t = 0..k`: exact RREF of the augmented system `[A | t*1]`, over Q.
   Consistency, `d_t = v - rank(A)`, and (when `d_t = 0`) the unique rational
   solution, checked for being 0/1.
4. Independent enumeration where feasible (see "cross-checks").
5. Spectrum, counts, and the two arithmetic arguments, checked numerically.

## Result: the spectrum

| board | v | b | k | r | lambda | rank_Q(A) | d_t | spectrum | counts |
|---|---|---|---|---|---|---|---|---|---|
| PG(2,2) | 7 | 7 | 3 | 3 | 1 | 7 | 0 | {0, 3} | {0:1, 3:1} |
| PG(2,3) | 13 | 13 | 4 | 4 | 1 | 13 | 0 | {0, 4} | {0:1, 4:1} |
| PG(2,4) | 21 | 21 | 5 | 5 | 1 | 21 | 0 | {0, 5} | {0:1, 5:1} |
| PG(2,5) | 31 | 31 | 6 | 6 | 1 | 31 | 0 | {0, 6} | {0:1, 6:1} |
| AG(2,2) | 4 | 6 | 2 | 3 | 1 | 4 | 0 | {0, 2} | {0:1, 2:1} |
| AG(2,3) | 9 | 12 | 3 | 4 | 1 | 9 | 0 | {0, 3} | {0:1, 3:1} |
| AG(2,4) | 16 | 20 | 4 | 5 | 1 | 16 | 0 | {0, 4} | {0:1, 4:1} |
| AG(2,5) | 25 | 30 | 5 | 6 | 1 | 25 | 0 | {0, 5} | {0:1, 5:1} |

**Every board: `rank_Q(A) = v` (full column rank), every `t` is consistent, every
`d_t = 0`, and the unique rational solution is the constant vector
`x = (t/k) * 1`.** Hence it is a 0/1 vector exactly for `t = 0` (all-zero,
`S = empty`) and `t = k` (all-one, `S =` all points). Nothing else exists.

This was verified for every `(board, t)` pair: `solution_verified_Ax_eq_t1` and
`solution_equals_(t/k)*1` are `true` throughout `result.json` (a direct
`Fraction` multiplication `A x` per row, not just the RREF bookkeeping).

## The two arithmetic arguments

### Projective plane: `k` must divide `t`

For a constant-`t` set, summing `|S cap B|` over all lines in two ways gives

```
b * t = sum_B |S cap B| = sum_{P in S} r = r * |S|   =>   |S| = b t / r = t v / k.
```

`|S|` is an integer, and in a projective plane `v = q^2+q+1`, `k = q+1` with

```
gcd(q^2+q+1, q+1) = gcd((q+1)(q) + 1, q+1) = gcd(1, q+1) = 1.
```

So `k | t`. Since `0 <= t <= k`, this forces `t in {0, k}`.

Numeric check (`arithmetic_argument_check`): `gcd(v,k) = 1` for all four PG
boards; the `t` for which `t*v/k` is an integer coincide exactly with the `t`
divisible by `k`, namely `{0, k}` (`integral_t = [0, k]` on every PG board), and
`argument_valid = true`, `matches_computed_spectrum = true`.

### Affine plane: `|S| = t q` and the pair moment force `t = q`

Counting identity: `r = q+1`, `k = q`, so `|S| = b t / r = t v / k = t q`, which
is an integer for every `t` — the divisibility argument that settles the
projective case gives nothing here.

The pair moment supplies the missing rigidity. Count pairs of points of `S`
inside a common line in the two possible ways:

```
sum_B C(|S cap B|, 2) = b * C(t, 2)          (every line contributes C(t,2))
# {(P,Q) in S x S, P != Q, on a common line} = lambda * C(|S|, 2) = C(t q, 2)
```

so `C(t q, 2) = b C(t, 2)`, i.e. `t q (t q - 1) = q(q+1) t (t-1)`. For `t != 0`
divide by `t q`: `t q - 1 = (q+1)(t-1) = t q + t - q - 1`, hence `t = q`.
With `0 <= t <= q` the only solutions are `t in {0, q}`.

Numeric check: `t*v/k = t*q` is an integer for all `t` on all four AG boards
(so integrality alone is vacuous there), and the moment equation holds exactly
for `t in {0, q}` and fails for every `1 <= t <= q-1` (`pair_moment_rows` in
`result.json`). Example AG(2,3) (`b = 12`, `q = 3`): `t=1: 3 vs 0`,
`t=2: 15 vs 12`, `t=3: 36 vs 36`.

### Verdict

Both arguments are valid on all eight boards and both agree with the computed
spectrum. The spectrum of every one of these planes is **exactly `{0, k}`** —
the empty set and the full point set, one set each — for `k = q+1` in the
projective case and `k = q` in the affine case.

### Third, stronger derivation (recorded per board as `rank_argument`)

The computation reveals a cleaner reason that needs no counting identity. For
*any* 2-`(v,k,lambda)` design with `1 < k < v`, the Gram matrix is

```
(A^T A)_{PQ} = #lines through P and Q  =  r  if P = Q,  lambda otherwise,
A^T A = (r - lambda) I + lambda J,
det = (r - lambda)^(v-1) * (r - lambda + lambda v) > 0,
```

so `rank_Q(A) = v` always. Then `A 1 = k 1` makes `x = (t/k) 1` a solution of
`A x = t 1` for every `t`, and full column rank makes it the *only* one. So
`C_t` is non-empty iff `(t/k) 1` is a 0/1 vector, i.e. iff `t in {0,k}`, with
`|C_t| = 1`. This holds for all `q` and all `t`, not just the tabulated values,
and it explains why `d_t = 0` and consistency held for every `t` on every board.
Both the `A^T A` identity and `det > 0` were verified in exact integer
arithmetic (`gram.verified`), independently of the RREF.

## Cross-checks (independent of the linear algebra)

* **Exhaustive `2^v` subset scans** over the *raw incidence data* (7 of 8
  boards): PG(2,2) `2^7`, PG(2,3) `2^13`, PG(2,4) `2^21`, AG(2,2) `2^4`,
  AG(2,3) `2^9`, AG(2,4) `2^16`, AG(2,5) `2^25`. Every scan reproduced exactly
  the linear-algebra spectrum and counts (`independent_matches_linear_algebra =
  true`). In particular the AG(2,5) scan covers all 33 554 432 subsets.
* **Parallel-class product scan** (all four AG boards, a second and structurally
  different exhaustive method): a constant-`t` set meets each of the `q` members
  of a fixed parallel class in exactly `t` points, so it suffices to choose a
  `t`-subset of each of those `q` disjoint lines (`C(q,t)^q <= 10^5` choices)
  and test all remaining lines. Counts agree (`parallel_class_scan_agrees`).
* **PG(2,5)** (`v = 31`, `2^31` out of reach) is not enumerated. It is pinned
  by full column rank: the only candidate constant-`t` set is the constant
  vector `(t/6) 1`, which is not 0/1 for `t = 1..5`; equivalently, `|S| =
  31t/6` is an integer only for `t in {0,6}`.
* **mod-p rank certificate**: `rank over GF(101)` and `rank over GF(1000003)`
  equal `v` for all eight boards. Reduction mod `p` can only lower the rank, so
  this certifies `rank_Q(A) = v` a second time. (The mod-`p` ranks at `p` equal
  to the characteristic are *smaller* — e.g. PG(2,4) mod 2 is 10, PG(2,5) mod 5
  is 30 — these are the classical `p`-ranks and they are irrelevant here: the
  0/1 set problem is an integer problem, and the exhaustive scans are the ground
  truth. No mod-`p` solution ever produced a 0/1 set that the integer analysis
  missed.)
* `d_t > 0` never occurred on any board, so the "enumerate the kernel" branch of
  the task was never needed; the fallback enumeration code path exists and is
  exercised through the independent scans instead.

## Files

| file | contents |
|---|---|
| [`planes.py`](planes.py) | the whole computation (fields, boards, exact linear algebra, enumerations, `result.json` writer) |
| [`result.json`](result.json) | machine-readable per-board records: `name, q, v, b, k, r, rank_A, per_t, spectrum, counts, arithmetic_argument_check` (plus `design`, `gram`, `rank_mod_p`, `rank_argument`) |
| `SUMMARY.md` | this document |

Top-level `result.json` shape: `{experiment, directory, method, elapsed_seconds,
boards: [ ... 8 board objects ... ]}`.

Per-`t` record fields: `t, consistent, d_t, unique_solution_is_0_1,
num_0_1_solutions, solution_verified_Ax_eq_t1, solution_equals_(t/k)*1,
independent_enumeration_count, enumeration_agrees, solution_description`.
