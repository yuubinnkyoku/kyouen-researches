# independent audit 107 — K1524 (Thm O/Q/R/S) + K1518 §5 (4-ovoid orbits)

Date 2026-12-02. Directory `research/experiments/w37-k53-20261202/independent_audit107/`.
**Fresh code** (`audit107.py` = geometry / brute force, `audit107_arith.py` = symbolic + integer arithmetic).
No file of the audited work is imported. Inputs are raw data only:
`independent_ladder37/w37_board.txt` (400 lines × 8 points), `independent_ladder37/witnesses.json`
(`m2_run_csp`), `independent_m4_construct/four_ovoids.json` (6 4-ovoids).

## 0. Geometry rebuilt from the raw line system (my own axiom checks)

| check | result |
|---|---|
| points / lines / line width | 400 / 400 / {8} |
| point degrees | {8} |
| distinct lines | 400 |
| pairs on >1 line | 0 |
| line pairs meeting in ≥2 points | 0 |
| adjacency spectrum (numpy, exact-looking) | `56¹, 6²²⁴, (−8)¹⁷⁵` (deg 56) ⇒ the board really is `W(3,7)` |
| non-isotropic lines (:= common-neighbour set of a non-adjacent pair) | **2450**, all of size 8 |

The 2450 figure is derived, not assumed: `C(400,2) − 400·56/2 = 68600` non-collinear pairs, `/C(8,2) = 28`.

## 1. PASS/FAIL table (my numbers)

| # | claim | verdict | my numbers |
|---|---|---|---|
| 1a | `{S,S̄}` equitable, quotient eigenvalues exactly `{q(q+1), −(q+1)}` | **PASS** | all 7 witnesses: `A 1_S = d·1_S + (q+1)m·1_{S^c}` with `d = f_in`, `f_out` below; quotient `[[16,40],[24,32]]→{56,−8}` (m=3), `[[8,48],[16,40]]→{56,−8}` (m=2), `[[24,32],[32,24]]→{56,−8}` (m=4) — eigenvalues computed by hand from the two row values, `tr = 48 = 56−8`, `det = −448` |
| 1b | `1_S ⊥ (q−1)=6`-eigenspace, i.e. `A 1_S = −8·1_S + 64(N/v)·1` | **PASS** | `(A+8I)1_S` is a **constant vector** on all 7 witnesses, constant = `64N/v` = 16 / 24 / 32 for (7,2)/(7,3-shape)/(7,4); and `(A−56I)(A+8I)1_S = 0` componentwise (all 400 entries exactly 0) — the latter annihilates `V_56 ⊕ V_{−8}` only, so it *is* `P_6 1_S = 0` |
| 1c | `w_k = (N²/v)θ₁^k + (N(v−N)/v)θ₃^k` for all k, brute force k=1..5 | **PASS** | exact integers both sides, `a = N²/v`, `c = N(v−N)/v` as `Fraction`. (7,2): `a=25, c=75`, brute force `w₁..w₅ = 800, 83200, 4352000, 246169600, 13765836800`; (7,4): `a=c=100`, `w₁..w₅ = 4800, 320000, 17510400, 983859200, 55069900800` (all exactly the formula). (7,3) is hypothetical (no witness): the formula gives `w₀..w₅ = 150, 2400, 182400, 9830400, 553574400, 30975590400` with `a=225/4, c=375/4`; the item's tuple `(150, 2400, 182400, 9830400, 553574400)` is `w₀..w₄` (index-base slip, see D2) |
| 2 | `c₄ = Σ_j n_j C(j,2)C(2m−j,2)` | **PASS as written for the audited quantity**, **FAIL if read as "#4-cycles"** | coefficients (m=3) `[0,0,6,9,6,0,0]`; direct `Σ_{x<y,x≁y}C(c_xy,2)` = 578 / 63216 / 63432 / 68400 / 68400 / 63432 / 63216 for m2/6×m4 — identical to the formula on all 7 witnesses. **But** that sum counts every 4-cycle twice (once per diagonal), see D1 |
| 3 | `c₄ = 6K₄ − 9450`, `Σλ⁴ = 24K₄ − 28936`, `D = 17246775 + 7(Σλ⁴+28936)/24` | **PASS** (symbolic + integer) | sympy: `K₄ = 15n₀+5n₁+n₂ = 2625+6n₀+n₁`, `c₄ = 12n₂+9n₃ = 36n₀+6n₁+6300`, `c₄−(6K₄−9450) = 0` identically; `Σλ⁴ = 4c₄+8864 = 144n₀+24n₁+34064 = 24K₄−28936` ✓; `D = 42n₀+7n₁+17265150 = 17246775+7K₄` ✓. Independently enumerated the whole integer ghost family: **55,089 points, K₄ ∈ [3092, 4372] with 1279 distinct values** ⇒ `Σλ⁴ ∈ [45272,75992]`, `D ∈ [17268419,17277379]` — exactly the item's windows. Both identities re-checked on min/max/certificate ghosts |
| 4 | Thm S spectrum + moments + `Σλ⁴≡8 mod 24` + ghost | **PASS** | `Σmult = 149` (plus simple 16 = 150) ✓; moments `−16, 2144, −1696, 70544` ✓ (all recomputed by integer summation); `c₄ = 15420`, `K₄ = 4145`, `D = 17275790`, `tr A⁴ = 16⁴+70544 = 136080 = 74400+4·15420` ✓; `70544 mod 24 = 8` ✓; all three inside the windows ✓. Ghost `(231,134,10,1700,10,134,231)`: `Σn = 2450` ✓, `Σjn = 7350` (= 150·49 non-isotropic lines per point) ✓, `ΣC(j,2)n = 9975` (= `C(150,2)−1200`) ✓, palindromic ✓, `K₄ = 4145`, `c₄ = 15420`, `c₄−6K₄+9450 = 0` ✓ |
| 5 | 6 4-ovoids = 3 `Sp(4,7)`-orbits, `K₄ = 12286/12322/13150`, `|Stab| = 1/1/30`, orbits 138297600/138297600/4609920 | **K₄ values + arithmetic PASS**; stabiliser orders not independently checkable here | my own `n_j` (from the 2450 lines) and `K₄ = ΣC(j,4)n_j`: P1+P2 → **12286**, P3+P4 → **12286**, P1+P3 → **12322**, P2+P4 → **12322**, P1+P4 → **13150**, P2+P3 → **13150** — exact match incl. class assignment and complement pairs. `|Sp(4,7)| = 7⁴·48·2400 = 276,595,200 = 400·2058·48·7` ✓; `|PSp| = 138,297,600`; `138,297,600/1 = 138,297,600` (A,B), `/30 = 4,609,920` (C) ✓; `Σ = 281,205,120` ✓. All 6 witnesses really do have line histogram `{4:400}`, `|S| = 200` |
| 6 | line-based invariants complement-blind: `n_j(S) = n_j(Sᶜ)`; "perp profile maps `v ↦ 392−v`" | **first part PASS, second part NOT REPRODUCED** | `n_j(S) = n_j(Sᶜ)` exactly for all 6 4-ovoids (so `K₃,K₄,K₅` and the histogram are blind) ✓. My perp-intersection counts give `{24:200, 32:200}` for both `S` and `Sᶜ` (neighbours only) and `{25:200, 32:200}` (including the point itself); the pointwise complement identity is `v ↦ 57−v` (or `56−v` neighbour-only), **not** `392−v`. See D3 |

