# 2026-12-31 2345z fast lane — SCOPE CLAIM: caps m4 tail-binomial normalization (provisional K8365)

## Scope (claimed by this lane)

C2-i (beyond 非消滅) の攻略路として、差分表の beyond 領域全体を
**尾序列 (tail sequence) s_u := NumL_a(M+1+u, v) の二項変換** に帰着させる
正規化を主対象とする (provisional K8365)。

1. **Lemma TAIL-BINOMIAL (universal, hand proof + machine)**:
   p := M+1−t0 ∈ [0, M+1], n := t0+k−(M+1) とおくと
   d_k(t0, v) = Σ_{u=0}^{n} (−1)^{n−u} C(p+n, p+u) s_u。
   Pascal: D(p,n) = D(p−1,n) − D(p,n−1), D(p,0) = s_0 (= BFP-ALL 正値),
   D(0,n) = Δ^n s_0。母関数: Σ_n D(p,n)x^n = (1+x)^{−p−1} S(x/(1+x))。
   **C2 (i)–(iii) 全部が単一序列 s の性質に還元される**。
2. **Lemma TAIL-5TERM (general-u five-term identity)**:
   s_u = P_u·[4Q3'_u + 2(τ+u−1)(τ+u)Q2'_u + (τ+u)R3'_u·((M−2)v+r−u)]
   − 2t5(u) − t6(u), τ = M+1, a−1 = M(v+1)+r, c := v−r,
   P_u = Π_{j=4}^{a−1}(N_u−j) > 0 (N_u = a+c+u(v+1))。
   t5(u) = 0 ⟺ uv ≤ M−c, t6(u) = 0 ⟺ uv ≤ M−c−1 (vanishing fronts)。
3. **Conjecture COL1-POS**: Num(M+2) > (M+2)·Num(M+1) (全 v ≥ 2, a ≥ 6)
   ⟺ beyond 第1列 D(p,1) = s_1 − (p+1)s_0 が全 p ∈ [0,M+1] で正。
   有限証拠: 掃引した全 (a,v) で s_1/s_0 ≥ 493 >> M+2。
4. **Crossing census in (p,n) coordinates**: n*(p) 単調減少・
   s* = M+1+n* は各値高々2行・A > 0 (v ≥ 4) は交差なしの
   (p,n) 座標系での再定式化と n*(0) の法の探索。

## Distinction from parallel lanes

- 2300z fast lane (K8362–K8364) の次標的 (g の根の核生成則・骨格摂動) は
  **根・多項式側**。本レーンは**差分表・序列側**の正規化であり、
  データ・証明ともに独立。C2-i 全称証明は K8362/K8363/K8364 が共通して
  挙げた最優先ターゲットだが、本レーンはその「還元」を新規成果とする。

## Epistemic state (unchanged)

11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending scratch。
