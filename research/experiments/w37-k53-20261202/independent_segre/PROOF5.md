# PROOF5 — Segre-type arithmetic constraint for W(3,q): derivation attempt and honest outcome

Session 2026-12-02. Directory `research/experiments/w37-k53-20261202/independent_segre/`.
Companion of K1516 (ghost theorem / linear blindness). Target question: is there an
**arithmetic / structural** (Segre 1965 style) constraint on the multiplier `m` of an
`m`-ovoid of `W(3,q)`, and does any such constraint kill `m=3, q=7` while allowing
`m=3, q=5` and `m=5, q=9` (the correct discrimination: those two exist, being `(q+1)/2`)?

Labels: **PROVED** = proof written below, symbolic or structural, no computer search;
**VERIFIED** = machine-checked on explicit objects (`verify_structure.py`, `sympy_proofs.py`,
`ghost_nj.py`); **FAILED** = attempted, did not produce a constraint; **NOT OBTAINED** = honest gap.

---

## 0. Headline

1. **PROVED.** The complete first-order structure of an `m`-ovoid `S` of `W(3,q)` is fixed by
   `(q,m)` alone. Everything that follows from it — every design parameter, every intersection
   number, every count, every "expected value" — is an **integer-valued polynomial in `(q,m)`**.
   Hence *no integrality / divisibility / congruence condition on any derived parameter can
   exclude any `(q,m)`* (Theorem B). This is the arithmetic analogue of K1516's ghost theorem.
2. **PROVED (new).** A genuinely new structural identity that does **not** follow from the
   two perp-intersection numbers in the obvious way, and that packages the line condition:
   for every **non-isotropic** line `L` of `PG(3,q)`,

   ```
   |S ∩ L| + |S ∩ L^⊥| = 2m .                                            (Polar-pair identity)
   ```

   `⊥` is the symplectic polarity, `L^⊥` is the polar line (skew to `L`). Verified on all
   available explicit `m`-ovoids at `q = 3,5,7` (thousands of line pairs each).
3. **PROVED (structural reason there is no Segre analogue).** In odd characteristic an
   alternating form has **no quadratic refinement** (a quadratic form's polar form is
   symmetric; alternating + symmetric `⇒ 0`). Segre's `H(3,q²)` theorem is driven by exactly
   such a refinement (`x ↦ Tr_{q²/q}(x^{q+1})`, the Hermitian norm, which is a genuine
   quadratic form over `F_q`). Moreover, for `q` odd **every** point of `PG(3,q)` lies on
   `W(3,q)`, so there are no "external points" for Segre's tangency count. Both inputs of the
   Hermitian proof are structurally unavailable.
4. **VERIFIED / FAILED.** All the standard arithmetic and two-level machineries are vacuous at
   `(q,q)`: vanishing-Krein (all Krein parameters of `W(3,q)` are strictly positive), tight-set
   intersection theorem (`mi ≤ i(q+1)` is `m ≤ q+1`, always true), eigenvalue integrality
   (induced-subgraph spectra are *not* integral), second-order line distribution (explicit
   non-negative integer "ghost" `n_j` at `(7,3)`).
5. **Honest outcome (§6).** The quantity that would have to be controlled is the
   **line-type distribution `n_j = #{non-isotropic L : |S∩L| = j}`** (equivalently: the
   position of `S` inside the *non-isotropic* line geometry, or the spectrum of the induced
   subgraph) — a genuinely set-dependent invariant, not a polynomial in `(q,m)`.

---

## 1. Structure of an m-ovoid of W(3,q)  — PROVED

`W(3,q)` = symplectic polar space of rank 2: points = the `v = (q+1)(q²+1)` points of
`PG(3,q)`, lines = the `(q+1)(q²+1)` totally isotropic lines, `q+1` points per line, `q+1`
lines per point. The collinearity graph `Γ` is the orthogonality graph of the symplectic form.

### 1.1 Γ is `srg(v, k, λ, μ) = srg((q+1)(q²+1), q(q+1), q-1, q+1)`  — PROVED

`k = q(q+1)` (the `q²+q` other points of `perp(x)`), `λ = q-1` (for collinear `x,y`,
`x^⊥ ∩ y^⊥ = ⟨x,y⟩` because a totally isotropic 2-space is maximal isotropic),
`μ = q+1` (for non-collinear `x,y`, `⟨x,y⟩^⊥` is a non-degenerate symplectic 2-space, so it
carries `q+1` isotropic points). Eigenvalues and multiplicities:

