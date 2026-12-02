# PROOF8 — Arrangement-dependent constraints for a 3-ovoid of `W(3,7)`

Session 2026-12-02. Directory `research/experiments/w37-k53-20261202/independent_m3_arrangement/`.
Continuation of K1516 / K1520 / K1521 / `independent_polar2/PROOF6.md`. Task: attack the two
remaining **arrangement-dependent** invariants of a hypothetical 3-ovoid of `W(3,7)`
(BLP Q9.1, conjectured no): (1) the **induced subgraph** `W[S]` and its spectrum,
(2) the order-4 plane relation `D = C(N,4) + q·K₄ − Σ_π C(t_π,4)`.

Labels: **PROVED** = proof below, symbolic/structural; **VERIFIED** = machine-checked exactly on
explicit objects (`arrangement.py`); **FAILED** = attempted, produced no exclusion;
**NOT PROVED** = true on every witness, no proof.

---

## 0. Headline

1. **PROVED (Thm H — the local structure is a rigid partial triple system).** For an `m`-ovoid,
   `G := W[S]` is `(q+1)(m−1)`-regular and, for every `p ∈ S`,
   `G[N(p)] = (q+1)·K_{m−1}` (each line through `p` contributes the clique `S∩L ∖ {p}`); at
   `m = 3` this is `8K₂`, a *perfect matching*, equivalently **every edge lies in exactly one
   triangle**. The triangles of `G` are precisely the line traces `S ∩ L`, and (GQ girth 8)
   **every clique of `G` is a line trace**. At `(7,3)`: `16`-regular, `1200` edges,
   `400` triangles, **no 4-clique**, clique number `3`, `400` edge-disjoint triangles covering all
   edges with each vertex in exactly `8`.
   **VERIFIED** on 8 explicit `m`-ovoids (`m = 2,3,4`).

2. **PROVED (Thm I — incidence factorisation and duality).** With `B` the point/block incidence
   matrix of the line traces of `S`,
   ```
   A + (q+1)I  =  B Bᵀ   ⪰ 0        ⟹   λ_min(W[S]) ≥ −(q+1) = −8 .
   ```
   Moreover, the **block graph** `C` (`400` vertices, `|S∩L| ~ |S∩L'| ≠ ∅`, degree `(q+1)(m−1)`)
   has spectrum `{ λ_i + (q+1) − m : i ≥ 2 } ∪ {deg} ∪ {−m ^ (400 − rank B)}`.
   At `(7,3)`: `C` is `21`-regular on 400 vertices with **−3 as its least eigenvalue, of
   multiplicity exactly 250** (if `−8 ∉ spec A`). **VERIFIED** on all 8 witnesses.

3. **PROVED (Thm J — the interlacing squeeze).** Interlacing with the ambient spectrum
   `56¹, 6²²⁴, (−8)¹⁷⁵` gives, for a 3-ovoid of `W(3,7)`: `λ₁ = 16` and
   **`−8 ≤ λ_i ≤ 6` for every `i ≥ 2`** — the top eigenvalue is separated by a gap of 10 from
   everything else, and the ambient `−8` is a *hard* floor (Thm I), not just an interlacing bound.

4. **PROVED (Thm K — the exact moment vector).** For a 3-ovoid,
   `Σ_{i≥2}λ_i = −16`, `Σ_{i≥2}λ_i² = 2144`, `Σ_{i≥2}λ_i³ = −1696`, and
   `tr A⁴ = 74400 + 4·#C₄` with `6825 ≤ #C₄ ≤ 58800`, hence `36164 ≤ Σ_{i≥2}λ_i⁴ ≤ 244064`.

5. **FAILED as an exclusion lever — but now with an exact certificate.** The system
   {149 eigenvalues in `[−8,6]`, moments 1–3 above, 4th moment in `[36164,244064]`} is
   **feasible**: `lp_certificate.json` exhibits an exact rational multiset with
   `Σλ = −16, Σλ² = 2144, Σλ³ = −1696, Σλ⁴ = 36164` exactly. So the induced-subgraph spectrum,
   the edge count, the triangle count, the *no-4-clique* condition and the ambient interlacing
   are **jointly consistent** for `(7,3)`. The spectral route is blind here as well — see §5 for
   the reason (the ghost distributions that already pass are themselves spectra of nothing).