## 2. Discrepancies, with severity

**D1 (medium — definition/label; the only real error found).** K1524 Thm Q is stated as
"**4-cycle 数**は `c₄ = Σ_j n_j C(j,2)C(2m−j,2)`", but the quantity actually computed and used
everywhere (PROOF9 `Q2: c₄ := Σ_{x<y, x≁y} C(c_xy,2)`) is **twice** the number of 4-cycles.
My brute-force count: `Σ_{x≁y}C(c_xy,2)` = 578 (m=2), 3504-equivalent 63216/63432/68400 (m=4);
the number of 4-cycles as subgraphs is 289 / 31608 / 31716 / 34200. The factor 2 is forced:
every 4-cycle has two diagonals and both are non-adjacent pairs, and I verified on all 7 witnesses
that **no K₄-minus-an-edge exists** in the collinearity graph (0 chord violations in
`Σ_{x≁y}C(c_xy,2)` ≈ 10⁵ pair checks), so each 4-cycle is counted exactly twice. Consequence: the
numeric window `c₄ ∈ [9102,16782]` is a window for the *doubled* count; the honest 4-cycle window is
`[4551, 8391]`. The bridge `c₄ = 4c₄/4` and Thm R are unaffected (they use the same convention), but
anyone quoting "c₄ = #4-cycles" is off by 2. Fix: state `c₄ := Σ_{x<y,x≁y}C(c_xy,2)` (as PROOF9
does) or halve the numbers.

