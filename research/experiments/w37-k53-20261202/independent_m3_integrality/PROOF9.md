# PROOF9 — Integrality of the spectrum, the equitable partition, and the exact 4th-moment/D bridge for a 3-ovoid of `W(3,7)`

Session 2026-12-02. Directory `research/experiments/w37-k53-20261202/independent_m3_integrality/`.
Continuation of `K1523` / `independent_m3_arrangement/PROOF8.md`. Task: attack BLP Q9.1
(does `W(3,7)` have a 3-ovoid?) with the **integrality of the eigenvalue multiplicities** — the one
lever PROOF8 left open — plus a **structural (equitable-partition / Godsil–McKay)** constraint.

Labels. **PROVED** = proof written below (symbolic/structural). **VERIFIED** = exact machine check on
explicit objects (`integrality.py`, output `integrality.json`). **FAILED** = attempted, produced no
exclusion. **NOT PROVED** = true on every witness, no proof.

---

## 0. Headline

1. **PROVED + VERIFIED (Thm O — the cut is spectrally invisible).** For *every* `m`-ovoid of
   `W(3,q)` the partition `{S, S̄}` is **equitable**, with quotient
   ```
   [[d, θ₁−d], [(q+1)m, θ₁−(q+1)m]],      d = (q+1)(m−1),  θ₁ = q(q+1),
   ```
   whose eigenvalues are **exactly the two ambient eigenvalues `θ₁ = q(q+1)` and `θ₃ = −(q+1)`**.
   Equivalently the indicator `1_S` is **orthogonal to the `(q−1)`-eigenspace** of the ambient
   graph, and *every* walk count is a closed two-exponential formula:
   ```
   w_k := 1_Sᵀ A_W^k 1_S = (N²/v)·θ₁^k + (N(v−N)/v)·θ₃^k           (all k ≥ 0).
   ```
   At `(7,3)`: `a = 225/4`, `b = 0`, `c = 375/4`, and `w = 150, 2400, 182400, 9830400, 553574400`
   for `k = 0..4`. **This is the sharpest "structural" statement available and it is *automatically*
   satisfied** — the whole cut spectrum is a function of `(q,m)` alone. **FAILED as an exclusion.**

2. **PROVED + VERIFIED (Thm Q — the 4-cycle count is a line-histogram statistic.)** For `G = W[S]`
   ```
   c₄ = Σ_{j=0}^{2m} n_j · C(j,2)·C(2m−j,2) ,
   ```
   where `n_j` = number of **non-isotropic** lines meeting `S` in `j` points (so `n_j = n_{2m−j}`).
   Reason: for non-collinear `x,y ∈ S` the common neighbours are exactly the `q+1` points of the
   non-isotropic line `(xy)^⊥`. At `m = 3`: `c₄ = 6(n₂+n₄) + 9n₃ = 12n₂ + 9n₃`.
   **VERIFIED** on all 8 witnesses `(7,2)`, `(7,4)×6`, `(5,3)`.

3. **PROVED (Thm R — the 4th spectral moment and `D` are the *same* invariant).** At `(7,3)`
   ```
   c₄ = 6·K₄ − 9450        ⟺        Σ_{i≥2} λ_i⁴ = 24·K₄ − 28936 = 4c₄ + 8864 ,
   ```
   hence, with PROOF8's `D = 17246775 + 7K₄`,
   ```
   D = 17246775 + 7·(Σ_{i≥2}λ_i⁴ + 28936)/24 .
   ```
   **The spectrum determines `D`.** Consequently PROOF8's two "independent axes" (spectrum vs.
   plane-4-sets) are one axis, and the *sharpened* 4th-moment window is
   ```
   45272 ≤ Σ_{i≥2} λ_i⁴ ≤ 75992        (was [36164, 244064] in PROOF8)
   ⟺  K₄ ∈ [3092, 4372]  ⟺  D ∈ [17268419, 17277379] .
   ```
   New necessary integrality condition: **`Σ_{i≥2}λ_i⁴ ≡ 8 (mod 24)`** (forced by the geometry).