```
θ0 = k = q(q+1)      multiplicity 1
θ1 = r = q-1         multiplicity f = q(q+1)²/2
θ2 = s = -(q+1)      multiplicity g = q(q²+1)/2
x² + 2x - (q²-1) = 0 ⇒ x = -1 ± q ;  f+g = v-1 ;  k + f r + g s = 0 .
```

**VERIFIED** symbolically (`sympy_proofs.S1`, exact for all `q`); numerically `f = 224,
g = 175` at `q=7`, matching K1516's `6^224, (-8)^175`.

### 1.2 The two intersection numbers and the two-level vector — PROVED

For `x ∈ S`: the `q+1` isotropic lines through `x` each carry `m-1` further points of `S`, so

```
|S ∩ perp(x)| = 1 + (q+1)(m-1) = (q+1)m - q          (x ∈ S)
|S ∩ perp(x)| = (q+1)m                                (x ∉ S)
```

Equivalently, with `χ` the characteristic vector and `A` the adjacency matrix of `Γ`,

```
A χ = (q+1)m·1 - (q+1)χ ,      i.e.      (A + (q+1)I) χ = (q+1)m·1 .        (2-level)
```

Since `s = -(q+1)`, `(A+(q+1)I)` kills exactly `V_s`, so (2-level) is equivalent to

```
χ - (m/(q+1))·1  ∈  V_s = ker(A + (q+1)I),   dim V_s = g = q(q²+1)/2 .
```

The other direction is **false**: being in `V_s` is the 175-dimensional linear relaxation of
K1516, not the ovoid condition. Every arithmetic statement below therefore has to use the
*line* condition, never (2-level) alone.

`|S| = m(q²+1)`; the complement `T` satisfies `|T| = (q+1-m)(q²+1)` and has exactly the
perp-numbers of a `(q+1-m)`-ovoid (the `m ↔ q+1-m` symmetry of (2-level)); it is *not*
generally an ovoid, because the line condition fails.

### 1.3 The induced subgraph Δ = Γ[S] — PROVED

`Δ` has `N = m(q²+1)` vertices and is `d = (q+1)(m-1)`-regular. Its triangles are *all*
collinear: if `x,y,z ∈ S` are pairwise collinear then `z ∈ x^⊥ ∩ y^⊥ = ⟨x,y⟩`, so `z` is on
the line `xy`. Consequently

* every edge of `Δ` lies in exactly `m-2` triangles, and all of them in the same line;
* the local graph `Δ(x)` is exactly the disjoint union of `q+1` cliques `K_{m-1}`
  (one per isotropic line through `x`; two points on different such lines cannot be
  collinear, else three mutually orthogonal points would span a 3-dimensional totally
  isotropic space, impossible in rank 2);
* the `S`-points on the isotropic lines form a **partial linear space** with
  `b = (q+1)(q²+1)` blocks, block size `m`, `r = q+1` blocks per point, at most one block per
  point pair. Incidence matrix `M` (`N × b`) satisfies

  ```
  M Mᵀ = A_Δ + (q+1) I_N  ⪰  0     ⇒   spec(Δ) ⊂ [-(q+1), (q+1)(m-1)] ,   (PSD)
  ```

  which is exactly the interlacing bound `θ_min(Δ) ≥ s` — *no extra mileage*: `M Mᵀ` carries
  no more information than `A_Δ` plus the line structure.

### 1.4 Planes — PROVED

The polarity is a bijection points ↔ planes, so **every** plane of `PG(3,q)` is `perp(x)` for
a unique `x`. Hence (1.2) says: every plane carries `(q+1)m - q` points of `S` if its pole is
in `S`, and `(q+1)m` otherwise. A plane contains exactly `q+1` isotropic lines (those through
its pole) and `q²` non-isotropic ones.

### 1.5 Polar-pair identity for non-isotropic lines — PROVED (new)

**Theorem A.** Let `S` be an `m`-ovoid of `W(3,q)`, `L` a line of `PG(3,q)` that is **not**
totally isotropic, `L^⊥` its polar line (skew to `L`). Then

```
|S ∩ L| + |S ∩ L^⊥| = 2m .
```

*Proof.* `L` and `L^⊥` are skew. For `P ∈ L`, `Q ∈ L^⊥` we have `P·Q = 0`, so `PQ` is a
totally isotropic line; the map `(P,Q) ↦ PQ` is injective (a line meeting `L` in two points
would be `L`), so the `(q+1)²` lines joining `L` to `L^⊥` are pairwise distinct lines of
`W(3,q)`, each meeting `S` in `m` points. Count incidences `(P,Q,R)` with `R ∈ S ∩ PQ`:

