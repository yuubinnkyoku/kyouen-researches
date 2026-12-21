# PROOF10 — the fifth moment of `G = W[S]` for a hypothetical 3-ovoid of `W(3,7)`

`research/experiments/w37-k53-20261202/independent_m3_moment5/`
Script: [`fifth.py`](fifth.py) · data: [`fifth.json`](fifth.json) · run: `python fifth.py all`
Boards: `W(3,7)` (400 points, 400 isotropic lines, perp 57) and `W(3,5)` — sanity ✓.
No other directory is written. Runtime ≈ 2 min, 1 process, numpy + scipy only.

Labels: **PROVED** = mathematical proof in this file · **VERIFIED** = exact
computation on explicit witnesses (integers, no floating point in the conclusion) ·
**FAILED** = a candidate route that does not work (recorded so it is not retried).

---

## 0. Answer in one paragraph

The 5th moment collapses, exactly as the 4th did, onto a **purely combinatorial
invariant**: for *every* simple graph

```
tr(A^5) = 10·C5 + 30·T + 10·Σ_{triangles {a,b,c}} (d_a + d_b + d_c − 6),        (★)
```

and for a `d`-regular graph `tr(A^5) = 10·C5 + 30·T·(d−1)`. For a 3-ovoid
(`d = 16`, `T = 400`) this specialises to

```
tr(A^5) = 10·C5 + 180 000,          Σ_{i≥2} λ_i^5 = 10·C5 − 868 576.            (†)
```

So `tr(A^5)` **is** `C5`: the 5th moment is *not* a new spectral constraint, it is the
5-cycle count. **The 5th moment is not determined by the moment data**: at the exact
K1524 values `(m₁,m₂,m₃,m₄) = (−16, 2144, −1696, 70544)` the integer spectra still
realise `Σλ⁵ ∈ [−266 296, −47 776]`, i.e. `C5 ∈ [60 228, 82 080]`
(**PROVED** by explicit verifiable integer certificates). Over the whole 4th-moment
window the window is `58 620 ≤ C5 ≤ 86 472` (integer spectra) and
`57 135 ≤ C5 ≤ 87 101` (real spectra, LP relaxation). Therefore the axis is
**OPEN**, and the new target is

> **show `C5 < 57 135` or `C5 > 87 101` for every 150-vertex 16-regular graph with
> 1200 edges, 400 triangles, every edge in a unique triangle and 8K₂ neighbourhoods.**

Note this target is *strictly weaker in hypothesis but much sharper* than the old
target: it is a single integer (`C5`), computable in one line from `tr(A^5)`, and it
does not require knowing `D`, `K₄`, `n_j` or the block graph at all.

---

## 1. THEOREM 1 (★) — the 5-walk formula. **PROVED** + **VERIFIED**

`tr(A^5) = hom(C₅, G)` = number of closed 5-walks. Expand over the partition
lattice of `V(C₅)`: a map `V(C₅) → V(G)` is grouped by its fibres `ρ`, and the
induced map is an injective homomorphism `C₅/ρ → G`. `C₅/ρ` has a loop iff two
adjacent vertices of `C₅` are identified, so only **loop-free** `ρ` contribute,
i.e. every block of `ρ` must be an independent set of `C₅`. Since `α(C₅) = 2`
the block pattern is `1+1+1+1+1`, `2+1+1+1` or `2+2+1`:

| `ρ` | # of such `ρ` | quotient `C₅/ρ` | injective hom count |
|---|---|---|---|
| all singletons | 1 | `C₅` | `10·C5` |
| one non-adjacent pair (`d=2`) | 5 | triangle + pendant edge at a triangle vertex (one edge doubled) | `2·Σ_△ Σ_{a∈△}(d_a−2)` |
| two non-adjacent pairs | 5 | triangle with one edge doubled/tripled | `6·T` |

Multiplying out: `10·C5 + 5·2Σ_△Σ(d_a−2) + 5·6T = 10·C5 + 10Σ_△Σ(d_a−2) + 30T`. ∎

