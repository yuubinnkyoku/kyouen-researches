# caps-excplus — Theorem EXC⁺: Exc⁺ = ∅ (upper one-sided closure, universal)

**Date**: 2026-12-30 · **Lane**: fast lane · **Status**: proved (universal, unconditional)
**Extends**: K8135 (Theorem EW) · **Reuses pieces of**: K8134 (EU kit) · **Confirms**: K8118 CF prediction γ < 0
**Kit**: `scripts/excplus_derive.py` (derivation + 24 exact gates, 24/24 PASS, 173 s),
`scripts/verify_excplus.py` (independent verifier, 7/7 PASS, sympy-free).

## Theorem EXC⁺

Let e be the true Euler number, v := e−1, β(v) = (1+3v−6v²)/(2v), x(d) = 2(e−1)d + β(e),
t_d(d) = min{t ≥ 3 : I_d(t) < 0} (K8118 diagonal axis, (N)-normalized),
E(d) = t_d(d) − x(d), s(d) = ⌈x(d)⌉ − x(d) = 1 − {x(d)} ∈ (0,1).

**For all integers d ≥ 28: t_d(d) ≤ ⌈x(d)⌉.** Equivalently E(d) < 1 unconditionally;
Exc⁺ = {d : t_d = ⌊x⌋+2} = ∅. Every exception is E<0 type (t_d = ⌊x⌋).
Corollary: E(d) ∈ [−(C_l+KE/d⁸)/d, 1−{x(d)}) for all d ≥ 28 (lower side = K8135 EW(3)).
limsup E = 1 survives (Weyl: {x(d)} → 0 along a subsequence gives E ≤ s → 1), so the
upper bound is sharp as a sup; only the *excess* E > 1 is now excluded universally.

This promotes the upper fringe of Theorem EW (K8135): EW(4) said
t_d = ⌊x⌋+2 ⟹ {x} ≥ 1−(C_u+KE/d⁸)/d (containment); the new chain shows the
complementary region s ≤ 2/d never produces ⌊x⌋+2 either, so the fringe is empty.

## Proof structure (3 cases on s = 1−{x} ∈ (0,1))

- **[A] s > 2/d**: {x} < 1−2/d ≤ 1−(C_u+KE/d⁸)/d (elementary: C_u+KE/28⁸ < 2, gate E1)
  ⟹ by EW(4) contrapositive + EW(1) (K8135): t_d ≤ ⌊x⌋+1 = ⌈x⌉. *(cited machinery)*
- **[B] s ≤ 2/d**: t* := ⌈x⌉ ∈ [x, x+2/d]. Region-B chain (this kit, v = v_true):
  f_d(t*) = 2B(R−1) − (t*−1) − eps ≤ 2B(x+W)·inner₃ − (x−1) − s − eps
  = R₃⁺ − s − eps ≤ −c₀/d − s − eps < 0
  (gate Gmain: d·R₃⁺ ≤ −c₀ = −17/50; s > 0 by transcendence of x — x is a nonconstant
  rational function of e, hence transcendental, so {x} ∈ (0,1) and s > 0; eps > 0 elementary)
  ⟹ (T) closure (K8098): t_d ≤ t* = ⌈x⌉.
- W = 2/d; the eps ≤ KE/d⁹ chain is *not needed* (eps > 0 suffices), and using the
  EW(4) contrapositive instead of EW(3) removes all lower-side conditions.

### Region-B sandwich for log R on the window t ∈ [x, x+W]

Exact decomposition log R(t) = M(u) + ρ(t), u = t−1:
M(u) = c·log(b/a) + Φ(b) − Φ(a), b = cu+1/2, a = (d−2)u−1/2, Φ(m) = (m+c)log(1+c/m) − c,
ρ = difference of the two midpoint-rule EM remainders.

1. M(u*) ≤ M(u_lo) + W·sup M′ (MVT, u_lo = x−1, u* ≤ u_lo+W).
2. sup M′ ≤ RBsup: M′(u) = c·log(1+c/b) − (d−2)·log(1+c/a) is exact; termwise Taylor
   (L1)/(L2) with each term's sup at its monotone endpoint (c^k/b^j decreasing → u_lo,
   −c^k/a^j increasing → u_top).
