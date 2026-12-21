# Constant-intersection spectrum of the remaining small boards

Independent recomputation (`cis_spectrum_misc.py`, Python standard library only,
exact `fractions.Fraction` arithmetic, no randomness). Total compute **1.72 s**.

## Definition used here

`A` is the **b x v incidence matrix** (rows = blocks, columns = points),
`A[B][p] = 1` iff `p in B`. For `t = 0..k` we count the vectors `x in Q^v` with

```
A x = t * 1_b   <=>   |S n B| = t  for EVERY block B,   S = {p : x_p = 1}.
```

`spectrum = {t : count[t] > 0}`, `counts[t]` = number of such point sets `S`.
`t` runs over `0..k` because `S` is a point set (`|S n B| <= k`). This is the
same invariant as the parent run `../output/cis_small_boards.json`, and it is
**not** the dual "constant coverage" problem (block weights, where `t` would
run over `0..r`).

## Method

1. **Exact rank**: full Gauss-Jordan over `Q` on `[A | t*1]`; `rank(A)`,
   `dim = v - rank(A)`, consistency, and the unique rational solution when
   `dim = 0`. Cross-checked with `rank(A) mod 1000003` (an upper bound for the
   characteristic-0 rank; it agrees on every board).
2. **0/1 counting**: for `dim > 0` the free coordinates are enumerated over
   `{0,1}^dim` and the pivot coordinates are recovered exactly. This is
   *complete* (every 0/1 solution has 0/1 free coordinates and comes from
   exactly one assignment) and costs `2^dim`, not `2^v`.
3. **Independent brute force**: all `2^v` point sets are enumerated with bitmask
   popcounts for every board with `v <= 16` (i.e. all but M(5)); the counts agree
   with (2) everywhere.
4. **Independent arithmetic obstruction**: double counting `(T, B)` pairs,
   `T` a `j`-subset of `B n S`, gives `lam_j * C(|S|, j) = b * C(t, j)` and
   `|S| = b t / r`. Used as a necessary condition on `t` (no linear algebra).
5. **Board provenance**: M(3) / M(5) are built as `P^1(F_{q^2})` with the
   circles = orbit of `P^1(F_q)` under `PGL(2, F_{q^2})` (orbit size `q^3+q`,
   verified to be a `3-(q^2+1, q+1, 1)` design), then certified against a second
   model / the repo export by an explicit verified isomorphism.

## Structural theorem (why 4 of the 6 boards are trivial)

Every block has `k` points, so `A * 1_v = k * 1_b`; hence `x = (t/k) * 1_v`
always solves `A x = t * 1`. If `rank(A) = v` this solution is unique, and it is
0/1 only for `t = 0` (`x = 0`) and `t = k` (`x = 1`). Therefore

> **`rank(A) = v`  =>  spectrum = {0, k} and counts = (1 at t = 0, k; 0 elsewhere).**

Verified per board (`matches_spectrum_of_full_rank_board` in `result.json`).
Nontrivial spectra require `rank(A) < v`, i.e. a genuine linear dependency among
the blocks — here only the rook board (deficiency 4) and the cube board
(deficiency 1) qualify.

## Main table

| board | v | b | k | rank(A) | spectrum | counts per t = 0..k |
|---|---:|---:|---:|---:|---|---|
| M(3) inversive plane | 10 | 30 | 4 | 10 | {0, 4} | 1, 0, 0, 0, **1** |
| M(5) inversive plane | 26 | 130 | 6 | 26 | {0, 6} | 1, 0, 0, 0, 0, 0, **1** |
| 3x3 rook (3 rows + 3 cols) | 9 | 6 | 3 | 5 | {0, 1, 2, 3} | 1, **6**, **6**, 1 |
| 2x2x2 cube (coplanar 4-sets) | 8 | 12 | 4 | 7 | {0, 2, 4} | 1, 0, **2**, 0, **1** |
| AG(3,2) 4-point blocks | 8 | 14 | 4 | 8 | {0, 4} | 1, 0, 0, 0, **1** |
| AG(4,2) 4-point blocks | 16 | 140 | 4 | 16 | {0, 4} | 1, 0, 0, 0, **1** |

