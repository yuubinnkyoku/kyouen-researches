# Kyouen on the 3x3 grid: exact Grundy spectrum (s = 1 and s = 2)

Independent contrast-board computation for the `gq22-spread-blocking-20261201` experiment.

## Board and rules

- Points: the 9 cells `(r,c)`, `r,c in {0,1,2}`.
- Lines: the 3 rows and the 3 columns, each of size 3 (6 lines total).
- `s = 2`: `S` is safe iff every line `L` has `|S cap L| <= 2` (no full row and no full column).
- `s = 1`: `S` is safe iff every line `L` has `|S cap L| <= 1` (no two points share a row or column; partial permutation matrices).
- A move adds one point while keeping the set safe; normal play.

## Method

Exact memoized recursion over all `2^9 = 512` subsets. Grundy values are the mex of the Grundy values of all safe one-point extensions. Maximal safe sets are those with no safe one-point extension. For each safe `S`, `E(S)` is the set of sizes of maximal safe supersets of `S`; `S` is classified as `all-even`, `all-odd`, or `mixed` according to the parities in `E(S)`. An independent iterative DP cross-check reproduces every Grundy value.

## Results

### s = 1

- Safe sets: **34** of 512 subsets.
- Maximal safe set sizes: 3 -> 6 (total maximal sets: 6).
- Distinct Grundy values: [0, 1]; maximum Grundy value: **1**.

**N[k] and M[k][g]**

| k | N[k] | g=0 | g=1 |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 1 | 9 | 9 | 0 |
| 2 | 18 | 0 | 18 |
| 3 | 6 | 6 | 0 |

**Maximal safe set size distribution**

| maximal size | count |
|---:|---:|
| 3 | 6 |

**Parity classification of E(S) (sizes of maximal safe supersets)**

| k | all-even | all-odd | mixed | total |
|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 0 | 1 |
| 1 | 0 | 9 | 0 | 9 |
| 2 | 0 | 18 | 0 | 18 |
| 3 | 0 | 6 | 0 | 6 |

### s = 2

- Safe sets: **265** of 512 subsets.
- Maximal safe set sizes: 5 -> 9, 6 -> 6 (total maximal sets: 15).
- Distinct Grundy values: [0, 1, 2, 3]; maximum Grundy value: **3**.

**N[k] and M[k][g]**

| k | N[k] | g=0 | g=1 | g=2 | g=3 |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 9 | 0 | 9 | 0 | 0 |
| 2 | 36 | 18 | 0 | 18 | 0 |
| 3 | 78 | 6 | 36 | 0 | 36 |
| 4 | 90 | 45 | 9 | 36 | 0 |
| 5 | 45 | 9 | 36 | 0 | 0 |
| 6 | 6 | 6 | 0 | 0 | 0 |

**Maximal safe set size distribution**

| maximal size | count |
|---:|---:|
| 5 | 9 |
| 6 | 6 |

**Parity classification of E(S) (sizes of maximal safe supersets)**

| k | all-even | all-odd | mixed | total |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 | 1 |
| 1 | 0 | 0 | 9 | 9 |
| 2 | 0 | 0 | 36 | 36 |
| 3 | 0 | 0 | 78 | 78 |
| 4 | 45 | 9 | 36 | 90 |
| 5 | 36 | 9 | 0 | 45 |
| 6 | 6 | 0 | 0 | 6 |

## Pure-parity check

For `s = 1` pure parity holds exactly: every safe set has maximal extensions only of size 3, and the Grundy value is `1` for even `|S|` and `0` for odd `|S|` (the parity of the remaining move count).

The `s = 2` case **violates** pure parity: Grundy values `[0, 1, 2, 3]` occur, and 160 safe sets have mixed-parity maximal extensions.

## Files

- `compute_grid33.py` - exhaustive computation (standard library only).
- `result_s1.json` - machine-readable spectrum for `s = 1`.
- `result_s2.json` - machine-readable spectrum for `s = 2`.
- `SUMMARY.md` - this file.

Reproduce with:

```sh
python compute_grid33.py
```
