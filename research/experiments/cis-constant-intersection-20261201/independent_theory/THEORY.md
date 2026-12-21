# The constant-intersection spectrum (CIS): theory and independent numerical check

Experiment: `research/experiments/cis-constant-intersection-20261201/independent_theory/`
Files: this document, `theory_check.py` (all computations), `theory_check.json` (numeric rows).

This is an independent derivation and check. The script builds every board from scratch, computes exact
ranks over Q by RREF, and computes the *complete* CIS by an exact rational parameterisation of `ker(A)`
(not by random search). No git command was run and no pre-existing file was modified.

---

## 0. Setting and notation

A board is a pair `(P, B)`:

* `P` is a finite point set, `|P| = v`;
* `B` is a finite family of blocks, `|B| = b`;
* every block has size `k` (block-regular);
* every point lies on exactly `r` blocks (point-regular).

Let `A` be the `b x v` incidence matrix, `A[B,p] = 1` iff `p in B`. For `S subset P` write `x = 1_S` for
its characteristic vector in `{0,1}^v`. Then

```
S meets every block in exactly t points   <=>   A x = t 1_b .
```

The **constant-intersection spectrum** is

```
CIS(board) = { t in Z : there exists x in {0,1}^v with A x = t 1_b }.
```

Since `0 <= |S cap B| <= k`, necessarily `CIS(board) subset {0,1,...,k}`.

In Kyouen language, `t` is the parameter `s`: a constant-`t` set is exactly a set attaining equality in
the incidence double-counting bound `|S| <= s b / r`, because equality holds iff every block contains
exactly `s = t` points of `S`. Thus `CIS(board)` is exactly the set of Kyouen parameters `s` for which
the counting bound is sharp on this board.

**Double-counting lemma.** If `A x = t 1_b` with `x = 1_S`, then

```
t b = sum_{B in B} |S cap B| = sum_{p in S} r = r |S| ,
```

hence

```
|S| = t b / r.                                                   (0.1)
```

In particular `r` divides `t b` is necessary for a constant-`t` set to exist. This uses point-regularity;
block-regularity is used below.

---

## 1. Criterion: affine solution space and 0/1 vectors

**Theorem 1 (Criterion).** Let `A` be the `b x v` incidence matrix of a block-regular and point-regular
board. For every integer `t`,

```
x_t := (t/k) 1_v
```

is a rational solution of `A x = t 1_b`, and the rational solution set is the affine space

```
x_t + ker_Q(A) = (t/k) 1_v + ker_Q(A).                           (1.1)
```

Consequently a constant-`t` set exists if and only if this affine space contains a `0/1` vector. In
particular, if `ker_Q(A) = 0`, then

```
CIS(board) = {0, k}.
```

**Proof.**

*Block-regularity* says `A 1_v = k 1_b`. Therefore

```
A x_t = A ((t/k) 1_v) = (t/k) A 1_v = (t/k) k 1_b = t 1_b .
```

So `x_t` is a rational solution for every integer `t` (indeed for every rational `t`).

If `x` is any rational solution of `A x = t 1_b`, then `A(x - x_t) = t 1_b - t 1_b = 0`, so
`x - x_t in ker_Q(A)`. Conversely, if `z in ker_Q(A)`, then `A(x_t + z) = t 1_b`. Hence the rational
solution set is exactly the affine space (1.1). A constant-`t` set is by definition a `0/1` vector in
this set, proving the criterion.

If `ker_Q(A) = 0`, the only rational solution is `x_t`. It is a `0/1` vector iff every coordinate
`t/k` belongs to `{0,1}`, i.e. iff `t = 0` or `t = k` (using `0 <= t <= k`, `k > 0`). Both cases occur:
`S = empty` gives `t = 0`, and `S = P` gives `t = k`. Hence `CIS = {0,k}`. QED.

**Two-valued-kernel form (the computational handle).** Put