**D2 (low — index base).** PROOF9 §0/§2 gives `w = 150, 2400, 182400, 9830400, 553574400` "for
`k = 0..4`", while K1524 §1 writes `w = (150, 2400, 182400, 9830400, 553574400)` under
"`w_k = ...` for all k". `w₀ = 150` is not `(N²/v)θ₁⁰+(N(v−N)/v)θ₃⁰ = 56.25+93.75 = 150`? — it is
(PASS), so only the labelling "w_k for k=1..5" vs the tuple starting at `w₀` is at risk of
misreading. Brute force was possible only on the real witnesses (m=2, m=4) and matched the formula exactly for k=1..5; for the hypothetical (7,3) object the sequence above is the formula value.

**D3 (low — unsupported parenthetical).** K1518 §5 and `independent_hemi_orbits/SUMMARY.md:26`
say the perp profile "maps `v ↦ 392−v`". I could not reproduce any profile with that map. The
complement action I measured is: for every point `P`, `|P^⊥ ∩ Sᶜ| = 57 − |P^⊥ ∩ S|` (values 25 ↔ 32),
i.e. `v ↦ 57−v` (or `v ↦ 56−v` if the point itself is excluded). The *conclusion* drawn from it
("every line-based invariant is complement-blind") is nevertheless **PASS**, verified exactly via
`n_j(S) = n_j(Sᶜ)`.

**D4 (informational).** K1524 §4 says "ランダムな厳密探索で 40 個の整数重複度スペクトル
（`K₄ ∈ [3423, 3935]`）", while PROOF9 §5 S4 says "40 distinct ... 39 distinct `K₄` values in
`[3423, 3935]`, `Σλ⁴ ∈ [53216, 65504]`". The item's own S4 text has `K₄ ∈ [3423, 3935]`; my
independent ghost-family enumeration (complete, not random) gives `K₄ ∈ [3092,4372]`, 1279 distinct
values — consistent, different statistic. No contradiction, but "40 spectra have `K₄ ∈ [3423,3935]`"
should not be read as a bound.

**D5 (informational — not auditable here).** The stabiliser orders `1/1/30` (hence the orbit sizes)
and the "`S ≅ Sᶜ` is realised by a `PSp` involution" claim need a group computation; I verified only
the arithmetic (`|Sp(4,7)|`, `|PSp|`, division by 1/1/30) and the *class assignment* by `K₄`, which is
independent evidence for 3 orbits. `g² = id` for classes A,B follows from trivial stabiliser, so
that part is consistent.

## 3. Cross-checks that increase confidence in the audited numbers

* `tr A⁴` of the induced subgraph computed two ways (`Σ_{i,j}(A²)²_{ij}` directly vs
  `Nd² + 2Σ_{x<y}c_xy + 4Σ_{x<y}C(c_xy,2)`) agree exactly on all 7 witnesses (14312 / 488064 /
  488928 / 508800).
* `Σ C(j,2) n_j = C(N,2) − Nd/2` holds on every witness (4550 for m=2, 17500 for m=4), which is the
  constraint that forces `n₂ = 2625 − 9n₀ − 4n₁` at (7,3): `15a+10b+7c+3e = 9975`, `2(a+b+c)+e = 2450`
  ⇒ `9a+4b+c = 2625`. So Thm R needs **no** geometric input beyond moments 1–2 of `n_j` — this is
  arguably a simplification of the item's own presentation (it presents R via PROOF8's `K₄`).
* Forced moments at (7,3) from the design alone (`e = 1200`, `t = 400` triangles, `d = 16`):
  `Σλ = −d = −16`, `Σλ² = 2e−d² = 2144`, `Σλ³ = 6t−d³ = −1696` — reproduces the item's moment
  data without using its code.

## 4. Verdict

Claims 1, 2 (as a formula for `Σ_{x≁y}C(c_xy,2)`), 3, 4, 5 (K₄ + arithmetic), 6 (blindness) **PASS**
with independently recomputed numbers. One genuine error of statement: **D1** (Thm Q is a
*doubled* 4-cycle count; true 4-cycle counts are 289, 1752, 31608, 31716, 34200, and the honest
window is `[4551,8391]`). No discrepancy changes the paper-level conclusions
(the 4th-moment window `[45272,75992]`, `D`-window, ghost, mod-24 condition, and the
"nothing spectral excludes a 3-ovoid" verdict all stand as computed).

Files: `audit107.py`, `audit107_arith.py`, `audit107_geometry.json`, `audit107_arithmetic.json`,
this report. No git commit/push; no PDF/HTML; no `.exe`; no `__pycache__`.