4. **PROVED/VERIFIED (Thm S — integrality of the multiplicities does *not* exclude).** An explicit
   **all-integer-eigenvalue, integer-multiplicity** multiset of 149 numbers in `[−8,6]` satisfies
   *all* moment conditions **and** the sharpened window **and** `Σλ⁴ ≡ 8 (mod 24)`:
   ```
   λ = −6 (×32), −1 (×22), 0 (×38), 1 (×25), 4 (×1), 5 (×17), 6 (×14)   [+ λ₁ = 16, simple]
   Σλ = −16,  Σλ² = 2144,  Σλ³ = −1696,  Σλ⁴ = 70544
   ⟹ c₄ = 15420,  K₄ = 4145,  D = 17275790,  tr A⁴ = 136080
   ```
   and there is an **explicit ghost** `(n₀,…,n₆) = (231,134,10,1700,10,134,231)` realising exactly
   `K₄ = 4145` and `c₄ = 15420`. A randomized exact search produced **40 distinct** such
   integer-multiplicity solutions (`K₄ ∈ [3423, 3836]` and more). **FAILED as an exclusion —
   definitively so**, since integer eigenvalues are the extreme case of algebraic integers and
   Galois stability is then trivial.

5. **VERIFIED (Thm S′, dual consistency).** The implied block-graph spectrum
   `spec(C) = {21} ∪ {λ+5 : λ ∈ cert} ∪ {(−3)^{250+mult(−8)}}` reproduces the two
   geometrically forced values `p₂(C) = 8400`, `p₃(C) = 50400` **for any `mult(−8)`** — the dual
   imposes no condition on the `A`-spectrum beyond moments 1–2. **FAILED as an exclusion.**

6. **NO CONTRADICTION FOUND. Nothing here refutes Q9.1 either way.** The value of this note is
   (a) Thm O — an exact, general, previously unstated structural identity (the cut sees only two
   eigenvalues), (b) Thm Q — a new exact formula tying the 4-cycle count to the non-isotropic line
   histogram, (c) Thm R — proof that the spectral and the `D`-route are *the same route*, with the
   4th-moment window **shrunk by a factor 6.4** (`[45272,75992]` vs `[36164,244064]`), and (d) a
   complete, exact **negative** answer to the integrality question.

---

## 1. Setup

`W(3,q)`: `v = (q+1)(q²+1)` points, `q(q+1)`-regular collinearity graph `W`, spectrum
`q(q+1)¹, (q−1)^{v−1−ν}, (−(q+1))^ν` (`q=7`: `56¹, 6²²⁴, (−8)¹⁷⁵`). `S` an `m`-ovoid,
`N = |S| = m(q²+1)`, `G = W[S]`, `d = (q+1)(m−1)`.
At `(q,m) = (7,3)`: `v = 400`, `N = 150`, `d = 16`, `e = 1200`, `t = 400`, `NL = q²(q²+1) = 2450`.
Facts used from `K1523`/PROOF8: `G[S]` is `(q+1)(m−1)`-regular; `G[N(p)] = (q+1)K_{m−1}`; every edge
lies in exactly one triangle (at `m=3`); `λ_min ≥ −(q+1)` (hard, `A+(q+1)I = BBᵀ`);
`−8 ≤ λ_i ≤ 6` for `i ≥ 2` (interlacing); `Σ_{i≥2}λ_i = −16`, `Σλ_i² = 2144`, `Σλ_i³ = −1696`;
`Σ_{i≥2}λ_i⁴ = 4c₄ + 8864`; polarity `n_j = n_{2m−j}` on non-isotropic lines.

---

## 2. Thm O — the equitable partition `{S, S̄}` — PROVED + VERIFIED

**O1 (combinatorial input, forced).** For `x ∉ S` the `q+1` isotropic lines through `x` each carry
exactly `m` points of `S` and meet only in `x ∉ S`, so
```
|N_W(x) ∩ S| = (q+1)m   (x ∉ S),        |N_W(x) ∩ S| = d = (q+1)(m−1)   (x ∈ S).
```
Hence `{S, S̄}` is an **equitable partition** of `W` with quotient
`Q = [[d, θ₁−d], [(q+1)m, θ₁−(q+1)m]]`, `θ₁ = q(q+1)`.