6. **PROVED + VERIFIED (Thm L — planes are 2-valued; the order-4 sum is exact).**
   `t_π = 17` for the `150` planes with pole in `S`, `t_π = 24` for the `250` others, so
   ```
   Σ_π C(t_π,4) = 150·C(17,4) + 250·C(24,4) = 3013500 ,      D = 17246775 + 7·K₄ .
   ```
   Hence **`D ≡ 0 (mod 7)` is automatic**, not a condition. This confirms PROOF6's number and
   generalises it: `Σ_π C(t_π,4) = N·C((q+1)m−q,4) + (v−N)·C((q+1)m,4)`.
   **VERIFIED** on `(7,2) [9/16]`, `(5,3) [13/18]`, `(7,4) [25/32]` (pole-in/out values).

7. **PROVED (Thm M — new: `K₄` is affine in the ghost parameters, so it is bounded below).**
   For **any** `n_j` solving the two moment equations with `n_j = n_{2m−j}` (i.e. for any ghost),
   at `(7,3)`:
   ```
   K₄  =  2625 + 6 n₀ + n₁ ,        n₀ = n₆ ,  n₁ = n₅ .
   ```
   Enumerating the whole integer solution set (`1279` distinct `K₄` values) gives
   **`3092 ≤ K₄ ≤ 4372`**, i.e. **`17268419 ≤ D ≤ 17277379`**. This is a new, exact,
   arrangement-dependent window. It **contains** the PROOF6 ghost values `3092…3097` (which are the
   *bottom edge* of the window), so — honestly — **no contradiction**. But it shrinks the order-4
   window from `K₄ ∈ [0,430500]` (width `4.3·10⁵`, PROOF6 §5.3) to `K₄ ∈ [3092,4372]`
   (width `1280`), i.e. `D` from `[17246775, 20260275]` (width `3.0·10⁶`) to
   `[17268419, 17277379]` (width `8960`), and it names the exact target: any proof of
   `D < 17268419` or `D > 17277379` refutes the 3-ovoid.

8. **PROVED (Thm N — a third, independent formula for `D`).** With
   `n_in := #{(p,T) : p ∈ S, T a non-collinear 3-subset of S ∩ perp(p)}`,
   ```
   4D  =  (N − (q+1)m)·GPT + q·n_in ,      GPT = C(N,3) − Col ,
   ```
   and at `(7,3)` `n_in = 77700 + 4K₄`. **VERIFIED** on all 8 witnesses (§4), including a direct
   `4×4`-determinant count of `D` at `(7,2)` and `(5,3)`.

9. **No LOUD claim.** Nothing here contradicts the existence of a 3-ovoid of `W(3,7)`; every
   derived condition is satisfied by every known `m`-ovoid at every `q` tested, and the `(7,3)`
   ghost sits inside every window. The value of this note is (a) the exact structural theorems
   H/I/J/K, (b) the *exact* fourth-moment window, (c) the derivation `K₄ = 2625 + 6n₀ + n₁`,
   which is the first statement in this whole study that bounds `K₄` **from below** (all previous
   statements bounded it from `0`), and (d) the new `D`-formula of Thm N.

---

## 1. Notation and the model

`q` odd prime, `W(3,q)` = symplectic polar space of `PG(3,q)`, `B(x,y) = x₀y₁ − x₁y₀ + x₂y₃ − x₃y₂`.
`v = (q+1)(q²+1)` points = `v` planes; `(q+1)(q²+1)` **totally isotropic lines** (= the GQ lines =
the edges of the collinearity graph `W`); `q²(q²+1)` non-isotropic lines; `NL := q²(q²+1)`.
`S` is an `m`-ovoid: `|S ∩ L| = m` for every isotropic `L`; `N = |S| = m(q²+1)`.
Polarity: `perp(p)` is a plane, `p ↔ perp(p)` bijects points and planes; on **non-isotropic**
lines `L ↦ L^⊥` is a fixed-point-free involution with `|S∩L^⊥| = 2m − |S∩L|` (K1520 Thm A);
on isotropic lines `L^⊥ = L`.