3. M(u_lo) ≤ pA + pB: same piece lemmas as the EU kit (K8134 §4): S₄+xtail (L4),
   log1p_hi (L1), logm1_hi (L3), Φ_hi/Φ_lo (L5), and the identity b/a = (c/(c−1))(1+1/P₁)/(1−1/P₂) (L8).
4. ρ(t*) ≤ Em₃ = c/(24 b_lo²): per-k Lagrange bound (L6)
   R_k = log k − ∫_{k−1/2}^{k+1/2} log ∈ [1/(24(k+1/2)²), 1/(24(k−1/2)²)].

L̄₃ = pA+pB+W·RBsup+Em₃, δ₃ = L̄₃−1 (slack Θ(d⁻³): all O(1/d²) losses of the EU chain removed),
inner₃ = v+(1+v)(δ₃+δ₃²/(2(1−δ₃))) (e = 1+v_true exact; e^δ bound (L7) valid for δ ∈ [0,1),
**both sides gated**: Gd0 δ₃ ≥ 0, Gd δ₃ < 1), R₃⁺ = 2B(x+W)·inner₃ − (x−1).

## Piece lemmas (elementary, hand proofs)

- **(L1)** log(1+z) ≤ z − z²/2 + z³/3 for z ≥ 0. *Proof*: alternating series with
  decreasing terms; remainder −z⁴/4+z⁵/5−… < 0. ∎
- **(L2)** log(1+z) ≥ z − z²/2 + z³/3 − z⁴/4 for z ≥ 0. *Proof*: same series,
  remainder +z⁵/5−z⁶/6+… > 0. ∎
- **(L3)** −log(1−z) ≤ z(2−z)/(2(1−z)) for 0 < z < 1. *Proof*: −log(1−z) = Σ z^k/k;
  z(2−z)/(2(1−z)) = Σ_{k≥1} z^k/2 + Σ_{k≥2} z^k/2 dominates termwise (1/k ≤ 1/2 for k ≥ 2,
  and the k=1 terms agree). ∎
- **(L4)** S₄+xtail ≥ −log(1−1/c) for c > 1, S₄ = Σ_{k≤4}(−1)^k/(k c^k),
  xtail = c^{−5}/(5(1−1/c)). *Proof*: alternating series with decreasing magnitudes;
  S₄+xtail is a partial sum ending past a negative term, hence below the limit. ∎
- **(L5)** Φ_lo ≤ Φ ≤ Φ_hi for 0 < c/m < 1, where Φ(m) = Σ_{j≥2}(−1)^j c^j/((j−1)j m^{j−1})
  (alternating, decreasing magnitudes); Φ_hi truncates after a positive term,
  Φ_lo replaces the last negative term by a larger-magnitude one (−c⁵/(8m⁴) ≤ −c⁵/(20m⁴)). ∎
- **(L6)** Midpoint rule per-k Lagrange bound: R_k = log k − ∫_{k−1/2}^{k+1/2}log u du
  satisfies R_k ∈ [1/(24(k+1/2)²), 1/(24(k−1/2)²)]. *Proof*: standard midpoint EM
  remainder applied to log on [k−1/2, k+1/2] with f″(u) = −1/u² and monotonicity. ∎
- **(L7)** e^δ ≤ 1+δ+δ²/(2(1−δ)) **for δ ∈ [0,1) only**. *Proof*: e^δ = Σ δ^k/k! and
  k! ≥ 2 for k ≥ 2 give e^δ ≤ 1+δ+(δ²/2)Σ_{k≥2}δ^{k−2} = 1+δ+δ²/(2(1−δ)).
  (For δ < 0 the claim is false in general, e.g. δ = −1: e^{−1} > 1−1+1/4; this is why
  the chain gates δ₃ ≥ 0 via Gd0.) ∎
- **(L8)** b/a = (c/(c−1))(1+1/P₁)/(1−1/P₂), P₁ = 2cu, P₂ = 2(d−2)u, c = d−1.
  *Proof*: direct algebra; c−1 = d−2. ∎
- **(L9)** M′(u) = c·log(1+c/b) − (d−2)·log(1+c/a). *Proof*: differentiate
  M(u) = c·log(b/a) + Φ(b) − Φ(a); Φ′(m) = log(1+c/m) and b′ = c, a′ = d−2. ∎