**O2 (the quotient eigenvalues are ambient).** `tr Q = θ₁ + d − (q+1)m = θ₁ − (q+1) = θ₁ + θ₃`
and `det Q = d(θ₁−(q+1)m) − (θ₁−d)(q+1)m = θ₁d − d(q+1)m − θ₁(q+1)m + d(q+1)m = θ₁(d − (q+1)m)
= θ₁·θ₃` (since `d − (q+1)m = (q+1)(m−1) − (q+1)m = −(q+1) = θ₃`). So the characteristic
polynomial of `Q` is `(x−θ₁)(x−θ₃)`:
```
spec(Q) = { q(q+1), −(q+1) } .
```
**VERIFIED**: `(7,3)`-shape `Q = [[16,40],[24,32]]` → `{56,−8}`; `(7,2)`: `[[8,48],[16,40]]` → `{56,−8}`;
`(7,4)`: `[[24,32],[32,24]]` → `{56,−8}`; `(5,3)`: `[[12,18],[18,12]]` → `{30,−6}`; `(5,? )` etc.
All 8 witnesses give exactly the ambient pair (machine eigenvalues, `1e-9`).

**O3 (`1_S ⊥ V_{q−1}`).** Write `a = ‖P_{θ₁}1_S‖²`, `b = ‖P_{θ₂}1_S‖²`, `c = ‖P_{θ₃}1_S‖²`
(`θ₂ = q−1`). Since the ambient eigenspaces are orthogonal and span everything,
```
a + b + c = N ,     θ₁a + θ₂b + θ₃c = w₁ = 2e = N d ,     θ₁²a + θ₂²b + θ₃²c = w₂ .
```
The `3×3` Vandermonde matrix is nonsingular, so `(a,b,c)` is *determined*. The combinatorial value of
`w₂` is also determined: `w₂ = Σ_x |N_W(x)∩S|² = N d² + (v−N)((q+1)m)²` by O1. Now check that
```
(a,b,c) = ( N²/v ,  0 ,  N(v−N)/v )
```
satisfies all three (using `N/v = m/(q+1)`, `v = (q+1)(q²+1)`, `N = m(q²+1)`):
* eq 1: `N²/v + N − N²/v = N` ✓.
* eq 2: `θ₁N²/v + θ₃(N−N²/v) = (q+1)[qN²/v − N + N²/v] = (q+1)[(q+1)N²/v − N]
  = (q+1)N[(q+1)N/v − 1] = (q+1)N(m−1) = Nd` ✓.
* eq 3: `θ₁²N²/v + θ₃²(N−N²/v) = (q+1)²[q²N²/v + N − N²/v] = (q+1)²N[1 + (q²−1)N/v]
  = (q+1)²N[1 + (q−1)m]`, and the combinatorial value is
  `(q+1)²[Nd² + (v−N)m²·... ] = (q+1)²[N(m−1)² + (v−N)m²] = (q+1)²[vm² + N(1−2m)]
  = (q+1)²(q²+1)[m²(q+1) + m − 2m²] = (q+1)²(q²+1)[m²(q−1) + m] = (q+1)²N[1+(q−1)m]` ✓.
Uniqueness gives **`b = 0`**, i.e.

> **`1_S` is orthogonal to the `(q−1)`-eigenspace of the ambient graph, for every `m`-ovoid of
> `W(3,q)` and every `m ≥ 2`.**

**O4 (all walk counts).** With `b = 0`, `A_W^k` acting on the `2`-dimensional span of
`{1_S, P₋1_S}` is closed, giving for every `k ≥ 0`
```
w_k = 1_Sᵀ A_W^k 1_S = (N²/v) θ₁^k + (N(v−N)/v) θ₃^k .
```
**VERIFIED exactly (integers both sides)** on all 8 witnesses for `k = 0..4`. At `(7,3)`:

| `k` | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| `w_k` | 150 | 2400 | 182400 | 9830400 | 553574400 |
| `= (225/4)56^k + (375/4)(−8)^k` | 150 | 2400 | 182400 | 9830400 | 553574400 |

Witness cross-checks: `(7,2)` `a = 25, c = 75`, `w = 100, 800, 83200, 4352000, 246169600`;
`(5,3)` `a = c = 39`, `w = 78, 936, 36504, 1044576, 31640544`; `(7,4)` `a = c = 100`,
`w = 200, 4800, 320000, 17510400, 983859200`. All match `N²/v` and `N(v−N)/v` **exactly**.