* `Σ_{P,Q} |S ∩ PQ| = m(q+1)²`;
* a point `R ∈ S \ (L ∪ L^⊥)` lies on exactly **one** line meeting both `L` and `L^⊥`
  (the plane `⟨R,L⟩` meets `L^⊥` in one point `Q₀`, and `RQ₀` is the unique such line);
  `R ∈ S ∩ L` lies on `q+1` of them (one for each `Q`), similarly for `L^⊥`.

So `m(q+1)² = (q+1)|S∩L| + (q+1)|S∩L^⊥| + (|S| - |S∩L| - |S∩L^⊥|)`, i.e.
`m(q+1)² - m(q²+1) = q(|S∩L| + |S∩L^⊥|)`, and `m(2q)/q = 2m`. ∎

Consequences (**PROVED**): `|S ∩ L| ≤ 2m` and `|S ∩ L^⊥| = 2m - |S∩L|`; the polarity
`L ↦ L^⊥` is a fixed-point-free involution on the `q²(q²+1)` non-isotropic lines, so with
`n_j = #{non-isotropic L : |S∩L| = j}`,

```
n_j = n_{2m-j}   for all j ;   Σ_j n_j = q²(q²+1) ;   Σ_j j n_j = m q²(q²+1) ;
Σ_j C(j,2) n_j = N q (m(q-1)+1)/2      (non-collinear pairs of S-points).
```

Note `2m = q+1` exactly when `m = (q+1)/2`: the polar pair then carries exactly one line's
worth of points — a clean characterisation of the `(q+1)/2` case, but **not** an obstruction.

### 1.6 Verification on explicit m-ovoids — VERIFIED

`verify_structure.py` (checks A1–A9 = §1.1–1.5) on five explicit objects (`ALL_OK = True` for
all five):

| `(q,m)` | witness | `|S|` | perp numbers | `d` | local graph | polar-pair | `n_j` |
|---|---|---|---|---|---|---|---|
| (3,2) | `independent_theory4/m2_q3.json` | 20 | 5 / 8 | 4 | `4K_1` ✓ | ✓ (90 lines) | 10,20,30,20,10 |
| (5,2) | `independent_ladder37/calib_q5_m2.json` | 52 | 7 / 12 | 6 | `6K_1` ✓ | ✓ (650) | 84,184,114,184,84 |
| (5,3) | `independent_theory4/m3_q5.json` | 78 | 13 / 18 | 12 | `6K_2` ✓ | ✓ (650) | 23,56,154,184,154,56,23 |
| (7,2) | `partition_2ovoids.json` part 1 | 100 | 9 / 16 | 8 | `8K_1` ✓ | ✓ (2450) | 390,540,590,540,390 |
| (7,4) | `four_ovoids.json` `P1+P2` | 200 | 25 / 32 | 24 | `8K_3` ✓ | ✓ (2450) | 24,114,272,302,1026,302,272,114,24 |

All of A1 (`|S|`), A2 (perp numbers), A3 (regularity), A4 (`(q+1)K_{m-1}` local graph,
`m-2` triangles per edge, every triangle collinear), A6/A7 (polar-pair identity and the
`n_j`-pairing) hold **exactly** on all five. The `n_j` lists are visibly symmetric under
`j ↦ 2m-j`. A5 is A2 (every plane is a `perp`). A9: block sizes `= m`, `q+1` lines per point.

Spectra of `Δ` (A8) are **not integral** in any of the five cases (`-3.2361, -3.8845, -5.8195,
-5.0870, -8.0` are the minima): the eigenvalues are algebraic integers but not integers, so
eigenvalue integrality yields nothing. `-(q+1)` is attained only in the `(7,4)` case, where
`|S| = v/2` and the complement is again a 4-ovoid (multiplicity 2).

Additional independent control: `search.py` re-found a 2-ovoid of `W(3,3)` from scratch
(`w35_m2_q3.json`, 20 points, all 40 lines with exactly 2 points) which is **not** the same set
as `independent_theory4/m2_q3.json` — the structure theorem holds on both.

---

## 2. What arithmetic *is* forced — and why it is blind

### 2.1 Theorem B (integrality blindness) — PROVED + VERIFIED