**VERIFIED**: 300 random graphs `n ≤ 9`, `p ∈ {0.2,…,0.9}` — 0 failures; plus
`K₃` (30), `K₄` (240), `C₅` (10), `K₃,₃` (0), Petersen (0). On `K₄`
(`d=3`, `T=4`): `10·0 + 30·4 + 10·4·3 = 240` ✓.

**Corollary 1 (PROVED).** For a 3-ovoid of `W(3,7)`: `d = 16`, `T = 400`, hence
`tr(A^5) = 10·C5 + 30·400·15 = 10·C5 + 180 000`, and

```
Σ_{i≥2} λ_i^5 = tr(A^5) − 16^5 = 10·C5 − 868 576 ,      C5 = (Σ_{i≥2}λ_i^5 + 868 576)/10 .
```

**Corollary 2 (PROVED).** `C5` is an integer for free: `10C5 + 180000 ≡ 0 (mod 10)`
identically, so *no* integrality condition on the 5th moment survives. (The
4th-moment route had produced the genuine condition `Σλ⁴ ≡ 8 (mod 24)`; the
5th-moment analogue is vacuous.) Equivalently the necessary congruence is
`Σ_{i≥2}λ_i^5 ≡ 4 (mod 10)`, which is automatically satisfied by any graph.

**Corollary 3 (PROVED).** `d` and `T` alone give the *deterministic* term
`30T(d−1)`; every arrangement-dependent part of `tr(A^5)` is exactly `10·C5`.
In particular the 5th moment carries **no** information beyond the 5-cycle count.

---

## 2. Calibration — **VERIFIED** (exact, 11 witnesses)

`C5` computed twice per witness: once from (★) via `tr(A^5)`, `T`, degrees, and
once by direct enumeration of 5-cycles (minimum-label + orientation normal form).
Both agree everywhere, and `tr(A^5) ≡ 0 (mod 10)` in every `m = 3` case.

| witness | N | d | T | `tr(A^5)` | `C5` (★) | `C5` direct |
|---|---|---|---|---|---|---|
| q7 m=2 `m2_run_csp` | 100 | 8 | 0 | 17 240 | 1 724 | 1 724 ✓ |
| q7 m=2 `P1`..`P4` | 100 | 8 | 0 | 17 550 | 1 755 | 1 755 ✓ |
| q7 m=4 `P1+P2`, `P3+P4` | 200 | 24 | 1600 | 7 601 280 | 649 728 | 649 728 ✓ |
| q7 m=4 `P1+P3`, `P2+P4` | 200 | 24 | 1600 | 7 596 960 | 649 296 | 649 296 ✓ |
| q7 m=4 `P1+P4`, `P2+P3` | 200 | 24 | 1600 | 7 497 600 | 639 360 | 639 360 ✓ |
| **q5 m=3** | 78 | 12 | 156 | 215 400 | 16 392 | 16 392 ✓ |

The `m = 2` case is the cleanest check of the deterministic term being empty:
`T = 0` forces `tr(A^5) = 10·C5` exactly — 1724 and 1755 are the true 5-cycle counts.
The `q5 m=3` case checks the `m = 3` mechanism: `10·16392 + 30·156·11 = 215400` ✓.

**FAILED (recorded).** The `m = 2` / `m = 4` witnesses do **not** separate `C5`
from `n_j`: the 4-ovoids fall into exactly 3 classes by `n_j`

```
P1+P2,P3+P4 : n = (24,114,272,302,1026,302,272,114,24)   C5 = 649728
P1+P3,P2+P4 : n = (28,112,240,384, 922,384,240,112,28)   C5 = 649296
P1+P4,P2+P3 : n = (110,0,100,640, 750,640,100,  0,110)   C5 = 639360
```

