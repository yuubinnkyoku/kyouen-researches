---
id: K2242
title: "不変量階梯（invariant ladder）: 曲線 γ_{d,q}(t)=(t,t²,…,t^{d−1},t^d+q(t))（deg q ≤ d−2）上の球面ゲームの禁止 2d 点組はちょうど d−1 個のモーメント不変量 (e₁,…,e_{d−1}) で特徴づけられる。球面多項式 p(t)=Σ_{j=1}^{d−1}t^{2j}+(t^d+q(t))²+Σuᵢxᵢ+w の次数 > d の係数は球面パラメータ (u₁,…,u_d,w) に依存せず、2d 相異点が共球 ⟺ p=Π(t−tᵢ) の係数比較で t^{2d−k}（k=1..d−1）が (−1)^k e_k = [k 偶なら +1] + 2q_{d−k} + Σ_{i+j=2d−k} qᵢqⱼ に一致することが必要十分。d=2 は e₁=0 のみ（放物線盤）、d=3 は e₁=0・e₂=1+2a（固定ノルム族 G₃(s₀,c) とちょうど一致）、d=4 は e₁=0・e₂=1+2q₂・e₃=−2q₁ の3不変量。帰結: 2モーメント族 G_d(s₀,c) が球面ゲームとちょうど一致するのは d=3 のみで、d≥4 の球面ゲームは追加の e₃ 以上の不変量を持つ部分族であり 2モーメント族はその envelope（幾何的には過大な禁止集合）としてなお骨格定理の適用対象。純モーメント曲線（q=0）では e₂=1 が強制され e₁=0 と矛盾するのが定理A崩壊の機構。機械検証 d=2..5 ALL PASS"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0735z-20261213/
topics: [geometry, parabola, d-dimensional, invariants, sphere-game]
aliases:
- invariant ladder for sphere games on perturbed moment curves gamma_{d,q}: forbidden 2d-point sets are characterized by exactly d-1 moment invariants (e_1,...,e_{d-1}), with coefficient formula (-1)^k e_k = [k even -> +1] + 2 q_{d-k} + sum_{i+j=2d-k} q_i q_j
- the 2-moment family G_d(s0,c) coincides exactly with the sphere game only for d=3; for d>=4 the sphere game is a subfamily with extra invariants (e_3 and above) and the 2-moment family is its envelope, still subject to the skeleton theorem
- mechanism of the collapse theorem (K2240 theorem A): for the pure moment curve q=0 forces e_2=1 which contradicts e_1=0
- machine-verified for d=2..5 (random q, all high-degree coefficients match the general formula, including q^2 contributions at d=5)
relations:
- type: extends
  target: K2240
  note: "定理A（崩壊定理）の機構の一般化: 純モーメント曲線の e₂=1 強制と e₁=0 の矛盾が、摂動曲線では d−1 個のモーメント不変量の階梯に変わる。骨格定理の適用範囲（2モーメント族=envelope）の正当化"
- type: related
  target: K2241
  note: "G₃(s₀,c) 族が d=3 の球面ゲームとちょうど一致することの証明（K2241 の走査の前提を正当化）"
- type: related
  target: K2243
  note: "d=4 では 2モーメント族 G₄(0,c) が envelope であることが K2243 の d=4 走査の解釈を規定（過大な禁止集合でも骨格定理は適用可能）"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/ddim_invariant_ladder.py
  role: verifier
  note: "不変量階梯の機械検証（d=2..5・ランダム q・全係数一致・ALL PASS）"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/invariant_ladder.log
  role: data
  note: "機械検証ログ: d=2（t³ 係数 0）、d=3（a=0,1,−5,11,7/3 で e₂=1+2a）、d=4,5（ランダム q・d=5 では q² の高次寄与 q₃² も検証）ALL PASS"
---

## 主張

曲線 γ_{d,q}(t) = (t, t², …, t^{d−1}, t^d + q(t))（deg q ≤ d−2）上の点の球面ゲームに
おいて、2d 個の相異なる点 t₁,…,t_{2d} が共球（1つの (d−1)-球面に属する）ための
必要十分条件は、d−1 個のモーメント不変量

  (−1)^k e_k(t₁,…,t_{2d}) = [k 偶なら +1] + 2·q_{d−k} + Σ_{i+j=2d−k} qᵢqⱼ
  （k = 1, …, d−1）

がすべて成立すること。ただし e_k は初等対称多項式、q(t)=Σqᵢtⁱ。

## 証明

球面多項式 p(t) = Σ_{j=1}^{d−1} t^{2j} + (t^d+q(t))² + Σᵢuᵢxᵢ(t) + w を考える。
xᵢ(t) = tⁱ（i ≤ d−1）は次数 ≤ d−1、Σuᵢxᵢ は次数 ≤ d−1、q² 部は次数 ≤ 2d−4。
よって p の次数 > d の係数は球面パラメータ (u₁,…,u_d,w) に依存しない定数で
ある。一方、2d 相異点が共球 ⟺ ある p がそれらすべてで消える ⟺（2d 点での
消滅と次数 2d・leading 1 より）p = Π(t−tᵢ)。係数比較で t^{2d−k} の係数が
上の公式に一致することが必要十分（t^{2d} は leading 1 で自動的に一致、
低次の係数は uᵢ・w で吸収される）。∎

## 帰結（階梯の構造）

- d=2: 不変量は e₁ = 0 のみ（放物線盤・K2200）。
- d=3: e₁ = 0, e₂ = 1+2a。2モーメント族 G₃(0,c)（禁止 = Σt=0 ∧ Σt²=c、
  c = −2−4a）とちょうど一致し、固定ノルム族の球面ゲーム解釈が正当化される
  （s₀ ≠ 0 は平行移動で s₀=0 に帰着）。
- d=4: e₁ = 0, e₂ = 1+2q₂, e₃ = −2q₁ の3不変量。2モーメント族 G₄(s₀,c) は
  e₃ を無視した envelope（過大な禁止集合）で、なお骨格定理の適用対象。
- 純モーメント曲線（q=0）: e₂ = 1 が強制され、e₁ = 0（Σt=0 型の対称配置）と
  矛盾。これが定理A（K2240）崩壊の機構の座標的な説明。

## 機械検証

scripts/ddim_invariant_ladder.py が d=2..5 で検証（output/invariant_ladder.log・ALL PASS）:
d=2（t³ 係数 0）、d=3（a=0,1,−5,11,7/3 で e₂=1+2a）、d=4,5（ランダム q で
全高次係数が一般公式と一致・d=5 では q² の高次寄与 q₃² も含めて検証）。

## 限界

- 命題は全称（紙証明+機械検証）。実数点の幾何（球面の実在性）は係数比較の
  必要十分性にすでに含まれる（p が存在 ⟺ 共球）。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