All six boards are uniform (`k` constant) and regular:

| board | r | 2-design? (lam2) | 3-design? (lam3) |
|---|---:|---|---|
| M(3) | 12 | yes, lam2 = 4 | yes, lam3 = 1 |
| M(5) | 30 | yes, lam2 = 6 | yes, lam3 = 1 |
| 3x3 rook | 2 | no (a pair in different rows and columns lies on 0 blocks) | no |
| 2x2x2 cube | 6 | no (e.g. an antipodal pair) | no |
| AG(3,2) | 7 | yes, lam2 = 3 | yes, lam3 = 1 |
| AG(4,2) | 35 | yes, lam2 = 7 | yes, lam3 = 1 |

## Per-board detail

### M(3) inversive plane — spectrum {0, 4}
- Points `P^1(F_9)` (10 points), blocks = 30 circles of size 4; `F_9 =
  F_3[t]/(t^2+1)`; circles = orbit of `P^1(F_3)` under `PGL(2, F_9)`
  (`|PGL(2,9)|/|PGL(2,3)| = 720/24 = 30`).
- `rank(A) = 10 = v`, `dim = 0` for every `t`; the unique rational solution is
  `(t/4) * 1`: 0/1 only at `t = 0, 4`.
- Certification: the independent **AG(2,3) + infinity** model (12 lines + 18
  genuine circles `{(x,y) : (x-a)^2+(y-b)^2 = r}`, valid since `-1` is a
  non-square mod 3) yields **literally the same 30 blocks** (the explicit
  isomorphism found by backtracking is the identity).
- Moment check alone already excludes all intermediate `t`
  (`t=1,3`: `|S| = 30t/12` not integral; `t=2`: `4*C(5,2)=40 != 30`).

### M(5) inversive plane — spectrum {0, 6}  (not too heavy: 1.35 s)
- Points `P^1(F_25)` (26 points), blocks = 130 circles of size 6;
  `F_25 = F_5[t]/(t^2+2)`; orbit size `5^3+5 = 130`.
- `rank(A) = 26 = v`, `dim = 0`; unique rational solution `(t/6) * 1`,
  0/1 only at `t = 0, 6`. No `2^26` enumeration was needed (nor attempted).
- Certification: an explicit isomorphism to the repo export
  `research/experiments/finite-field-kyouen-20261120/output/circles_q5.txt`
  (26 points / 130 circles) was found and verified
  (`isomorphic_to_repo_circles_q5_export = true`); the two labelings differ, so
  the raw block lists are not equal.
- Moment check alone excludes `t = 1..5` (`|S| = 13t/3` not integral for
  `t = 1,2,4,5`; for `t=3`, `6*C(13,2)=468 != 130*3=390`).

### 3x3 rook board — spectrum {0, 1, 2, 3}, counts 1, 6, 6, 1
- 9 points `(row, col)`, blocks = 3 rows + 3 columns (`b = 6`, `k = 3`, `r = 2`).
- `rank(A) = 5`, `dim = 4` for all `t` (the homogeneous solutions are the 3x3
  matrices with all row and column sums 0, dimension `(3-1)^2 = 4`).
- `t = 1`: the **6 permutation matrices** (perfect matchings); `t = 2`: their
  **6 complements**; `t = 0, 3`: empty and full set. Cross-checked by `2^9`
  brute force.

### 2x2x2 cube, coplanar 4-point blocks — spectrum {0, 2, 4}, counts 1, 2, 1
- Vertices `{0,1}^3` labelled `p = 4a+2b+c`; blocks = the 4-subsets with zero
  integer determinant: **6 faces + 6 diagonal planes = 12 blocks** (no more: the
  two `F_2`-planes `x+y+z = 1, 2` meet the real cube in only 3 vertices each).
- `k = 4`, `r = 6`, `rank(A) = 7` (deficiency 1: the three face pairs and the
  three diagonal pairs each sum to `1_b`, giving 5 independent relations).
- `dim = 1` for all `t`; the null direction is the signed parity class
  `chi(even) - chi(odd)`.