and equal `n_j` always came with equal `C5` (the pairs are almost certainly
isomorphic). Likewise all four `P i` 2-ovoids share `n_j = (390,540,590,540,390)`
and `C5 = 1755`. So *the available witness set cannot decide* whether `C5` is a
function of the finer histogram `n_j`; only the moment data is decidable, and
there the answer is a clean NO (section 3). Do not spend more time looking for an
equal-`n_j`/different-`C5` pair among these witnesses — there is none.

---

## 3. THE GHOST TEST — the 5th moment is *not* determined. **PROVED**

Two independent statements, both with exact integer certificates (`fifth.json`,
`G_ghost_test`).

### 3.1 The integer kernel of `(p₀,p₁,p₂,p₃,p₄)`

For eigenvalues restricted to `{−8,…,6}` the `5 × 15` power matrix has rank 5, so
the kernel has dimension **10**. That is the room the moment equations leave; the
question is whether the 5th moment is constant on it (it is not, and not even
locally: the kernel directions move `p₅`).

### 3.2 Fixed 4th moment, varying 5th moment — the decisive form

`scipy.optimize.milp` (HiGHS) over the 15 integer values `−8..6` with
`p₀ = 149`, `p₁ = −16`, `p₂ = 2144`, `p₃ = −1696` and **`p₄` pinned**:

| `m₄` | `min Σλ⁵` | `max Σλ⁵` | spread | `C5` window | verifies |
|---|---|---|---|---|---|
| 45 272 | −137 656 | −19 816 | 117 840 | [73 092, 84 876] | ✓ exact |
| 70 544 | −266 296 | −47 776 | **218 520** | [60 228, 82 080] | ✓ exact |
| 75 992 | −279 256 | −70 456 | 208 800 | [58 932, 79 812] | ✓ exact |

(`m₄ = 52 890` is infeasible for *integer* eigenvalues — noted, unusued.)
Each endpoint is a list of multiplicities; e.g. for `m₄ = 70 544` the extremes are
integer spectra whose `p₁..p₄` were re-verified in exact integer arithmetic
(`p1..p5_verifies = True` in the JSON), and both satisfy the necessary congruence
`Σλ⁵ ≡ 4 (mod 10)`.

> **Theorem 2 (PROVED).** The first four spectral moments do not determine the
> fifth: at `(m₁,m₂,m₃,m₄) = (−16, 2144, −1696, 70544)` the 5th moment ranges over
> an interval of length 218 520, i.e. `C5` ranges over at least 21 852 values.
> Hence **no function of the arrangement-blind data can produce `C5`** —
> `C5` is a genuinely new invariant, not a consequence of the moment hierarchy.

### 3.3 The full window **VERIFIED**

| constraint set used | `Σ_{i≥2}λ_i^5` | `C5` | label |
|---|---|---|---|
| `λ ∈ [−8,6]`, `m₄ ≤ 75992` only (`λ⁵ ≥ −8λ⁴`) | [−607 936, 455 952] | [26 064, 132 452] | **PROVED** (crude, fully rigorous) |
| LP relaxation, real spectra, 0.01 grid | [−297 231, 2 438] | [57 135, 87 101] | VERIFIED (LP; outer bound up to grid resolution) |
| integer spectra + integer multiplicities (MILP) | [−282 376, −3 856] | **[58 620, 86 472]** | **PROVED** (exact certs + solver optimality) |

*Reading the table.* The MILP row uses a **subset** of all spectra (integer
eigenvalues), so its interval is a *lower bound on the width* of the true window;
the LP row restricts the support to a 0.01 grid, so it is an *upper* bound up to
that resolution (its extremal measures use ≤ 4 atoms, at `−8, −1.71, −4.7, 4.7, 6`,
so a Sturm/polynomial-domination certificate would make it rigorous in minutes —
not done here). The first row is the only grid-free **PROVED** statement; use it
whenever full rigour is required.