## Gates (bivariate, exact rationals; method identical to caps-boxuniform kit)

d = 28+y substitution, per-coefficient v-box check via magnitude → Taylor → Sturm.

| # | gate | content |
|---|------|---------|
| 1–18 | factor>0 (strict) | d, d−1, d−2, v, 2v, XN, ULN, ALN, BLN, ATN, BTN, P1N, P2N, P2Nm, XWd, UWd, ALN−2vc, BLN−2vc, XN−2v(3d+1) — positivity of every denominator/subexpression used |
| 19 | E1 | C_u + KE/28⁸ < 2 (so 2/d ≥ (C_u+KE/d⁸)/d for d ≥ 28; EW(4) applies on [A]) |
| 20 | Gd0 | δ₃ ≥ 0 (NL3−DL3 ≥ 0; required by (L7)) |
| 21 | Gd | δ₃ < 1 (strict; required by (L7)) |
| 22 | Gd1b | d·δ₃ ≤ 7/10 (K₃) |
| 23 | G1c3 | lim d·δ₃ = (2v+1)/(4v) (symbolic identity, y-expansion) |
| 24 | Gmain | d·R₃⁺ ≤ −17/50 on {d ≥ 28} × v-box (101 y-coefficients, all nonneg by magnitude) |

**Result: 24/24 PASS** (`output/derive_run.log`, `output/constants_excplus.json`).

## Independent verification (`verify_excplus.py`, sympy-free, stdlib+Fraction+mpmath)

| check | content | result |
|-------|---------|--------|
| V1 | constants recomputed (c₀, K₃, C_u, KE, e-bracket, VLO/VHI), E1, 24/24 gates in JSON | PASS |
| V2 | e ∈ (S₄₀₀, S₄₀₀+402/(401·401!)) ⊂ (S₁₀₀, S₁₀₀+102/(101·101!)) ⟹ v_true ∈ [VLO,VHI] | PASS |
| V3 | plumbing: 9 sample points, exact Fraction equality against an independent implementation | PASS |
| V4 | semantics: 1533 sandwich points, worst margin L̄₃−logR = 2.07e−12; RBsup−supM′ = 6.78e−9; Em₃−ρ = 2.83e−14 (0 violations) | PASS |
| V5 | gate semantics: 28 (d,v) points: d·R₃⁺ ≤ −17/50, 0 ≤ δ₃ < 1, d·δ₃ ≤ 7/10, 14 factors > 0 | PASS |
| V6 | exact instances: I_d(⌈x⌉) < 0 at d ∈ {28,40,100,278,500,1000,1547,3000} (exact integers, up to 40307 digits); exceptions 278, 1547 confirmed floor-type | PASS |
| V7 | piece lemmas (L1)–(L7) spot checks, b/a identity, M′ formula (mp.diff) | PASS |

**Result: 7/7 PASS** (`output/verify_run.log`, `output/verify_excplus.json`).

## Numerical picture (sanity, not part of the proof)

sup d·R₃⁺ = −0.3546 at d = 28 → −0.4277 (d→∞, matches the CF constant γ of K8118);
d·δ₃ ≤ 0.6839 with lim d·δ₃ = (2v+1)/(4v) ≈ 0.6839 (G1c3).

## Files

- `scripts/excplus_derive.py` — derivation + 24 gates (sympy exact rationals)
- `scripts/verify_excplus.py` — independent verifier (no sympy)
- `output/constants_excplus.json` — constants, scan, samples, 24 gate records
- `output/derive_run.log`, `output/verify_run.log` — run logs
- `output/verify_excplus.json` — 7 verification records
- `MANIFEST.sha256`

## Standard disclosure

- 11×11 空盤は UNKNOWN 不変（本キットはそれに依存しない）。verdicts は不消費。
- check.py / build.py は未実行（PC 到達不可のため）。
- 本成果は全称定理として主張: 証明は有限個の厳密ゲート（Sturm/正係数）と引用済み
  機構 ((N), (T), EW(1)/(4)) のみに依存し、有限実験やヒューリスティックは含まない。
  V4/V5/V6/V7 は独立検証（数値・厳密整数）であり、証明の本体は derive の 24 ゲート。