```
y := k x - t 1_v .
```

Then `y_i = -t` if `i not in S`, and `y_i = k - t` if `i in S`. Moreover

```
A y = k A x - t A 1_v = k t 1_b - t k 1_b = 0 .
```

Conversely, if `y in ker_Q(A)` has all entries in `{-t, k-t}`, then `x = (y + t 1_v)/k` is a `0/1`
vector and `A x = t 1_b`. Thus, for fixed `t`,

```
constant-t sets  <-->  { y in ker_Q(A) : y_i in {-t, k-t} for all i }        (1.2)
```

is a bijection. This is what the script enumerates exactly: write the RREF of `A`; the free coordinates
determine all pivot coordinates rationally; enumerate the free coordinates over `{-t, k-t}` and retain
those assignments whose pivot coordinates also lie in `{-t, k-t}`. Since every rational kernel vector is
determined uniquely by its free coordinates, the enumeration is complete.

Note that block-regularity alone suffices for `x_t` to solve `A x = t 1_b`; point-regularity is what
gives the size formula (0.1) and is part of the standing hypothesis.

---

## 2. Design obstruction: moment equations

Let the board be a `j`-design for `j = 1, ..., s`: every `j`-subset of `P` is contained in exactly
`lambda_j` blocks. (For `j = 1`, `lambda_1 = r`.) For a `2`-design we write `lambda = lambda_2`.

**Theorem 2 (Design obstruction).** If the board is a `j`-design for every `j <= s`, and `S` is a
constant-`t` set with `m = |S| = t b / r`, then for every `j <= s`,

```
lambda_j * C(m, j) = b * C(t, j).                                (2.1)
```

**Proof.** Count the set of pairs

```
I_j = { (T,B) : T subset S, |T| = j, T subset B } .
```

Counting by `T`: every `j`-subset `T` of `S` is contained in exactly `lambda_j` blocks, so
`|I_j| = lambda_j C(m,j)`.

Counting by `B`: a block `B` contributes exactly `C(|S cap B|, j) = C(t,j)` choices of `T`, so
`|I_j| = b C(t,j)`.

Equating gives (2.1). QED.

For `j = 1`: `lambda_1 m = b t`, i.e. `r m = b t`, which is (0.1). For `j = 2`:

```
lambda_2 * C(t b / r, 2) = b * C(t, 2).                          (2.2)
```

For a `3`-design one also gets `lambda_3 * C(t b / r, 3) = b * C(t, 3)`, and generally (2.1) for every
`j` up to the strength.

### 2.1 Corollary: the projective plane

`PG(2,q)` is a `2-(n, q+1, 1)` design with

```
n = q^2 + q + 1,    b = n,    k = q+1,    r = q+1,    lambda_2 = 1.
```

Here `m = t n / (q+1)`. For `t > 0`, equation (2.2) is

```
C(t n/(q+1), 2) = n C(t, 2).
```

Expanding and dividing by `t`:

```
[n/(q+1)] * [t n/(q+1) - 1] = n (t-1).
```

Multiplying by `(q+1)^2` and dividing by `n`:

```
t n - (q+1) = (t-1)(q+1)^2,
t [n - (q+1)^2] = (q+1) - (q+1)^2 = -q(q+1).
```

Since `n - (q+1)^2 = -q`, this gives `-q t = -q(q+1)`, hence

```
t = q + 1 = k.
```

Together with `t = 0`, we get `CIS(PG(2,q)) = {0, q+1} = {0,k}`. Both values occur (empty set and whole
point set).

*Rank cross-check.* For a symmetric `2-(n,k,lambda)` design, `A A^T = (k-lambda) I + lambda J`. For
`PG(2,q)` this is `q I + J`, positive definite, so `ker(A) = 0` and Theorem 1 gives the same conclusion.

### 2.2 Corollary: the affine plane

`AG(2,q)` is a `2-(q^2, q, 1)` design with