**O5 (why this is useless as a lever — FAILED).** O3/O4 say the *entire* walk-count sequence of the
cut, hence every spectral quantity of `S` **as seen from the ambient**, is a function of `(q,m)`
only. There is no arrangement information in it. This is precisely the Godsil–McKay-type content for
this problem: an `m`-ovoid is a *design* (a "tight" subset), so it is spectrally invisible to the
ambient in the strongest possible sense — exactly two eigenvalues, both ambient. Any exclusion must
come from *inside* `G` (its own spectrum) or from the arrangement statistics (`n_j`, `K₄`), which is
where §§3–5 go.

---

## 3. Thm Q — `c₄` is a non-isotropic-line statistic — PROVED + VERIFIED

**Q1.** For `x ≁ y` in `W(3,q)`, the common neighbours of `x,y` are exactly the points of the line
`(xy)^⊥ = perp(x) ∩ perp(y)` (a *non*-isotropic line, `q+1` points, an independent set). So for
`x,y ∈ S` non-collinear, `c_{xy} = |S ∩ (xy)^⊥|`.

**Q2.** `c₄ := Σ_{x<y, x≁y} C(c_{xy},2)`. Group the pairs by their own line `xy`: a non-isotropic
line `M` carries `C(j_M,2)` pairs of `S`, and each such pair `{x,y}` has `(xy)^⊥ = M^⊥` with
`|S ∩ M^⊥| = 2m − j_M` (polarity identity, `K1520` Thm A). Therefore
```
c₄ = Σ_{M non-isotropic} C(j_M,2)·C(2m − j_M,2) = Σ_j n_j C(j,2) C(2m−j,2) .
```
At `m = 2`: coefficients `0,0,1,0,0` ⟹ `c₄ = n₂`. At `m = 3`: `0,0,6,9,6,0,0` ⟹
`c₄ = 6(n₂+n₄) + 9n₃`. At `m = 4`: `c₄ = 15n₂+30n₃+36n₄+30n₅+15n₆ = 30n₂+60n₃+36n₄`.

**Q3 (VERIFIED, exact, all 8 witnesses).** `c₄` computed *directly* from the graph (all `C(N,2)`
pairs, common-neighbour count restricted to `S`, restricted to non-adjacent pairs) equals the
formula:

| witness | `q,m` | `n_j` | `c₄` direct | `c₄` formula |
|---|---|---|---|---|
| `m2_run_csp` | 7,2 | `{0:388,1:548,2:578,3:548,4:388}` | 578 | **578** ✓ |
| `P1+P2` | 7,4 | `{0:24,1:114,2:272,3:302,4:1026,5:302,6:272,7:114,8:24}` | 63216 | **63216** ✓ |
| `P1+P3` | 7,4 | `{0:28,1:112,2:240,3:384,4:922,…}` | 63432 | **63432** ✓ |
| `P1+P4` | 7,4 | `{0:110,2:100,3:640,4:750,…}` | 68400 | **68400** ✓ |
| `P2+P3`, `P2+P4`, `P3+P4` | 7,4 | (as above) | 68400 / 63432 / 63216 | ✓ |
| `m3_q5` | 5,3 | `{0:23,1:56,2:154,3:184,4:154,5:56,6:23}` | 3504 | **3504** ✓ |

(`(5,3)` reproduces PROOF8's `C₄ = 3504` — the definition `c₄ = ΣC(c_{xy},2)` is the same one, and
the `m = 3` formula `6(154+154) + 9·184 = 1848+1656 = 3504` ✓.)

---

## 4. Thm R — the 4th moment *is* `D`; the window shrinks by 6.4× — PROVED

**R1.** `tr A⁴ = Σ_{i,j}(A²)_{ij}² = Nd² + 2Σ_{x<y}c_{xy} + 4c₄ = 74400 + 4c₄` at `(7,3)`
(using `Σ_{x<y}c_{xy} = Σ_z C(d_z,2) = 18000`, forced by regularity). With `λ₁ = 16`:
```
Σ_{i≥2} λ_i⁴ = 74400 + 4c₄ − 16⁴ = 4c₄ + 8864 .
```