At `(q,m) = (7,3)`: `v = 400`, `NL = 2450`, `N = 150`, degree `d = (q+1)(m−1) = 16`.

Model + all computations: `arrangement.py` (self-contained, exact integer arithmetic; spectra by
`numpy.linalg.eigvalsh` in float64 and reported to `1e-9`). Ambient spectra recomputed from the
model: `q=3: 12¹,2²⁴,(−4)¹⁵`; `q=5: 30¹,4⁹⁰,(−6)⁶⁵`; **`q=7: 56¹,6²²⁴,(−8)¹⁷⁵`** — matching
K1521, so the ambient input of the interlacing argument is machine-confirmed here.

---

## 2. Theorem H — the local structure of `W[S]` — PROVED

**H1.** For `p ∈ S` the `q+1` isotropic lines through `p` each contain `m−1` further points of `S`,
and these `(q+1)(m−1)` points are distinct (two of them on one line would force that line to carry
`≥ 3` points of `S` through `p`, contradicting `|S∩L| = m` only if `m ≥ 3`; in general the lines are
distinct, so the *other* points are distinct). Hence `G` is `d = (q+1)(m−1)`-regular.

**H2 (no triangles of lines — GQ girth 8).** Three pairwise collinear points of a generalized
quadrangle are collinear (a triangle of lines would give a 6-cycle in the incidence graph, which has
girth 8). Hence **every clique of `W`, and therefore of `G`, is contained in a line**, and the
cliques of `G` are exactly the sets `S ∩ L` with `|S∩L| ≥ k`.

**H3.** For adjacent `x,y ∈ G` (so `x,y ∈ L = xy`), a common neighbour `z` must satisfy `z ~ x`,
`z ~ y`, hence `z ∈ L`. So
```
|N_G(x) ∩ N_G(y)| = |S∩L| − 2 = m − 2      (adjacent pairs)
```
In particular for `m = 3`: **exactly 1**, so every edge is in exactly one triangle, and
`G[N(x)]` is a matching of size `d/2 = (q+1)(m−1)/2`; for `m = 3` it is `8K₂`.

**H4 (counts at `(7,3)`).** edges `= 150·16/2 = 1200`; triangles `= #isotropic lines · C(3,3) = 400`
(one per line — the task's `400` is the number of **lines** `(q+1)(q²+1) = 400`, which equals the
number of points for `W(3,q)`); triangles per edge `= 1`; `4`-cliques `= 400·C(3,4) = 0`;
clique number `3`; the `400` triangles are edge-disjoint and cover all `1200` edges, each vertex
lying in exactly `8` of them. So `(S, {S∩L})` is a **partial triple system** with `v=150`, `b=400`,
`r=8`, `λ=1` — a `2-(150,3,1)` packing that is `8`-regular.

**VERIFIED** (`arrangement.py`): `edge_triangle_hist = {"1": 1200}` for every `m=3` witness,
`neighbourhood_is_matching = True`, `triangles_agree = True`, `clique_escape_count = 0`,
`four_cliques = 400·C(m,4)` (`0` for `m=3`, `400` for `m=4`).

---

## 3. Theorems I, J, K — spectrum, duality, moments

### 3.1 Thm I: `A + (q+1)I = BBᵀ ⪰ 0`

`B` = incidence matrix (rows `S`, columns = the line traces `S∩L`, `|S∩L| ≥ 2`).
`(BBᵀ)_{xy} = #` lines through both `x` and `y` `= 1` if `x ~ y` (GQ: unique line), `0` otherwise;
`(BBᵀ)_{xx} = #` lines through `x` carrying `≥ 2` points of `S` `= q+1` (all of them, for `m ≥ 2`).
Hence `BBᵀ = A + (q+1)I`, which is psd:

> **`λ_min(W[S]) ≥ −(q+1)` for every `m`-ovoid (`m ≥ 2`) — a hard floor, no interlacing needed.**

Duality: `B^TB = mI + C` (`C` = block graph, `m` = block size). `BBᵀ` and `B^TB` share their
non-zero spectrum, so with `rank B = r`:
```
spec(A)  =  {d} ∪ {λ_i}_{i≥2},      mult(−(q+1)) = N − r
spec(C)  =  { (q+1)(m−1) } ∪ { λ_i + (q+1) − m }_{i≥2, λ_i≠−(q+1)}  ∪  { −m ^ (400−r) }
```
At `(7,3)`: `C` is `21`-regular on 400 vertices and `−3` is its **least** eigenvalue with
multiplicity `250 + mult_A(−8)`. **VERIFIED**: `block_graph_dual_spectrum_ok = True` on all 8
witnesses, including the bookkeeping of `mult(−m)` (`q=7,m=4`: `mult_A(−8) = 1,2,6` on the six
4-ovoids, and `mult(−4) = 250+mult_A(−8)` in `C` in each case). Note that `λ_min = −8` **is**
attained by real 4-ovoids, so the floor of Thm I is sharp.

### 3.2 Thm J: interlacing

Cauchy interlacing for induced subgraphs (`θ_i(X) ≥ λ_i(H) ≥ θ_{i+n−m}(X)`), with ambient
`θ₁ = 56`, `θ_{2..225} = 6`, `θ_{226..400} = −8` and `n = 400 > m = 150`:
```
λ₁ = 16 (regular)          and         −8 ≤ λ_i ≤ 6   for all i ≥ 2 .
```
The upper bound `λ₂ ≤ 6` is *not* implied by Thm I and is the genuinely new part; the lower bound
`−8` is implied by both. **VERIFIED** (`interlace_ambient_ok = True`,
`all_but_top_le_ambient_second = True` on all 8 witnesses, and the same statement at `q=5,3`).

### 3.3 Thm K: the exact moment vector and the 4th-moment window

`d = 16`, `N = 150`, `t = 400` triangles, `e = 1200` edges:
```
Σ_{i≥2} λ_i   = −d                    = −16
Σ_{i≥2} λ_i²  = 2e − d²               = 2144
Σ_{i≥2} λ_i³  = 6t − d³               = −1696
```
and, writing `c_{xy} = #` common neighbours and `C₄ = #` 4-cycles,
```
tr A⁴ = Σ_{i,j} c_{ij}² = N·d² + 2( Σ_{x<y} c_{xy} + 2·Σ_{x<y} C(c_{xy},2) ) = 74400 + 4·C₄ ,
```
the last equality because `c_{xy} = m−2 = 1` on each of the `1200` adjacent pairs, so
`C(1,2) = 0` there and `Σ_{x<y}C(c_{xy},2) = C₄` (summed over the `9975` non-adjacent pairs).
`Σ_{x<y} c_{xy} = Σ_z C(d_z,2) = N·C(d,2) = 18000` is **forced** by regularity alone, so
`Σ_{x<y, x≁y} c_{xy} = 18000 − 1200 = 16800`; and `0 ≤ c_{xy} ≤ q+1 = 8` on non-adjacent pairs
(for non-adjacent `x,y` the common neighbours are exactly the `q+1 = 8` points of the
"hyperbola" `Q(x,y)`, an independent set — no two of them collinear). Minimising/maximising
`Σ C(c,2)` under `Σc = 16800` over the `9975` pairs gives **`6825 ≤ C₄ ≤ 58800`**, hence
```
101700 ≤ tr A⁴ ≤ 309600      ⟺      36164 ≤ Σ_{i≥2} λ_i⁴ ≤ 244064 .
```
**VERIFIED** (`tr4_formula_ok = True` on all 8 witnesses; e.g. `(5,3)`: `C₄ = 3504`,
`tr A⁴ = 35544 = 14808 + 12⁴`).

---

## 4. Part 2 — `Σ_π C(t_π,4)`, `D`, `K₄` and the new window