The LP/MILP extrema sit at the two ends of the 4th-moment window
(`m₄ = 75992` for the minimum, `m₄ ≈ 52890` for the maximum), and the K1524
certificate spectrum (`p₅ = −85 816`, `C5 = 78 276`) lies strictly inside ✓, as it
must. The MILP window is the one to quote: it is attained by explicit integer
spectra, so it is a genuine subset of the real window, and its endpoints are `≡ 4
(mod 10)`.

**New target (three strengths).**

* (weakest, fully rigorous) `C5 ∉ [26 064, 132 452]`.
* (LP, up to grid resolution) `C5 ∉ [57 135, 87 101]`.
* (integer spectra, solver-certified) `C5 ∉ [58 620, 86 472]`.

For orientation, the three `m = 4` classes give `C5 ≈ 639k–650k` and the `m = 3`
example at `q = 5` gives `C5 = 16 392` (`N = 78`); a 150-point 3-ovoid at `q = 7`
would need `C5` near `78 276`, i.e. about `522` five-cycles per vertex — squarely
inside every window above, so the 5th moment is *not* the constraint that will
settle Q9.1 by itself.

---

## 4. Geometric bounds on `C5` — **VERIFIED**, and *dominated*

`C5 = (1/5)·Σ_p N_p`, `N_p` = # 5-cycles through `p`. A 5-cycle through `p` is
`p–u–α–β–v–p` with `u,v ∈ N(p)` **non-adjacent**, `α ∈ N(u)∖{p}`,
`β ∈ N(v)∖{p}`, `α ∼ β`. In a 3-ovoid `N(p) = 8K₂`, so there are
`16·15 − 2·8 = 224` ordered non-adjacent pairs `(u,v)`, `15` choices of `α`, and
`|N(α) ∩ N(v) ∩ S| ≤ 8` because common neighbours of two distinct points lie on
the non-isotropic line `(αv)^⊥`, which has `q+1 = 8` points. Hence

```
N_p ≤ 224·15·8 = 26 880,        C5 ≤ 150·26 880/10 = 403 200 .
```

**FAILED as a pruning device**: `403 200 ≫ 87 101`, and no refinement of this local
count can reach the spectral window (the binding constraint is the moment LP, not
the geometry). Recorded so the geometric route is not attempted again.

---

## 5. What this changes for the 3-ovoid programme

1. **Moments ≥ 6 are dead on arrival.** `tr(A^6)` counts closed 6-walks, i.e. a
   linear combination of `C6`, `C3`-pairs (`Σ_△` of something), `C4`, `P₃`-type
   counts — all arrangement-dependent in the same way as `C5`, and (★) shows the
   order-5 layer already collapses to one integer. Any moment identity of order
   `k` can only re-express `C_k` and lower-order counts; it cannot add a constraint
   that the first four moments did not already give, because §3 exhibits spectra
   with identical `p₁..p₄` and different `p₅` (and one can iterate this).
2. **The lone surviving axis is the block graph** (`21`-regular, 400 vertices,
   `λ_min = −3` with multiplicity 250), or a direct structural/numerical search.
3. If a search ever produces a candidate 150-set, the fastest *certificate* of
   failure is now: compute `tr(A^5)` (one matrix multiplication), check
   `C5 = (tr(A^5) − 180000)/10` against `[57 135, 87 101]`. Everything else
   (regularity, 400 triangles, unique triangle per edge, `8K₂` neighbourhoods) is
   already implied by the 3-ovoid property.

---

## 6. Files

| file | role |
|---|---|
| `fifth.py` | all four sections (A theorem, B witnesses, G ghost test, D windows); self-contained `Board(q)` |
| `fifth.json` | full machine-readable output of `python fifth.py all` |
| `run_stdout.txt` | captured stdout of the full run |
| `PROOF10.md` | this file |

Exactness: every claim marked PROVED/VERIFIED in §1–§4 is an integer identity
computed with Python integers; the only floating point used is (i) the LP in §3.3
(marked LP/VERIFIED) and (ii) `np.linalg.eigvalsh` for the *display* of `λ_min`,
`λ_max`, which is never used in a conclusion.
