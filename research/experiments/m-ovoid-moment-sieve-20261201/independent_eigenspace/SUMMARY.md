# Eigenspace obstruction for a 3-ovoid of W(3,7) — independent analysis

Directory: `research/experiments/m-ovoid-moment-sieve-20261201/independent_eigenspace/`
All statements below are exact integer/rational arithmetic unless marked *numerical*.
Total compute time of the archived scripts: **≈ 129 s** (Python 3.12, numpy/scipy/sympy).

## 0. Model and verified board data

W(3,7) is built as the symplectic polar space of PG(3,7):

- points = the 400 one-dimensional subspaces of F_7^4, normalised (first nonzero coordinate 1),
  sorted lexicographically;
- form `B(u,v) = u0 v2 - u2 v0 + u1 v3 - u3 v1 (mod 7)`; distinct points p,q are collinear iff B(p,q) = 0;
- lines = the 400 totally isotropic 2-spaces (8 points each).

| verified fact | result |
|---|---|
| points / lines / points per line / lines per point | 400 / 400 / 8 / 8 |
| collinearity graph A | srg(400,56,6,8), `A^2 = 48I - 2A + 8J` exact |
| spectrum of A | 56 (mult 1), 6 (mult 224), −8 (mult 175) |
| `N^T N = A + 8I` (N = line×point incidence) | exact |
| `N N^T = A_line + 8I` (line-intersection graph) | exact; also srg(400,56,6,8) |
| `N 1 = 8·1`, `1^T N = 8·1` | exact |

Note on conventions: the chain only needs `N^T N = A + 8I` for point-line incidence with rows = lines.
`N N^T` is the *dual* GQ graph (W(3,7)^* = Q(4,7) for q odd, not W(3,7) itself), which happens to have
the same spectrum; the literal identity `N N^T = A + 8I` would require identifying the two label sets,
and is not needed.

Exact spectral projectors used below (integer matrices):

```
E1 = J/400,        E6 = B6/700 with B6 = -(A-56I)(A+8I),      E-8 = B8/896 with B8 = (A-56I)(A-6I)
B6^2 = 700 B6,   B8^2 = 896 B8,   B6 B8 = 0,   B6 1 = B8 1 = 0,   E1+E6+E-8 = I   (all exact)
```

## 1. The chain of step 3: verified — and it *does* force w = 0

Let x ∈ {0,1}^400 with N x = 3·1.

**(a) Weight.** Double counting incidences: `8·Σx = Σ_L (Nx)_L = 3·400 = 1200`, hence
`Σ x_p = 150` (for 0/1 x this equals both the weight and the squared norm ‖x‖²).

**(b) x^T A x.** `x^T(A+8I)x = ‖Nx‖² = 9·400 = 3600`, so `x^T A x = 3600 - 8·150 = 2400`.

**(c) Spectral evaluation.** With `E1 x = (150/400)·1`:

```
‖E1 x‖² = 150²/400 = 225/4 = 56.25       (NOT ‖x‖²/400 = 0.375 — weight and norm are conflated in the prompt)
‖E-8 x‖² = ‖x‖² - 56.25 - ‖w‖² = 375/4 - t,      w = E6 x,  t = ‖w‖²
56·(225/4) + 6t - 8·(375/4 - t) = 3150 + 6t - 750 + 8t = 2400 + 14t.
```

So the expression is **`2400 + 14|w|²`, not an identity in |w|**. Setting it equal to `x^T A x = 2400`
gives `14|w|² = 0`, i.e. **w = 0**. The claim "it does not force |w| = 0 by itself" is arithmetically
false — the coefficient of |w|² is `+6+8 = +14`, not 0. The conclusion is *stronger* than the prompt
suggested: the chain forces `E6 x = 0`, which is exactly the reduction of step 4.

**(d) Clean form (no 0/1 assumption).** Since `A+8I` has eigenvalues 64, 14, 0 on E1, E6, E-8,

```
x^T(A+8I)x = 64‖E1x‖² + 14‖E6x‖² + 0·‖E-8x‖² = 64·(225/4) + 14t = 3600 + 14t,
```

while `x^T(A+8I)x = ‖Nx‖² = 3600`. Hence `14‖E6x‖² = 0` for **every real** solution
`x = (3/8)·1 + v, v ∈ ker N`. This also proves `ker N = E-8` (see §2).

**(e) Numerical.** For random integer `v ∈ ker N` the computed `‖E6x‖²` is ≤ 1.9e-23 (machine zero),
`Σx = 150`, `x^T A x = 3600 - 8‖x‖²`, and `64‖E1x‖² + 14‖E6x‖² = 3600` in every sample.