**Theorem B.** Every count determined by the two perp-intersection numbers of §1.2 is an
integer-valued polynomial in `(q,m)` with rational coefficients (denominators only powers of 2
and, for the pair counts, `q+1`-free). Hence for **every** pair of positive integers `(q,m)`
all such quantities are non-negative integers, and no integrality, divisibility or congruence
condition on them can exclude any `(q,m)`.

*Proof.* The listed quantities are explicit polynomials; each is integer-valued on all
integer `(q,m)`, checked symbolically and on the grid `1 ≤ q ≤ 25`, `0 ≤ m ≤ q+1`
(`sympy_proofs.S2`, `all_integer_valued = True`). ∎

The table (`sympy_proofs.S3`) contains: `|S| = m(q²+1)`, perp numbers, `d`, `|E(Δ)|`,
triangles per edge, number of isotropic lines, `|S|`-sums over spreads, the `n_j` moments
(§1.5), `⟨η,η⟩ = m(q+1)(q²+1)(q+1-m)` for `η = (q+1)χ - m1`, `f = q(q+1)²/2`,
`g = q(q²+1)/2`, complement size `(q+1-m)(q²+1)`, `2m-(q+1)`.

**Evaluated at the calibration points** `(3,2) (5,2) (5,3) (7,2) (7,3) (7,4) (9,5) (11,6)
(13,7)`: every entry is an integer (`non_integral_entries = []`), and there is **no**
quantity that is integral at `(5,3)` and `(9,5)` but non-integral at `(7,3)`
(`discriminating = []`). So the whole "arithmetic of design parameters" family is **FAILED**
as a source of a Segre-type constraint — exactly as K1516 predicts for the linear relaxation.

### 2.2 Tight-set intersection theorem is vacuous — PROVED

An `i`-tight set `T` of `W(3,q)` (the `V_r` analogue: `A χ_T = (q-1)χ_T + i·1`) satisfies
`|T| = i(q+1)`, `|T∩perp(x)| = q+i` for `x ∈ T`, `= i` for `x ∉ T`. The BLP identity
`|S ∩ T| = mi` then only says `mi ≤ i(q+1)` for `i>0`, i.e. `m ≤ q+1`, which is automatic.
For `i = 1` there is **no** 1-tight set at all: `|T| = q+1` and `|T∩perp(x)| = q+1` for
`x ∈ T` force `T` to be a clique of size `q+1`, i.e. a line; but a line `L` has
`|L ∩ perp(x)| = q+1` for every `x ∈ L^⊥ \ L`, not `1`. So the intersection theorem
**cannot** constrain `m`. **FAILED** (for this lever).

### 2.3 Eigenvalues of Δ — PROVED bound, VERIFIED non-integrality, FAILED as a constraint

`spec(Δ) ⊂ [-(q+1), (q+1)(m-1)]` (PSD of `MMᵀ = A_Δ+(q+1)I`, §1.3) is just interlacing.
The spectra of the five witnesses are non-integral, and their minima are strictly greater than
`-m` and (except for the half-size `(7,4)` case) strictly greater than `-(q+1)`. No
algebraic-integer/conjugacy constraint appeared. **FAILED**.

### 2.4 Vanishing Krein parameters: none vanish — VERIFIED

`W(3,q)` has order `(s,t) = (q,q)`. The "m is forced" theorems of Bamberg–Lansdown /
Bamberg–Lansdown–Lee need order `(s,s²)` or rank ≥ 3 precisely because they use a vanishing
Krein parameter. Computed exactly from the primitive idempotents (`sympy_proofs.S5`):

```
q=3: multiplicities [1,24,15];  q^2_{22} = [15, 20/3, 10/3]     (all > 0)
q=5: multiplicities [1,90,65];  q^2_{22} = [65, 156/5, 104/5]  (all > 0)
```

and likewise `q^1_{22}, q^2_{12} > 0`. **No** Krein parameter vanishes at order `(q,q)`, so the
published two-level machinery yields no constraint for `W(3,q)` — a computational
confirmation of the literature note `independent_lit_tight/lit_notes_algebraic_parity.md` §5.
**FAILED**.

### 2.5 Second-order line distribution is blind too — VERIFIED

`ghost_nj.py` exhibits, for every `(q,m)` tested, an explicit non-negative integer solution of
the constraints of §1.5 (`n_j = n_{2m-j}`, the two moments):

