# Constant-intersection spectrum of W_24 = S(5,8,24)

Independent recomputation, exact arithmetic, no randomness.

## Board

- Source: `research/experiments/design-kyouen-witt-20261125/output/board_w24.txt` (read-only; not modified).
- Format: first line `24 759` (v b); then 759 lines `8 p1 ... p8` with 0-based point labels 0..23.
- Verified from the file itself: 759 distinct octads, every point on 253 octads, and every j-subset on exactly `lambda_j` octads: $\lambda_1 = 253$, $\lambda_2 = 77$, $\lambda_3 = 21$, $\lambda_4 = 5$, $\lambda_5 = 1$ (so the board really is S(5,8,24)).

## Linear algebra

- `A` is the 759x24 incidence matrix. Gauss-Jordan over `fractions.Fraction` gives **rank(A) = 24** (full column rank).
- Independent confirmation: `A^T A = 176 I + 77 J` (2-design), whose eigenvalues are 2024 (on `1`) and 176 (mult. 23), both nonzero.
- `x = (t/8) * 1` always satisfies `A x = t * 1` (each block holds 8 points), so every system is consistent; with rank 24 the solution is unique and `dim = 0` for all t.

## Per-t results

| t | consistent | dim | unique rational solution | 0/1? | #solutions |
|---|------------|-----|--------------------------|------|-------------|
| 0 | true | 0 | all 0 | yes | 1 |
| 1 | true | 0 | all 1/8 | no | 0 |
| 2 | true | 0 | all 1/4 | no | 0 |
| 3 | true | 0 | all 3/8 | no | 0 |
| 4 | true | 0 | all 1/2 | no | 0 |
| 5 | true | 0 | all 5/8 | no | 0 |
| 6 | true | 0 | all 3/4 | no | 0 |
| 7 | true | 0 | all 7/8 | no | 0 |
| 8 | true | 0 | all 1 | yes | 1 |

**Spectrum:** t ∈ {0, 8} — only the empty set (t = 0) and the full point set (t = 8) have constant intersection with every octad.

## Arithmetic (moment) obstruction

Counting incidences `(T, B)` with `T` a j-subset of `S`, `T ⊂ B`:

$$\lambda_j \binom{|S|}{j} = 759 \binom{t}{j}, \qquad j=1,\dots,5.$$

For j = 1: `253 |S| = 759 t`, so `|S| = 3t`. Substituting into j = 2:

$$77\binom{3t}{2} = 759\binom{t}{2} \iff 231(3t-1) = 759(t-1) \iff 66t = 528,$$

so `t = 8` (or the trivial `t = 0`). j = 3 gives `32 t^2 - 285 t + 232 = 0`, i.e. `t = 8` or `t = 29/32`; j = 4, 5 are likewise satisfied only at t ∈ {0, 8}.

Violated moments (with |S| = 3t fixed by j = 1):

| t | \|S\| | violated moments | moment values (lhs vs rhs) |
|---|-----|------------------|-----------------------------|
| 0 | 0 | none | j=1: 0 vs 0; j=2: 0 vs 0; j=3: 0 vs 0; j=4: 0 vs 0; j=5: 0 vs 0 |
| 1 | 3 | j=2, j=3 | j=1: 759 vs 759; j=2: 231 vs 0 ✗; j=3: 21 vs 0 ✗; j=4: 0 vs 0; j=5: 0 vs 0 |
| 2 | 6 | j=2, j=3, j=4, j=5 | j=1: 1518 vs 1518; j=2: 1155 vs 759 ✗; j=3: 420 vs 0 ✗; j=4: 75 vs 0 ✗; j=5: 6 vs 0 ✗ |
| 3 | 9 | j=2, j=3, j=4, j=5 | j=1: 2277 vs 2277; j=2: 2772 vs 2277 ✗; j=3: 1764 vs 759 ✗; j=4: 630 vs 0 ✗; j=5: 126 vs 0 ✗ |
| 4 | 12 | j=2, j=3, j=4, j=5 | j=1: 3036 vs 3036; j=2: 5082 vs 4554 ✗; j=3: 4620 vs 3036 ✗; j=4: 2475 vs 759 ✗; j=5: 792 vs 0 ✗ |
| 5 | 15 | j=2, j=3, j=4, j=5 | j=1: 3795 vs 3795; j=2: 8085 vs 7590 ✗; j=3: 9555 vs 7590 ✗; j=4: 6825 vs 3795 ✗; j=5: 3003 vs 759 ✗ |
| 6 | 18 | j=2, j=3, j=4, j=5 | j=1: 4554 vs 4554; j=2: 11781 vs 11385 ✗; j=3: 17136 vs 15180 ✗; j=4: 15300 vs 11385 ✗; j=5: 8568 vs 4554 ✗ |
| 7 | 21 | j=2, j=3, j=4, j=5 | j=1: 5313 vs 5313; j=2: 16170 vs 15939 ✗; j=3: 27930 vs 26565 ✗; j=4: 29925 vs 26565 ✗; j=5: 20349 vs 15939 ✗ |
| 8 | 24 | none | j=1: 6072 vs 6072; j=2: 21252 vs 21252; j=3: 42504 vs 42504; j=4: 53130 vs 53130; j=5: 42504 vs 42504 |

For t = 1..7 the moment equations are violated (j = 2 and j = 3 always; j = 4, 5 whenever `C(3t,4) > 0`, resp. `C(3t,5) > 0`), which already excludes those t without any linear algebra.

## Conclusion

The constant-intersection spectrum of W_24 is **{0, 8}**, with exactly one set per value: the empty set and the complete point set. No other t admits a 0/1 solution, matching both the full-rank linear system and the design moment obstruction.

Compute time: 9.07 s (Python, standard library only).