**(f) Control on a genuine object.** The explicit 100-point 2-ovoid of W(3,7) archived in
`research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json` was mapped into this
model (coordinate change `(x0,x1,x2,x3) → (x0,x2,x1,x3)`, which turns its form into ours; its point
order is identical). It verifies exactly: all 400 lines meet it in 2 points, `x^T A x = 800`,
`‖E1x‖² = 25`, `‖E6x‖² ≈ 1e-29`, `‖E-8x‖² = 75`, and `56·25 + 6·0 - 8·75 = 800`. Its complement is a
6-ovoid. The same arithmetic for general m gives `400m² - 400m + 14‖E6x‖²`, so **every** m-ovoid of
W(3,7) satisfies `E6 x = 0`; the coefficient +14 is universal.

## 2. The z formulation (step 4): verified

`z = 8x - 3·1`.

- `N z = 8Nx - 3N1 = 8Nx - 24·1`, so `Nx = 3·1 ⟺ Nz = 0 ⟺ z ∈ ker N`.
- `ker N = E-8`: if `Nv = 0` then `0 = ‖Nv‖² = v^T(A+8I)v`, and `A+8I` is psd with eigenvalues
  64, 14, 0, so `v ∈ E-8`; conversely `(A+8I)v = N^T N v = 0 ⟹ ‖Nv‖² = 0`. Hence
  `Nx = 3·1 ⟺ x - (3/8)·1 ∈ E-8 ⟺ z ∈ E-8 = ker N`.
- `x ∈ {0,1}^400 ⟺ z ∈ {-3,5}^400`, and the number of 5's is `|x| = 150` (forced, since
  `1^T z = 0` gives `5|S| - 3(400-|S|) = 0`).
- Exact checks: `N z = 0` and `(A+8I)z = 0` for `z = 8v`, `v ∈ L` (integer kernel vectors).

So the question is exactly: **does the rational eigenspace E-8 contain a vector with all entries
in {-3,5} and exactly 150 fives?**

## 3. Lattice, affine space, modular and integral relaxations (step 5)

**(a) Integer lattice L = E-8 ∩ Z^400.** The integer matrix `B8 = (A-56I)(A-6I) = 896·E-8` has entries
in {392, −56, 8} and rank **175** (verified over Q and modulo p = 1 000 003, where `A+8I` has rank 225).
Its columns are 400 integer vectors in L; 175 of them are independent, so **rank L = 175**. The
"small" scaled generators `V = B8/8 = 112·E-8` have entries {49, −7, 1} and satisfy
`V ≡ 1 (mod 8)` entrywise — a useful integrality fact.

**(b) Simple candidates.** None work: `1 ∉ E-8` (A·1 = 56·1); a line indicator is not in L
(`N·1_L` is 1 on the 57 lines meeting L and 0 on the other 343); the kernel generators have entries
{392,−56,8} (or {49,−7,1} after dividing by 8), never {−3,5}. Random unions of lines with 150 points
are not in L either. The only candidates are genuine 0/1 vectors.

**(c) Affine space for r = 2x − 1.** The prompt's system `A r + 8r = -16·1` has particular solution
`r0 = -(1/4)·1` (check: `A r0 = -14·1`, `8r0 = -2·1`), and its solution space is `r0 + ker(A+8I)`,
of dimension **175**. Moreover it equals exactly the signed-indicator space of 3-ovoids:

```
(A+8I)r = -16·1  ⟺  N^T(N r + 2·1) = 0  ⟺  N r + 2·1 ∈ ker N^T = (im N)^⊥;
but N r + 2·1 ∈ im N always, so N r + 2·1 = 0, i.e. N r = -2·1.
```

So `{r : (A+8I)r = -16·1} = {r : Nr = -2·1}` — a ±1 vector there is exactly a 3-ovoid. Verified
exactly: `N r0 = -2·1`.

**(d) Modular checks — all consistent.**

| check | result |
|---|---|
| `Nx = 3·1` over GF(p), p = 2,3,5,7,11,13 | consistent; rank 225 in every case |
| `N s ≡ 1 (mod 2)` with `r = 1 + 2s` (necessary mod-2 condition) | consistent |
| `z = 5·1 + 8y`, need `5·1` in the image of L mod 8 | realizable (below) |
| `(A+8I)(5·1) ≡ 0 (mod 8)` | true |

**(e) Integer (non-0/1) solutions exist — no integral obstruction.** Take `v` = column 0 of
`V = B8/8` (entries 49 at one point, −7 on its 56 neighbours, 1 elsewhere), `z = 5v` (so `z ≡ 5·1 mod 8`),
`x = (z+3·1)/8`. Then `x` is **integral** with entries {−4, 1, 31}, `Nx = 3·1`, and
`r = 2x-1` has entries {−9, 1, 61} with `Nr = -2·1`, `Ar + 8r = -16·1`. This proves the linear,
integral and modular relaxations are all feasible: **the only missing condition is the two-valued
one**, x ∈ {0,1} (r ∈ {±1}).

## 4. Bounded search for a ±1 vector (step 5b)

Two independent methods, both archived in `search.json`:

**(a) Incremental tabu search** on single flips, penalty `F = Σ_L (|S∩L| - 3)²` (F = 0 ⟺ 3-ovoid;
equivalently on `r = 2x-1`: `Σ_L (Σ_{p∈L} r_p + 2)² = 4F`).

- Control m = 2: the exact certificate (§1f) verifies the framework; the tabu itself reached F = 16
  in 140 653 flips (it is much weaker than the C campaign of K1474).
- m = 3: 5 seeds × ≈ 130 000 flips (≈ 660 000 flips total), **best F = 8, never 0**.
  The best near-miss has |S| = 151, line histogram {3: 392, 4: 8} (the 8 bad lines all through one
  point), `‖E6x‖² = 0.56 = 14/25`, `x^T A x = 2448`.

  This is *exactly* the near-miss of K1474: their penalty `F_K = Σ_L (s_L+2)² = 4F` equals 32, and
  their identity `F_K = (16/25)(|S|-150)² + 56‖w6‖²` reproduces it:
  `0.64 + 56·(14/25) = 0.64 + 31.36 = 32`. Independent confirmation of the spectral identity and of
  the local-minimum structure.

**(b) MILP (HiGHS via scipy)** on `N x = 3·1, x ∈ {0,1}^400`, 45 s time limit: status *time limit
reached*, no primal solution. Neither a solution nor an infeasibility proof.

No ±1 vector was found. This reproduces (on a much smaller budget) the negative outcome of K1474
(272 seeds, 851 M steps, all F_K = 32).

## 5. Proved vs. empirical

**Proved here (exact arithmetic / elementary arguments):**

1. `N^T N = A + 8I`, spectrum 56¹ 6²²⁴ (−8)¹⁷⁵, exact projectors, `ker N = E-8`.
2. `Nx = 3·1 ⟹ Σx = 150`; the step-3 quadratic expression equals `2400 + 14‖E6x‖²`, so it **forces
   `E6x = 0`** (the prompt's "identity for every |w|" is wrong; the chain is even stronger than
   claimed).
3. `Nx = 3·1 ⟺ z = 8x-3·1 ∈ E-8`; `x ∈ {0,1} ⟺ z ∈ {-3,5}`, with exactly 150 fives.
4. `L = E-8 ∩ Z^400` has rank **175**; explicit integer generators; affine space for r has dimension
   **175** and equals `{r : Nr = -2·1}`.
5. **No linear, integral or modular obstruction**: integer solutions of `Nx = 3·1` exist
   (entries {−4,1,31}), the mod-8 coset is realizable inside L, and all GF(p) systems for
   p = 2,3,5,7,11,13 are consistent. The spectral/moment identities are automatically consistent
   (cf. K1475: the moment sieve excludes nothing).

**Empirical / not proved:**

6. No ±1 vector (hence no 3-ovoid) was found: 660 k tabu flips + 45 s MILP in this run, 851 M flips in
   K1474. Neither proves nonexistence.
7. Whether a ±1 vector exists in the 175-dimensional affine space is **exactly the open existence
   problem** for 3-ovoids of W(3,7). Bamberg–Law–Penttila (Combinatorica 2009) conjecture nonexistence
   in larger characteristic and pose the question for q > 5 odd (Question 9.1); for q = 7 the values
   m = 1, 7 are impossible (no ovoids), m = 2,4,6 exist, and **m = 3 (equivalently m = 5) is open**.
   (W(3,5) does have a 3-ovoid, where 3 = (q+1)/2.)

**Obstruction.** `obstruction = null`: the eigenspace route does not obstruct. It reduces the problem
exactly, and provably without loss, to the combinatorial two-valued condition. Any proof of
nonexistence must use the {-3,5} / {±1} discreteness (or equivalent integrality of a 0/1 system),
not spectral, modular or integrality data — the reluxation is far from empty (175-dimensional with
integer points).

## 6. Files

| file | role |
|---|---|
| `build_geometry.py`, `geoms.npz`, `geometry_check.json` | W(3,7) construction and board verification |
| `analyse.py`, `analysis.json` | projectors, chain, z-formulation, lattice rank, affine space, modular checks |
| `relaxation_check.py`, `relaxation.json` | integer solutions of `Nx=3·1`; mod-8 coset; explicit witness |
| `control_m2.py`, `control_m2.json` | mapping/verification of the archived 2-ovoid and m=2 identity |
| `candidates.py`, `candidates.json` | simple candidates for a {-3,5} vector |
| `search3.py`, `search.json` | tabu search and MILP for a ±1 vector / 3-ovoid |
| `make_result.py`, `result.json` | machine-readable summary |

Reproduce: `python build_geometry.py && python analyse.py && python relaxation_check.py &&
python control_m2.py && python candidates.py && python search3.py && python make_result.py`
(≈ 130 s total; `search3.py` dominates with 106 s).