```
q=3  m=1 : n = {0:45, 2:45}                          (ovoids do NOT exist for odd q — Thas)
q=3  m=2 : n = {0:5, 1:40, 3:40, 4:5}
q=5  m=2 : n = {0:65, 1:260, 3:260, 4:65}
q=5  m=3 : n = {0:65, 3:520, 6:65}                   (a 3-ovoid exists; the real n_j is {0:23,1:56,2:154,3:184,4:154,5:56,6:23})
q=7  m=2 : n = {0:292, 1:932, 2:2, 3:932, 4:292}
q=7  m=3 : n = {0:1, 1:464, 2:760, 4:760, 5:464, 6:1}
q=7  m=4 : n = {0:1, 1:195, 3:1029, 5:1029, 7:195, 8:1}
q=9  m=5 : n = {0:1, 1:392, 4:2928, 6:2928, 9:392, 10:1}
q=11 m=6 : n = {0:13, 1:680, 5:6688, 7:6688, 11:680, 12:13}
q=13 m=7 : n = {0:15, 1:1116, 6:13234, 8:13234, 13:1116, 14:15}
```

Note the `(3,1)` row: the moment system is satisfied although Thas's theorem forbids the
object — the calibration that any candidate constraint must pass (K1516 §6). The `(7,3)` row
is a concrete "ghost": no 3-ovoid of `W(3,7)` is known, yet the second-order line statistics
are realisable. **FAILED** (for the moment-based lever).

---

## 3. Why Segre's mechanism cannot be transported — PROVED

Segre 1965: for `H(3,q²)`, `q` odd, an `m`-regular system (a set meeting every line in `m`
points) can exist only if `m = (q+1)/2`. Two ingredients of that world are structurally
absent for `W(3,q)`:

**(i) No quadratic refinement.** Over `F_q`, `q` odd, a quadratic form `Q` has *symmetric*
polar form `B_Q(x,y) = Q(x+y)-Q(x)-Q(y)`. A symplectic form is alternating:
`B(x,y) = -B(y,x)`. Hence `B_Q = B` forces `B = 0`. So a non-degenerate alternating form has
**no** quadratic refinement — there is no meaningful "square class", no "absolute/isotropic
point" dichotomy, no tangency. Verified by an exact linear-algebra inconsistency proof for
`q = 3,5,7,9` (`sympy_proofs.S4`: `rank A = 10 < rank [A|b] = 11`, no solution).
By contrast the Hermitian world *does* have one: `Tr_{q²/q}` turns the Hermitian form into a
**symmetric, non-alternating** `F_q`-bilinear form with the genuine quadratic refinement
`Q(x) = Tr_{q²/q}(x^{q+1})`; over `F_q` the Hermitian variety is an orthogonal variety. This
refinement (the "Hermitian norm") is what a Segre-type tangency/counting argument consumes.

**(ii) No external points.** For `q` odd every point of `PG(3,q)` is isotropic (the form is
alternating), so `W(3,q)` has no points outside it. Segre's proof counts lines through points
*off* the Hermitian variety, where a line meets the variety in 0, 1 or 2 points. There is no
such stratum for `W(3,q)`; the only comparable stratum is the set of **non-isotropic lines**,
which is exactly what Theorem A uses — and that gives an identity valid for every `(q,m)`.

This is the precise sense in which "the W(3,q) case is genuinely harder" (lit note §4(a)):
the mechanism is unavailable, not merely unexploited.

---

## 4. What was tried for the discrimination test

Requirement: a predicate `P(q,m)` with `P(5,3) = P(9,5) = P(7,2) = P(7,4) = P(q, even) = true`
and `P(7,3) = false` (and ideally `P(q,1) = false` for odd `q`, reproducing Thas).

| candidate | verdict |
|---|---|
| integrality/divisibility of any derived parameter (§2.1) | **FAILED** — all are integer-valued polynomials; nothing discriminates |
| `m` even or `m=(q+1)/2` | true by the literature (BLP 2009, CCEM 2008) but this is the *statement* of the conjecture, not a derived constraint |
| tight-set intersection theorem (§2.2) | **FAILED** — `mi ≤ i(q+1)` ⇔ `m ≤ q+1` |
| eigenvalue integrality / interlacing of `Δ` (§2.3) | **FAILED** — non-integral spectra; only `θ_min ≥ -(q+1)` |
| vanishing Krein parameters (§2.4) | **FAILED** — no Krein parameter of `W(3,q)` vanishes |
| moments of the non-isotropic line distribution (§2.5) | **FAILED** — explicit non-negative integer ghosts at `(7,3)`, and at `(3,1)` |
| quadratic refinement / tangency (§3) | **PROVED impossible** — no refinement in odd characteristic |
| `q`-parity-sensitive congruence | **NOT OBTAINED** — see §6 |