**R2 (the bridge).** PROOF8 Thm M: `K₄ = 2625 + 6n₀ + n₁`. Insert the ghost parametrisation
`n₂ = 2625 − 9n₀ − 4n₁`, `n₃ = NL − 2(n₀+n₁+n₂)` into Q2's `m=3` form:
```
c₄ = 12n₂ + 9n₃ = 12(2625−9n₀−4n₁) + 9(2450 − 2n₀ − 2n₁ − 2n₂)
   = 6300 + 36n₀ + 6n₁ = 6·K₄ − 9450 .
```
Hence
```
Σ_{i≥2}λ_i⁴ = 4(6K₄ − 9450) + 8864 = 24K₄ − 28936 ,
D = 17246775 + 7K₄ = 17246775 + 7(Σ_{i≥2}λ_i⁴ + 28936)/24 .
```
**VERIFIED**: `c₄ = 6K₄ − 9450` and `Σλ⁴ = 24K₄ − 28936` hold on **all 1279** integer ghosts of the
`(7,3)` ghost family (`integrality.json: D_ghost`).

**R3 (sharpened window).** Enumerating the whole integer ghost family `(n₀,n₁)` (PROOF8) and
pushing it through R2:
```
K₄ ∈ [3092, 4372]  ⟹  c₄ ∈ [9102, 16782]  ⟹  45272 ≤ Σ_{i≥2}λ_i⁴ ≤ 75992 .
```
The old PROOF8 window was `[36164, 244064]` — **6.4× wider on each side**; the lower end moves up by
`9108` and the upper end down by `168072`. **This is a new proved necessary condition**:
`Σ_{i≥2}λ_i⁴ ≥ 45272` and `Σ_{i≥2}λ_i⁴ ≤ 75992` for any 3-ovoid of `W(3,7)`.

**R4 (new integrality condition).** Since `Σλ⁴ = 24K₄ − 28936`,
```
Σ_{i≥2} λ_i⁴ ≡ −28936 ≡ 8 (mod 24) .
```
Equivalently `c₄ ≡ 0 (mod 6)` (from `c₄ = 6K₄ − 9450`), and `4 | Σλ⁴ − 8864` (i.e. `c₄ ∈ ℤ`). Both
are *automatically* true for a real object (they are derived from it); they are genuine
**necessary integrality conditions on the spectrum**, and every certificate below is checked
against them.

**R5 (consequence for the research programme).** PROOF8 §0 items (4) and (7) were presented as two
independent axes (spectral moments vs. the `D`-window). R2 shows they are **the same axis**:
the 4th moment of `G` and `D` are affinely equivalent. Combining them can never produce an
exclusion that one of them does not already produce. **FAILED (as a way of *combining* two routes) —
but a real sharpening of the single route.**

---

## 5. Thm S — integrality of the multiplicities — PROVED certificate, **no exclusion**

**S1 (what integrality really allows).** The eigenvalues of `G` are algebraic integers, the multiset
is Galois-stable, and each eigenvalue has an integer multiplicity. The *strongest* form of the
constraint is therefore: `char poly ∈ ℤ[x]`, i.e. the multiset is `Σ_i m_i ·(roots of f_i)` with
`f_i` monic irreducible in `ℤ[x]` and `m_i ∈ ℤ_{≥1}`. The extreme case is **all eigenvalues
integers with integer multiplicities**; if that is feasible, *every* integrality requirement is
satisfied. It is feasible.