```
v = q^2,    b = q(q+1),    k = q,    r = q+1,    lambda_2 = 1.
```

Here `m = t b / r = t q`. For `t > 0`, equation (2.2) is

```
C(q t, 2) = q(q+1) C(t, 2).
```

Expanding and dividing by `q t`:

```
q t - 1 = (q+1)(t-1) = q t + t - q - 1,
```

so `t = q = k`. Together with `t = 0`,

```
CIS(AG(2,q)) = {0, q} = {0,k}.
```

Both values occur (empty set and whole point set).

*Rank cross-check.* `A^T A = q I + J`, positive definite, so `ker(A) = 0`; Theorem 1 gives the same.

**Remark 2.3.** For any (non-complete) `2-(v,k,lambda)` design,
`A^T A = (r-lambda) I + lambda J` is positive definite because `r > lambda`; hence `ker(A) = 0` and
Theorem 1 already forces `CIS = {0,k}`. Theorem 2 is the purely combinatorial counterpart, and its
explicit solution identifies the only possible nonzero `t`. The design obstruction is *not* a substitute
for checking the design axioms: see the generalized-quadrangle warning in Section 5.

---

## 3. Rank and eigenvalues for `GQ(q,q)`

Let `(P, L)` be a generalized quadrangle of order `(q,q)`, i.e.:

1. each line has `q+1` points and each point lies on `q+1` lines;
2. two distinct points lie on at most one line (equivalently, two distinct lines meet in at most one point);
3. for every line `L` and every point `p not in L`, there is exactly one point of `L` collinear with `p`.

Then

```
v = |P| = (q+1)(q^2+1),    b = |L| = v,    k = r = q+1.
```

Let `A` be the `b x v` incidence matrix and let `A_coll` be the `v x v` adjacency matrix of the
collinearity graph of `P` (vertices are points; `p ~ p'` iff `p != p'` lie on a common line).

**Theorem 3 (Rank/eigenvalue identity).**

```
A^T A = A_coll + (q+1) I_v .                                     (3.1)
```

Also `A A^T = A_line + (q+1) I_b`, where `A_line` is the adjacency matrix of the line-collinearity
graph. When the GQ is self-dual (as are the doily and `W(3,q)`), a duality identifies lines with points
and `A_line` with `A_coll`, giving `A A^T = A_coll + (q+1) I_v` in the square-matrix form. In any case
the line graph has the same spectrum as the point graph (both are strongly regular with the same
parameters), so the corank conclusion is unchanged. The point collinearity graph is strongly regular
with parameters

```
((q+1)(q^2+1), q(q+1), q-1, q+1),
```

and its spectrum is

```
q(q+1)          with multiplicity 1,
q-1             with multiplicity q(q+1)^2 / 2,
-(q+1)          with multiplicity q(q^2+1) / 2.
```

Consequently

```
spectrum(A^T A) =
  (q+1)^2  with multiplicity 1,
  2q       with multiplicity q(q+1)^2 / 2,
  0        with multiplicity q(q^2+1) / 2,
```

and

```
rank(A)   = 1 + q(q+1)^2 / 2,
corank(A) = q(q^2+1) / 2.
```

Moreover `ker(A) = ker(A^T A)` is exactly the eigenspace of `A_coll` for the eigenvalue `-(q+1)`, so
`corank(A)` is the multiplicity of `-(q+1)` in the collinearity graph.

**Proof.**

*Identity (3.1).* For points `p, p'`,

```
(A^T A)_{p,p'} = number of lines containing both p and p'.
```

If `p = p'`, this is the number `r = q+1` of lines through `p`. If `p != p'`, at most one line contains
both (axiom 2), and it is `1` exactly when `p` and `p'` are collinear, otherwise `0`. The right-hand side
`A_coll + (q+1) I` has exactly the same entries. This proves (3.1).