- **`t = 2` has exactly 2 solutions, and they are the two inscribed regular
  tetrahedra** (parity classes) `{0,3,5,6}` and `{1,2,4,7}` — verified in
  `t2_solutions_are_the_two_inscribed_tetrahedra`. Each tetrahedron meets every
  face and every diagonal plane in exactly 2 points.
- Verified by `2^8` brute force.

### AG(3,2) 4-point blocks (`board_ag32.txt`) — spectrum {0, 4}
- File format read and interpreted as: line 1 `v b`, then one line per block
  `k p1 ... pk` (0-based labels); 14 distinct 4-subsets. Each is an affine plane
  of `AG(3,2)`; `3-(8,4,1)`, `r = 7`. Nothing modified.
- `rank(A) = 8 = v`, `dim = 0`, unique solution `(t/4) * 1` → spectrum {0, 4}.
- **Not the cube board**: it is a strict superset, the cube's 12 coplanar blocks
  plus exactly the **two tetrahedra** `{0,3,5,6}` and `{1,2,4,7}`. Those two
  extra blocks meet themselves in 4 points, which kills the cube's `t = 2`
  constant-intersection sets, and they raise the rank from 7 to 8. This is the
  precise reason the two 8-point boards have different spectra.
- Agrees with the parent run `../output/cis_small_boards.json`
  (`{0:1, 4:1}`, spectrum `[0,4]`).

### AG(4,2) 4-point blocks (`board_ag42.txt`) — spectrum {0, 4}
- File format as above; 16 points `0..15` = the binary vectors of `F_2^4`,
  140 blocks = the 140 affine planes (`3-(16,4,1)`, `lam2 = 7`, `r = 35`).
- `rank(A) = 16 = v`, `dim = 0`, unique solution `(t/4) * 1` → spectrum {0, 4}.
- Also confirmed by exhausting all `2^16 = 65536` point sets.
- Moment check excludes `t = 1, 2, 3` by pure counting
  (`t=2`: `7*C(8,2) = 196 != 140`).

## Surprises / conclusions

1. **The 2x2x2 cube board is not `board_ag32.txt`.** True geometric coplanarity
   gives 12 blocks; the repo file has the 14 `AG(3,2)` affine planes. The two
   extra planes are *precisely* the two inscribed tetrahedra, which are exactly
   the cube's two `t = 2` constant-intersection sets. So the two 8-point boards
   are one block-set apart and their spectra are `{0,2,4}` vs `{0,4}`.
2. **Full column rank makes the spectrum trivial** (`{0,k}`), so among these six
   boards only the two rank-deficient ones (rook: deficiency 4, cube:
   deficiency 1) carry information. All four Steiner/Möbius-type 2-designs here
   have `rank(A) = v`, hence spectrum `{0,k}` with exactly one set per value.
   For the parent's larger boards this is the practical filter: compute
   `rank(A)` first; if it equals `v`, the spectrum is `{0,k}` with no search.
3. **The 3x3 rook spectrum is the full range `{0,1,2,3}` with counts
   `1, 6, 6, 1`** (matchings / complements) — the richest spectrum of the six,
   and the only one where every `t` occurs.
4. **M(5) is cheap** (1.35 s): with `rank(A) = 26 = v` no enumeration of `2^26`
   sets is needed; the unique rational solution argument settles it. Both
   inversive planes were cross-certified by explicit isomorphisms (M(3) against
   an independent `AG(2,3)+infinity` model — identical block list; M(5) against
   the repo's `circles_q5.txt` export).
5. The elementary double-counting (moment) obstruction independently reproduces
   the spectrum for all four design boards, so the `{0,k}` results do not rest on
   the linear algebra alone.

## Files

| file | content |
|---|---|
| `cis_spectrum_misc.py` | the whole computation (board builders, exact solver, checks) |
| `result.json` | machine-readable per-board results (`name, v, b, k, regular, rank_A, per_t, spectrum, counts, seconds` + verification fields) |
| `SUMMARY.md` | this file |

Reproduce with `python cis_spectrum_misc.py` (writes `result.json`; 1.7 s).
No git command was run and no existing repo file was modified.