**S2 (explicit certificate — all integers, all multiplicities integers).**
```
λ₁ = 16 (simple, 16-regular)  and  x_j = multiplicity of eigenvalue j:
   j :   −6  −1   0   1   4   5   6        (all other j: 0)
  x_j:   32  22  38  25   1  17  14        Σ x_j = 149
```
Exact checks (`integrality.py:check_multiset`, integer arithmetic):
```
Σ_j j x_j = −16 ✓     Σ_j j² x_j = 2144 ✓     Σ_j j³ x_j = −1696 ✓
Σ_j j⁴ x_j = 70544   ⟹ c₄ = (70544−8864)/4 = 15420 ∈ [9102,16782] ✓
                     ⟹ K₄ = (70544+28936)/24 = 4145 ∈ [3092,4372] ✓
                     ⟹ D = 17246775 + 7·4145 = 17275790 ∈ [17268419,17277379] ✓
                     ⟹ tr A⁴ = 16⁴ + 70544 = 136080 = 74400 + 4·15420 ✓
Σλ⁴ ≡ 8 (mod 24) ✓   all λ ∈ [−8,6] ✓   λ₁ = 16 simple ✓
```
**S3 (matching ghost — the certificate is not merely spectrally but *arrangement*-consistent).**
`K₄ = 4145` is realised by the ghost
`(n₀,…,n₆) = (231, 134, 10, 1700, 10, 134, 231)`:
`Σn_j = 2450 ✓`, `ΣC(j,2)n_j = 9975 = P₂ ✓`, `n_j = n_{6−j} ✓`,
`K₄ = 15·231 + 5·134 + 10 = 3465+670+10 = 4145 ✓`, `c₄ = 12·10 + 9·1700 = 15420 ✓`.
So the *spectral* data and the *arrangement* data of `(7,3)` are **jointly** realised by one
integer point.

**S4 (abundance — the search).** Solving `Σ j u_j = −16`, `Σ j³u_j = −1696` exactly (4167 integer
solutions in the box used) and completing each by an exact assignment of `Σ j²s_j = 2144` with
`s_j ≥ |u_j|`, `s_j ≡ u_j (2)`, `Σs_j ≤ 149` gives **40 distinct integer-multiplicity multisets**
with `Σλ⁴` in the sharpened window and `≡ 8 (mod 24)`: 39 distinct `K₄` values in `[3423, 3935]`,
`Σλ⁴ ∈ [53216, 65504]`.
The feasible set is **not** a thin sliver — it is a large integer family.

**S5 (dual consistency — VERIFIED).** `C = BᵀB − 3I` has
`spec(C) = {21} ∪ {λ_i+5 : i ≥ 2, λ_i ≠ −8} ∪ {(−3)^{250+mult(−8)}}`. For the certificate
(`mult(−8) = 0`, so `mult(−3) = 250`):
```
p₂(C) = 21² + Σ_{λ≠−8}(λ+5)² + 250·9 = 441 + 5709 + 2250 = 8400 = 2·e(C) ✓
p₃(C) = 21³ + Σ_{λ≠−8}(λ+5)³ − 250·27 = 9261 + 47889 − 6750 = 50400 = 6·8400 ✓
```
where `8400 = Σ_{p∈S} C(8,3)` is the number of **concurrent** block triples, and the GQ axiom (three
pairwise meeting isotropic lines are concurrent; verified: the block graph of the `(5,3)` witness has
`1560` triangles, *all* concurrent, `p₂ = 2340`, `p₃ = 9360`) shows these are the *only* block
triangles. The two values are `mult(−8)`-independent, so the dual adds **no** condition on the
`A`-spectrum beyond moments 1–2. **FAILED as an exclusion.**

**S6 (verdict).** *Integrality of the multiplicities changes nothing.* Fractional multiplicities can
indeed be perturbed — much more: they can be replaced by integers with all eigenvalues integers,
while staying inside every proved window and inside a realisable ghost. The lemma "a graph's
spectrum has integer multiplicities" therefore has **no** separating power at `(7,3)`.

---

## 6. Calibration (all machine-checked)

| witness | `q,m` | `N` | `a=‖P₅₆1_S‖²` | `b=‖P₆1_S‖²` | `c=‖P₋₈1_S‖²` | `Q` | `w_identity` | `c₄` | Thm Q | Thm O |
|---|---|---|---|---|---|---|---|---|---|---|
| `m2_run_csp` | 7,2 | 100 | 25 | `5e−29` | 75 | `[[8,48],[16,40]]`→`{56,−8}` | ✓ `k≤4` | 578 | ✓ | ✓ |
| `P1+P2` | 7,4 | 200 | 100 | `1e−28` | 100 | `[[24,32],[32,24]]`→`{56,−8}` | ✓ | 63216 | ✓ | ✓ |
| `P1+P3` | 7,4 | 200 | 100 | `2e−28` | 100 | idem | ✓ | 63432 | ✓ | ✓ |
| `P1+P4` | 7,4 | 200 | 100 | `1e−28` | 100 | idem | ✓ | 68400 | ✓ | ✓ |
| `P2+P3` | 7,4 | 200 | 100 | `2e−28` | 100 | idem | ✓ | 68400 | ✓ | ✓ |
| `P2+P4` | 7,4 | 200 | 100 | `1e−28` | 100 | idem | ✓ | 63432 | ✓ | ✓ |
| `P3+P4` | 7,4 | 200 | 100 | `1e−28` | 100 | idem | ✓ | 63216 | ✓ | ✓ |
| `m3_q5` | 5,3 | 78 | 39 | `7e−29` | 39 | `[[12,18],[18,12]]`→`{30,−6}` | ✓ | 3504 | ✓ | ✓ |