For the `A A^T` form: `(A A^T)_{L,L'} = |L cap L'|` is `q+1` for `L = L'`, `1` if the two lines meet,
and `0` if they are disjoint. This is the adjacency matrix of the line-collinearity graph plus
`(q+1) I`. That graph is also strongly regular with parameters `(v, q(q+1), q-1, q+1)`: its degree is
`q(q+1)`; two intersecting lines have the `q-1` other lines through their intersection point as common
neighbours and no others; two disjoint lines have exactly `q+1` common neighbours (for each of the
`q+1` points of one line there is, by axiom 3, a unique line through it meeting the other line). Hence
the line graph has the same spectrum as the point graph. When a duality `delta` exists, relabel each
line `L` by the point `delta(L)`. The resulting square matrix `M` has
`(M M^T)_{p,q} = |delta^{-1}(p) cap delta^{-1}(q)|`, which is `q+1` for `p = q`, `1` when `p,q` are
collinear, and `0` otherwise; this is exactly `A_coll + (q+1) I`. Since `v = b`, the corank statements for
`A`, `A^T A`, and `A A^T` coincide (they have the same size and the same nonzero eigenvalues).

*Strongly regular parameters.* Let `k' = q(q+1)` be the degree of the collinearity graph.

* `k' = (q+1)` lines through a point times `q` other points on each line: `k' = q(q+1)`.

* `lambda'` (common neighbours of collinear `p != p'` on line `L`): the `q-1` other points of `L` are
  common neighbours. If `z` were a common neighbour not on `L`, then `z` would be collinear with both
  `p` and `p'`; applying axiom 3 to the line `L` and the point `z not in L`, there is a unique point of
  `L` collinear with `z`, but both `p` and `p'` are such points, forcing `p = p'`, a contradiction.
  Hence `lambda' = q-1`.

* `mu'` (common neighbours of non-collinear `p, p'`): each of the `q+1` lines through `p` contains
  exactly one point collinear with `p'` by axiom 3 (the line does not contain `p'`, since `p, p'` are
  non-collinear); these `q+1` points are distinct and are common neighbours. Conversely every common
  neighbour lies on one of the lines through `p`. Hence `mu' = q+1`.

One checks the standard identity `(v - k' - 1) mu' = k'(k' - lambda' - 1)`: both sides are `q^3(q+1)`.

*Eigenvalues of `A_coll`.* Let `M = A_coll`. On the subspace orthogonal to `1`, the all-ones part of
`M^2` vanishes, and the strongly regular relation reads

```
M^2 = (k' - mu') I + (lambda' - mu') M
    = (q^2 - 1) I - 2 M .
```

Thus an eigenvalue `x` on `1^perp` satisfies

```
x^2 + 2x - (q^2 - 1) = 0,
```

whose roots are `x = q-1` and `x = -(q+1)`. The all-ones vector is an eigenvector with eigenvalue
`k' = q(q+1)`.

*Multiplicities.* Let `f` be the multiplicity of `q-1` and `g` the multiplicity of `-(q+1)`. Since the
all-ones eigenspace is one-dimensional,

```
f + g = v - 1 = q^3 + q^2 + q.
```

The trace of `M` is zero, so

```
q(q+1) + f(q-1) - g(q+1) = 0.
```

Solving (substitute `f = v-1-g`):

```
g = [q(q+1) + (q-1)(v-1)] / (2q)
  = [q(q+1) + q(q-1)(q^2+q+1)] / (2q)
  = q(q^2+1)/2,
f = v - 1 - g = q(q+1)^2/2.
```

These are integers: if `q` is even, `q/2` is an integer; if `q` is odd, `q^2+1` is even and
`(q+1)^2` is divisible by `4`.

*Spectrum of `A^T A`.* By (3.1), add `q+1` to each eigenvalue of `A_coll`:

```
q(q+1) + (q+1) = (q+1)^2     (multiplicity 1),
(q-1) + (q+1) = 2q           (multiplicity q(q+1)^2/2),
-(q+1) + (q+1) = 0           (multiplicity q(q^2+1)/2).
```