### 4.1 Thm L: planes are 2-valued — PROVED + VERIFIED

`π = perp(p)` for a unique pole `p`. For `p ∈ S`: `π` contains the `q+1` isotropic lines through
`p`, each with `m` points of `S`, and these cover `S∩π` (every `x ∈ S∩π`, `x ≠ p`, lies on the
isotropic line `px`), so `t_π = 1 + (q+1)(m−1) = (q+1)m − q`.

Uniformly for any pole `p`, count incidences `(x,M)` with `x ∈ S`, `M` a non-isotropic line
through `p`, `x ∈ M`:
```
Σ_{M noniso ∋ p} |S∩M|  =  q²·[p∈S] + #{x ∈ S∖{p} : x ∉ perp(p)}  =  q²·[p∈S] + (N − t_π) ,
```
because a non-isotropic line through `p` contains `p` itself only if `p ∈ S`, and any *other* point
`x` of `S` on it satisfies `x ∉ perp(p)` (else `px` would be isotropic). Substituting PROOF6's
C-in `= q·m(q−1) + q² + q` (`p ∈ S`) and C-out `= q·m(q−1)` (`p ∉ S`) gives
`t_π = (q+1)m − q` and `t_π = (q+1)m` respectively. Values:

| `(q,m)` | `t_in = (q+1)m−q` | `t_out = (q+1)m` | plane histogram (machine) | `Σ_π C(t_π,4)` |
|---|---|---|---|---|
| (7,2) | 9 | 16 | `{9:100, 16:300}` | 558600 |
| (5,3) | 13 | 18 | `{13:78, 18:78}` | 294450 |
| (7,4) | 25 | 32 | `{25:200, 32:200}` | 9722000 |
| **(7,3)** | **17** | **24** | **predicted `{17:150, 24:250}`** | **3013500** |

`3013500 = 150·2380 + 250·10626` exactly, reproducing PROOF6 §5.3. Consequently

```
D = C(150,4) + 7·L₄ − 3013500,     L₄ = #{4-subsets of S on a projective line}
  = 17246775 + 7·K₄                when m ≤ 3   (then L₄ = K₄, since C(3,4) = 0)
```
so `D ≡ 0 (mod 7)` **always** — a mod-condition that carries no information. (For `m = 4` the
isotropic lines contribute `400·C(4,4) = 400` extra 4-sets and the clean PROOF6 form fails;
this was caught by the calibration: see §4.4.)

### 4.2 Thm M: `K₄ = 2625 + 6n₀ + n₁` — PROVED; window `[3092, 4372]`

With `n_j = n_{2m−j}` and the two moment equations (`Σn_j = NL`, `ΣC(j,2)n_j = P₂`), for `m = 3`
the unknowns are `n₀,n₁,n₂,n₃` and solving the `2×2` system gives
```
n₂ = (P₂ − 3·NL) − 9n₀ − 4n₁ ,   n₃ = NL − 2(n₀+n₁+n₂) ,
K₄ = 15n₀ + 5n₁ + n₂ = (P₂ − 3·NL) + 6n₀ + n₁ .
```
At `(7,3)`: `P₂ − 3·NL = 9975 − 7350 = 2625`. Enumerating all integer solutions with
`n₀,n₁,n₂,n₃ ≥ 0` (`arrangement.py: ghost_scan`) gives exactly **1279** distinct `K₄` values,
```
K₄ ∈ [3092, 4372]   (min at n₀=0, n₁=467: {1:467,2:757,3:2};  max at n₀=291, n₁=1: {0:291,1:1,2:2,3:1862})
⟹   D = 17246775 + 7K₄ ∈ [17268419, 17277379] .
```
Sanity/calibration of the same machinery:
* `(5,3)`: `P₂ − 3·NL = 2535 − 1950 = 585`, ghost `K₄ ∈ [672, 975]`; the **real** 3-ovoid of
  `W(3,5)` has `n_j = {0:23, 1:56, 2:154, 3:184, 4:154, 5:56, 6:23}` and
  `K₄ = 779 = 585 + 6·23 + 56` — the closed form holds on a **real** object, not only on ghosts
  (**VERIFIED**).