`b = 0` in every case (float residue `≤ 2·10⁻²⁸`; the exact value is `0` by O3).
`(5,3)` block graph: `b = 156`, `15`-regular, `p₂ = 2340`, `1560` triangles, all concurrent,
`p₃ = 9360` ✓. The `(7,3)` quantities predicted by the same machinery: `a = 225/4`, `c = 375/4`,
`w = (150, 2400, 182400, 9830400, 553574400)`, block graph `21`-regular on `400` vertices,
`p₂ = 8400`, `p₃ = 50400`.

---

## 7. What failed, stated as failed

| lever | verdict | why |
|---|---|---|
| **Integer multiplicities (ILP)** | **FAILED** | explicit all-integer certificate (§5 S2), 40 distinct solutions, and an explicit matching ghost (§5 S3) |
| **Galois stability / `char poly ∈ ℤ[x]`** | **FAILED** | the certificate has integer eigenvalues ⟹ trivially Galois-stable |
| **`Σλ⁴` integrality (`≡ 0 mod 4`, `≡ 8 mod 24`)** | **FAILED** | automatically satisfied by every ghost (R2), and by the certificate |
| **Equitable partition / `1_S ⊥ V₆`** | **FAILED** | Thm O: forced by the design, no arrangement information |
| **Dual block graph `p₂, p₃, mult(−3)`** | **FAILED** | `mult(−8)`-independent; reproduces `8400, 50400` identically |
| **Combining spectrum with `D`** | **FAILED (structurally)** | Thm R: they are affinely *equivalent* invariants |
| **Sharper 4th-moment window** | **PARTIAL** | `[36164,244064] → [45272,75992]`, a 6.4× shrink, but not empty; the certificate sits inside |

**Honest bottom line.** Every constraint derived here — the exact equitable-partition identity, the
new 4-cycle/line-histogram formula, the sharpened 4th-moment window, the `mod 24` integrality
condition, integer multiplicities, Galois stability, and the dual block-graph moments — is satisfied
**simultaneously and exactly** by an all-integer-eigenvalue spectrum together with an explicit
integer ghost `(n_j)`. **Q9.1 is not settled by these methods.** The remaining gap is the same as
before, now located more sharply: any proof must produce `Σ_{i≥2}λ_i⁴ < 45272` or `> 75992`
(or equivalently `K₄ ∉ [3092,4372]`, `D ∉ [17268419,17277379]`), and the present certificate shows
that *nothing spectral, integral or design-theoretic at the level of moments 1–4 can do that*.

---

## 8. Files

| file | role |
|---|---|
| `integrality.py` | Thm O (equitable partition, `a,b,c`, walk counts, quotient); Thm Q (`c₄` direct vs. formula); ILP certificate + exact randomized search; ghost scan (`K₄`, `c₄`, `Σλ⁴` windows); dual block graph calibration |
| `integrality.json` | all outputs (all 8 witnesses, certificate, 40 solutions, ghost scan, dual check) |
| `show.py` | compact dump of `integrality.json` |
| `run_stdout.txt` | console log of `integrality.py` |
| `PROOF9.md` | this note |

Witness sources (read-only, unmodified): `independent_ladder37/witnesses.json`,
`independent_m4_construct/four_ovoids.json`, `independent_theory4/m3_q5.json`; model and
`Board`/`induced` reused read-only from `independent_m3_arrangement/arrangement.py`.

No git commit/push, no PDF/HTML, no `__pycache__`/`.exe` left behind, total < 3 MB.