Since `A^T A` is symmetric positive semidefinite, its rank is the number of nonzero eigenvalues:
`1 + q(q+1)^2/2`. Hence

```
corank(A) = v - rank(A) = q(q^2+1)/2,
```

which is exactly the multiplicity `g` of `-(q+1)`.

Finally, for real `A`, `A^T A y = 0` implies `0 = y^T A^T A y = ||A y||^2`, so `A y = 0`. Thus
`ker(A^T A) = ker(A)`, and this common kernel is the `-(q+1)`-eigenspace of `A_coll`. QED.

**Why this corank is the dimension that makes non-trivial CIS possible.** By Theorem 1, for each `t` the
solution space is the affine space `(t/k)1 + ker(A)`, of dimension `corank(A)`. If the corank is `0`, the
only solution is `(t/k)1`, and only `t = 0,k` survive the `0/1` condition. If the corank is positive,
there is room for rational directions, and by (1.2) a constant-`t` set is exactly a kernel vector
`y = k 1_S - t 1` taking only the two values `-t` and `k-t` (a gap of `k`). For `GQ(q,q)` the kernel is
the `-(q+1)`-eigenspace, which is nonzero and has dimension `q(q^2+1)/2`; it is orthogonal to `1`
(distinct eigenspaces of the symmetric matrix `A_coll`), so every `y` in it has `1^T y = 0`. For
`y = k 1_S - t 1` this says `k|S| - t v = 0`, i.e. `|S| = t v / k = t b / r` (because `v = b` and
`r = k`), consistent with (0.1). The corank is large, but existence of a *two-valued* kernel vector is a
lattice/integrality condition, not automatic; this is why the numerical enumeration in Section 4 is
needed.

**Small cases.**

* `q = 2` (doily): `v = 15`, `A_coll` spectrum `6^1, 1^9, (-3)^5`, `A^T A` spectrum
  `9^1, 4^9, 0^5`, `rank = 10`, `corank = 5 = 2(2^2+1)/2`.
* `q = 3` (`W(3,3)`): `v = 40`, `A_coll` spectrum `12^1, 2^24, (-4)^15`, `A^T A` spectrum
  `16^1, 6^24, 0^15`, `rank = 25`, `corank = 15 = 3(3^2+1)/2`.

---

## 4. Numerical verification

All computations are in `theory_check.py`; the full numeric record is `theory_check.json`. The final run
takes about 1.2 s.

### 4.1 Boards built

* **Doily `GQ(2,2)`:** points are the 15 two-subsets of `{1,...,6}`; lines are the 15 perfect matchings
  of `K_6`. Each line has 3 points, each point lies on 3 lines. The GQ axioms were checked.
* **`W(3,3) = GQ(3,3)`:** points are the 40 one-dimensional subspaces of `F_3^4`; lines are the 40
  totally isotropic two-dimensional subspaces for the nondegenerate alternating form
  `B(u,v) = u1 v3 - u3 v1 + u2 v4 - u4 v2`. Each line has 4 points, each point lies on 4 lines. The GQ
  axioms (pair/line uniqueness) were checked.
* **`PG(2,2)`, `PG(2,3)`:** points are one-dimensional subspaces of `F_q^3`, lines are kernels of
  nonzero linear functionals.
* **`AG(2,2)`, `AG(2,3)`:** points are `F_q^2`, lines are affine lines.
* **`W_24`:** loaded from
  `research/experiments/design-kyouen-witt-20261125/output/board_w24.txt` (header `24 759`; 759 blocks
  of size 8). The file was verified to be `S(5,8,24)`: all `C(24,5) = 42504` five-subsets occur exactly
  once (`759 * C(8,5) = 759 * 56 = 42504`), every pair occurs in `77` blocks, and every point in `253`.

### 4.2 Method