* `(7,2)`: `K₄ = n₀` (there is no `C(j,4)` except `j=4`, and `n₄ = n₀`), ghost `K₄ ∈ [292,525]`;
  the real 2-ovoid of `W(3,7)` used here has `n_j = {0:388, 1:548, 2:578, 3:548, 4:388}` and
  `K₄ = 388 = n₀` ✓ (PROOF6 lists `390, 402` for other 2-ovoids, also inside `[292,525]` —
  PROOF6's `292…297` was a slice, not the range).

**Reading of the result.** The ghost window for `K₄` is *not* `{3092,…,3097}`; that is only the
`n₀ = 0` edge. The full window is `[3092, 4372]`, and `K₄ ≥ 3092` is now a **proved necessary
condition for any 3-ovoid of `W(3,7)`**, i.e. `D ≥ 17268419`. This is the first *lower* bound on
`K₄` (all previous work bounded it below by `0` and above by `430500`).

### 4.3 Thm N: `4D = (N − (q+1)m)·GPT + q·n_in` — PROVED, and `n_in = 77700 + 4K₄`

Count general-position 4-sets by their 4 non-collinear triples. A triple `T` spanning a plane
`π_T` extends to a general-position 4-set by any `w ∈ S ∖ π_T`; every general-position 4-set is
counted exactly 4 times. With `GPT = C(N,3) − Col` the number of non-collinear triples and
`n_in = #{T ∈ GPT : pole(π_T) ∈ S}`:
```
4D = (N − t_in)·n_in + (N − t_out)·(GPT − n_in) = (N − (q+1)m)·GPT + q·n_in .
```
At `(7,3)`: `4D = 126·543200 + 7·n_in`, and comparing with `D = 17246775 + 7K₄` gives
**`n_in = 77700 + 4K₄`**, so `4 | n_in` and `n_in ∈ [90068, 95188]` for a ghost-compatible
3-ovoid — a second, independent axis on the same unknown. (`GPT` uses `Col = 8100 = 400` isotropic
`+ 7700` non-isotropic collinear triples at `(7,3)`, the latter being PROOF6's Theorem D value.)

### 4.4 Calibration table (all machine-checked, `arrangement.py`)

| witness | `N` | `d` | edges | triangles | 4-cliques | `λ_min` | Thm I `A+8I=BBᵀ` | Thm I dual | Thm J | `Σ_πC(t,4)` | `K₄` | `D` (formula) | `D` (direct dets) | Thm N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `(7,2) m2_run_csp` | 100 | 8 | 400 | 0 | 0 | −5.41721 | ✓ | ✓ | ✓ | 558600 | 388 | 3365341 | **3365341** ✓ | ✓ |
| `(5,3) m3_q5` | 78 | 12 | 468 | 156 | 0 | −5.81946 | ✓ | ✓ | ✓ | 294450 | 779 | 1135870 | **1135870** ✓ | ✓ |
| `(7,4)` ×6 (P1..P4 pairs) | 200 | 24 | 2400 | 1600 | 400 | −8 (mult 1,2,6) | ✓ | ✓ | ✓ | 9722000 | 12286 / 12322 / 13150 | 55051752 / 55052004 / 55057800 | not computed (`C(200,4)=6.5·10⁷`) | ✓ |

Every known object satisfies every condition derived for the hypothetical `(7,3)` object, and the
`(7,3)` ghost family satisfies every *moment* condition — so nothing here excludes Q9.1.

### 4.5 FAILED levers, stated as such

* `D mod 7 = 0` — **automatic** (Thm L), zero information.
* `D ≤ C(N,4)` ⟺ `K₄ ≤ 430500` — **vacuous** (ghost `K₄ ≤ 4372`).
* `K₄ ≥ 3092` (Thm M) — a real, proved lower bound, but **not violated** by the ghost; the
  closed form `K₄ = (P₂−3NL) + 6n₀ + n₁` is `m=3`-specific and is **VERIFIED** on the real
  `(5,3)` 3-ovoid (`779 = 585 + 6·23 + 56`) as well as on all `(7,3)` ghosts.
* The `n_in` identity (Thm N) — a new relation, but `n_in` is itself set-dependent; it does not
  close the system.
* A 4-set in general position count `D` from the geometry of "150 points of `PG(3,7)`" — the only
  general-position obstruction available (`D ≤ C(N,4)`) is `10⁷` above the ghost value.

---

## 5. Part 1 — why the spectral route is blind here (and what would un-blind it)

The conditions of Theorems H/I/J/K are *jointly satisfiable* at `(7,3)`:
`lp_certificate.json` gives an **exact rational** multiset of 149 numbers in `[−8,6]` with
`Σλ = −16`, `Σλ² = 2144`, `Σλ³ = −1696` and `Σλ⁴ = 36164` (the left end of Thm K's window):

```
λ = −8 (0.9449), −17/4 (8.5305), −33/8 (57.2067), −3/4 (2.0393),
    −5/8 (4.0851), 27/8 (26.0591), 7/2 (48.3524), 6 (1.7819)
```
(LP over the `1/8`-grid, `scipy.optimize.linprog`, vertices re-solved in exact `Fraction`
arithmetic; `Σλ⁴` min/max over the feasible polytope are `31876.84` and `104046.5`, so the whole
interval `[31877, 104046]` is attained and it meets `[36164, 244064]`.)

So the obstruction, if any, must be:
1. **integrality of the eigenvalue multiset** (algebraic integers, Galois-stable) — not exploited
   here; the certificate has rational, non-integral multiplicities, and a genuine graph has
   algebraic-integer eigenvalues with integer *multiplicities*. A full ILP over integer
   multiplicities on the `1/8`-grid is the natural next step, but with 149 slots and a 4-moment
   system the integrality is very unlikely to bind (the LP vertices already have 4-point support
   with irrational-looking rational multiplicities).
2. **the `(S,S̄)` off-diagonal data** — nothing in Theorems H–K uses how `S` sits in `W` beyond
   `d`, `t`, `e`, and the ambient spectrum. The natural refinement is the quotient/averaged
   `2`-partition matrix `[[16,40],[24,32]]`, whose eigenvalues are exactly `56, −8` (both *ambient*
   eigenvalues) — i.e. the `(S,S̄)` split is spectrally invisible at first order.
3. **`λ_min ≥ −8` with `mult(−8) = 150 − rank(B)`**: the block graph `C` (21-regular, 400 vertices)
   has least eigenvalue `−3` with multiplicity `≥ 250`. This is an extremely rigid dual object
   (`−3` of multiplicity `250/400`), and it is the one place where a *classification* result
   (graphs with least eigenvalue `−3`, cf. Cameron–Goethals–Seidel–Shult for `−2`) could bite.
   Stated here as **NOT PROVED / open**: no exclusion follows from the data computed.

---

## 6. Files

| file | role |
|---|---|
| `arrangement.py` | self-contained `W(3,q)` (points, perp, isotropic/non-isotropic lines, polarity); Thm H local structure, Thm I factorisation + dual spectrum, Thm J interlacing, Thm K moments; Thm L/M/N; ghost enumeration; LP |
| `arrangement.json` | all outputs (boards, ambient spectra, 8 witnesses, ghost scans, LP) |
| `lp_certificate.py` / `.json` / `lp_cert_stdout.txt` | exact rational feasibility certificate for the 149-eigenvalue moment system |
| `run_stdout.txt` | console log of `arrangement.py` |
| `PROOF8.md` | this note |

Witness sources (read-only, unmodified): `independent_ladder37/witnesses.json` (`m2_run_csp`),
`independent_m4_construct/four_ovoids.json` (6 four-ovoids), `independent_theory4/m3_q5.json`
(3-ovoid of `W(3,5)`).

No git commit/push, no PDF/HTML, no files written outside this directory, no `__pycache__`/`.exe`
left behind, total < 3 MB.