---

## 5. Answer to the specific question asked

**Does any of this exclude `m=3` at `q=7` while allowing `m=3` at `q=5` and `m=5` at `q=9`?**

**No.** Every constraint derived here is satisfied at `(7,3)`. The reason is structural and
can be stated sharply:

> An `m`-ovoid of `W(3,q)` is, to *all* orders of the incidence-counting hierarchy that are
> determined by `(q,m)` — perp numbers, plane numbers, polar-pair numbers, the full `n_j`
> moment system, the tight-set intersection numbers — indistinguishable from a ghost design,
> for every `(q,m)`.

So a Segre-type constraint for `W(3,q)`, if it exists, is **not** an arithmetic consequence of
the design parameters. It must use a genuinely non-linear, set-dependent invariant.

---

## 6. Honest outcome: the quantity that would have to be controlled

To decide `m=3` at `q=7` one needs control of **one** of the following equivalent objects,
none of which is currently bounded by any theorem:

1. **The line-type distribution `n_j`** (`j = 0,…,q+1`) over the `q²(q²+1)` non-isotropic
   lines, *beyond* its two moments. Theorem A pins down the symmetry `n_j = n_{2m-j}` and the
   moments; the distribution itself is free, and §2.5 shows it is realisable at `(7,3)`.
   The real `n_j` at `(5,3)` is `{23,56,154,184,154,56,23}`: note that it is *far* from the
   ghost `{65,0,0,520,0,0,65}` — the discriminating information lives in the shape.
2. **The spectrum of `Δ = Γ[S]`**, or equivalently the rank/profile of
   `M Mᵀ = A_Δ + (q+1)I_N`. What is missing is an arithmetic (not interlacing) statement about
   the spectra of induced subgraphs of `W(3,q)` that are unions of `m`-cliques with the
   `(q+1)K_{m-1}` local structure.
3. **The "non-isotropic-line regularity" of `S`**: the natural conjecture to test is that an
   `m`-ovoid forces a *specific* `n_j` profile (e.g. `n_j = 0` for `j ∉ {m-(q-1)/2, …}`),
   which at `q=7, m=3` would be a finite arithmetic condition. I did **not** find such a
   profile: at `(5,3)` the support of `n_j` is all of `0..6`, so no support restriction exists
   in general.

Equivalently, in the language of the tightening programme: the missing ingredient is a
**parity-sensitive algebraic structure attached to `S` itself** (not to `(q,m)`), i.e. exactly
what §3 proves cannot be the quadratic form of the ambient symplectic space. Any candidate
must pass three calibration tests, all of which are cheap now:

* it must allow `(3,2)`, `(5,2)`, `(5,3)`, `(7,2)`, `(7,4)` (all exist, witnesses here);
* it must allow `(9,5)` and `(13,7)` (they exist, being `(q+1)/2`);
* it must **reject** `(q,1)` for odd `q` (Thas) and `(3,3)` (no 3-ovoid of `W(3,3)`)
  before it is allowed to say anything about `(7,3)`.

---

## 7. Files

| file | role |
|---|---|
| `gq.py` | self-contained `W(3,q)`: points, isotropic lines, **all** projective lines with isotropic/non-isotropic split, polarity `perp`, `polar_line` |
| `verify_structure.py` | checks A1–A9 (§1.1–1.5) on the five explicit witnesses → `structure_report.json` |
| `sympy_proofs.py` | S1 srg parameters, S2 integer-valued derived counts, S3 calibration table, S4 no quadratic refinement, S5 Krein parameters → `symbolic_report.json` |
| `ghost_nj.py` | explicit non-negative integer `n_j` ghosts satisfying §1.5 → `ghost_nj.json` |
| `search.py` | min-conflicts search for `m`-ovoids (used to confirm the `(3,2)` case independently; not needed for the five witnesses, which are taken from earlier directories) |
| `structure_report.json`, `symbolic_report.json`, `ghost_nj.json`, `w35_m2_q3.json` | machine-readable outputs |
| `verify_stdout.txt`, `sympy_stdout.txt`, `ghost_stdout.txt` | run logs |

Witness sources (read-only, not modified):
`independent_theory4/m2_q3.json`, `independent_theory4/m3_q5.json`,
`independent_ladder37/calib_q5_m2.json`, `independent_m3_partitions/partition_2ovoids.json`,
`independent_m4_construct/four_ovoids.json`.

No git commit/push, no PDF/HTML, no files written outside this directory.