* **Rank:** exact over Q from the RREF pivot count of `A` (not a floating-point or modular rank).
* **Spectrum:** eigenvalues of `A^T A` computed numerically; all eigenvalues are integers and the
  rounding error was below `1e-6`. For the two GQs the matrix identity `A^T A = A_coll + (q+1)I` was
  checked exactly (integer matrices), not just spectrally.
* **CIS:** exact complete enumeration via (1.2) and the RREF free-variable parameterisation. The maximum
  corank is 15, so at most `2^15` assignments per `t`; each accepted vector was checked directly against
  `A x = t 1`. This is a complete enumeration, not a sample.
* **Cross-checks:** exhaustive brute force for `v <= 15` (`doily`, `PG(2,2)`, `PG(2,3)`, `AG(2,2)`,
  `AG(2,3)`) agrees with the exact enumeration. `W(3,3)` cannot be brute-forced (`2^40`), but every one
  of the 432 enumerated sets was verified, and the counts obey complement symmetry
  `count(t) = count(k-t)`. `W_24` was checked by exact rank and by the moment equations.

### 4.3 Main table

`spectrum(A^T A)` is written as `value^multiplicity`; `counts` are for `t = 0,1,...,k`.

| board | v | b | k | r | rank A | corank | spectrum(A^T A) | CIS | counts | matches theory |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| doily `GQ(2,2)` | 15 | 15 | 3 | 3 | 10 | 5 | `9^1, 4^9, 0^5` | `{0,1,2,3}` | `1, 6, 6, 1` | yes |
| `W(3,3)` `GQ(3,3)` | 40 | 40 | 4 | 4 | 25 | 15 | `16^1, 6^24, 0^15` | `{0,2,4}` | `1, 0, 432, 0, 1` | yes |
| `PG(2,2)` | 7 | 7 | 3 | 3 | 7 | 0 | `9^1, 2^6` | `{0,3}` | `1, 0, 0, 1` | yes |
| `PG(2,3)` | 13 | 13 | 4 | 4 | 13 | 0 | `16^1, 3^12` | `{0,4}` | `1, 0, 0, 0, 1` | yes |
| `AG(2,2)` | 4 | 6 | 2 | 3 | 4 | 0 | `6^1, 2^3` | `{0,2}` | `1, 0, 1` | yes |
| `AG(2,3)` | 9 | 12 | 3 | 4 | 9 | 0 | `12^1, 3^8` | `{0,3}` | `1, 0, 0, 1` | yes |
| `W_24` `S(5,8,24)` | 24 | 759 | 8 | 253 | 24 | 0 | `2024^1, 176^23` | `{0,8}` | `1, 0, 0, 0, 0, 0, 0, 0, 1` | yes |

For `W_24`, `A^T A = 253 I + 77 (J-I) = 176 I + 77 J`, with eigenvalues `176` (multiplicity 23) and
`176 + 77*24 = 2024` (multiplicity 1). Since this is positive definite, `ker(A) = 0`, and Theorem 1
already forces `CIS = {0,8}`; the moment equations below independently force the same result.

### 4.4 Design obstruction checks

For each plane the pair-lambda distribution is constant (`1` on every pair), confirming the `2`-design
hypothesis. The moment equations (2.1) with the design's `lambda_j` admit only `t = 0` and `t = k`:

| board | design | `lambda_1, lambda_2, ...` | forced nonzero `t` | actual CIS |
|---|---|---|---:|---|
| `PG(2,2)` | `2-(7,3,1)` | `3, 1` | `3` | `{0,3}` |
| `PG(2,3)` | `2-(13,4,1)` | `4, 1` | `4` | `{0,4}` |
| `AG(2,2)` | `2-(4,2,1)` | `3, 1` | `2` | `{0,2}` |
| `AG(2,3)` | `2-(9,3,1)` | `4, 1` | `3` | `{0,3}` |
| `W_24` | `5-(24,8,1)` | `253, 77, 21, 5, 1` | `8` | `{0,8}` |

For `W_24`, the moment table over `t = 0,...,8` is (all checks `j = 1,...,5`):

| t | set size (3t) | passes all moments? |
|---:|---:|---|
| 0 | 0 | yes |
| 1 | 3 | no (`j=2` fails) |
| 2 | 6 | no |
| 3 | 9 | no |
| 4 | 12 | no |
| 5 | 15 | no |
| 6 | 18 | no |
| 7 | 21 | no |
| 8 | 24 | yes |

Explicitly, the `j = 2` equation alone gives

```
77 * C(3t, 2) = 759 * C(t, 2)
=> 77 * 3t(3t-1) = 759 * t(t-1)
=> 231(3t-1) = 759(t-1)          (t > 0)
=> 77(3t-1) = 253(t-1)
=> 231t - 77 = 253t - 253
=> 22t = 176
=> t = 8.
```

So `t = 0` or `t = 8`; both are realized (empty set, whole point set), and no other `t` passes.

### 4.5 Generalized-quadrangle rank checks

| board | q | `A^T A = A_coll + (q+1)I` | spectrum `A_coll` | spectrum `A^T A` | rank | corank | `q(q^2+1)/2` |
|---|---:|---|---|---|---:|---:|---:|
| doily | 2 | exact check: yes | `6^1, 1^9, (-3)^5` | `9^1, 4^9, 0^5` | 10 | 5 | 5 |
| `W(3,3)` | 3 | exact check: yes | `12^1, 2^24, (-4)^15` | `16^1, 6^24, 0^15` | 25 | 15 | 15 |

The corank equals the multiplicity of `-(q+1)` in both cases, as Theorem 3 predicts.

### 4.6 Brute-force cross-check (small boards)

| board | brute-force counts | exact enumeration | match |
|---|---|---|---|
| doily | `1, 6, 6, 1` | `1, 6, 6, 1` | yes |
| `PG(2,2)` | `1, 0, 0, 1` | same | yes |
| `PG(2,3)` | `1, 0, 0, 0, 1` | same | yes |
| `AG(2,2)` | `1, 0, 1` | same | yes |
| `AG(2,3)` | `1, 0, 0, 1` | same | yes |

For `W(3,3)` the 432 sets of size 20 were each checked against all 40 line equations; the count is
symmetric under complementation (`t = 2` is self-complementary, `t = 0` and `t = 4` are the two trivial
sets). For `W_24`, no subset enumeration is needed: rank and moments both force `{0,8}`.

---

## 5. What could fail

The theory and the checks are consistent on these boards, but the following are the real failure modes;
several are illustrated numerically above.

1. **Regularity is a hypothesis, not a convenience.** If blocks have different sizes, `A 1_v` is not a
   constant vector, so `x_t = (t/k)1` need not solve `A x = t 1`; the affine-space description fails.
   If point degrees differ, the double-counting formula `|S| = t b / r` fails (there is no single `r`),
   and the `j = 1` moment equation is not the design equation. All seven boards here were checked to
   have constant row sums `k` and column sums `r`.

2. **The design obstruction must not be applied to partial linear spaces.** A generalized quadrangle is
   *not* a `2`-design: pairs of points lie on `1` line if collinear and on `0` lines if not. The measured
   pair-lambda distributions are `{0: 60, 1: 45}` for the doily and `{0: 540, 1: 240}` for `W(3,3)`.
   If one ignores this and plugs `lambda_2 = 1` into (2.2), the equations admit only `t = 0`; even
   `t = k` fails, although `S = P` is always a constant-`k` set. The fake moment tables pass only
   `t = 0`, while the true CIS is `{0,1,2,3}` (doily) and `{0,2,4}` (`W(3,3)`). This is the most
   important trap: the moment equations are only valid when `lambda_j` is defined for *all* `j`-subsets.

3. **Use only the actual strength.** `W_24` is a `5`-design, so `lambda_2,...,lambda_5` are available.
   A `2`-design gives no `lambda_3`; using a nonexistent higher moment would impose a false equation.
   Conversely, the strength-5 equations are redundant here: `j = 2` alone already forces `t = 8`.

4. **Rank over Q is not rank modulo a prime.** A modular rank can drop, inflating the apparent corank
   and producing spurious kernel vectors. The computation uses exact rational RREF over Q. For the
   GQs, the identity `A^T A = A_coll + (q+1)I` was checked as an exact integer matrix identity, so the
   corank conclusion does not depend on floating point.

5. **`A A^T` versus `A^T A` for rectangular incidence matrices.** For a `b x v` matrix with `b != v`,
   `A A^T` and `A^T A` have different sizes and different zero multiplicities; `corank(A) = v - rank(A)`
   is the point-side corank. The table reports `A^T A`. For `GQ(q,q)`, `v = b`, so the two coranks
   coincide, and the `A A^T` form in Theorem 3 is the same statement after the duality relabelling.
   Using the wrong side for a rectangular board would give a wrong zero count.

6. **Eigenvalue rounding.** The spectra here are integral and the rounding error was far below `1e-6`.
   For larger or less structured matrices, an eigenvalue close to zero could be misclassified; one
   should then use exact rank or a certified computation rather than a numerical threshold.

7. **The `W_24` file must actually be the Witt design.** The header alone is not evidence. The script
   verified all `42,504` five-subsets occur exactly once, every pair occurs `77` times, and every point
   lies on `253` blocks. A corrupted or differently labelled file could satisfy `24 759` and `8 ...`
   while failing the moment equations for a trivial reason.

8. **The `W(3,3)` count 432 is an exact finite enumeration, not a general theorem.** The RREF
   free-variable enumeration is complete for the given board, and every accepted set was checked
   against the 40 line equations. But the statement "there are exactly 432" is computational for this
   board; it is not a formula for all `q`. (The generic backtracking cross-check was skipped because
   proving the *absence* of ovoids by naive backtracking is much slower than the exact linear-algebra
   enumeration; the exact enumeration is the primary evidence.)

9. **A positive corank is necessary but not sufficient.** Theorem 3 shows that `GQ(q,q)` has a large
   kernel, but a constant-`t` set requires a kernel vector taking only two values with gap `k`. A
   nonzero kernel of the wrong shape would still give trivial CIS. The same warning applies to any
   board with `ker(A) != 0`: rational freedom does not imply a `0/1` vector.

10. **Integrality is necessary but not sufficient.** `|S| = t b / r` must be an integer, which already
    excludes many `t` for the projective planes (e.g. `PG(2,2)`: `t = 1` gives `7/3`). But the affine
    planes have integral sizes for all `t` and are still excluded by the `j = 2` moment equation
    (`AG(2,2)`, `t = 1`: `|S| = 2`, but `C(2,2) = 1 != 6 * C(1,2) = 0`). Integrality alone proves
    nothing beyond ruling out individual values.

11. **Complement symmetry is a useful bug detector.** For every board, replacing `S` by its complement
    maps constant-`t` sets to constant-`(k-t)` sets. The computed counts satisfy
    `count(t) = count(k-t)` in every row; a violation would indicate an enumeration or parsing bug.

**No discrepancies were found.** Every row in `theory_check.json` has `matches_theory: true`,
`discrepancies: []`, and the requested values (doily `1,6,6,1`; `W(3,3)` `1,432,1`; trivial CIS for the
two projective and two affine planes; `W_24` forced to `{0,8}`) are reproduced exactly.

---

## 6. Reproduce

```sh
python research/experiments/cis-constant-intersection-20261201/independent_theory/theory_check.py
```

This writes `theory_check.json` next to the script. It does not write anywhere else and runs no git
command.
