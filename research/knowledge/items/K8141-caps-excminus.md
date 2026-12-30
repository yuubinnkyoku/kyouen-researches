---
id: K8141
title: CAPS 対角閾値の下側フリンジ全称精密化 — 定理EXC⁻ (t_d(d) = ⌊x(d)⌋ ⟹ {x(d)} ≤ (47/100+KE/d⁸)/d が ∀整数 d ≥ 28 で無条件成立。定理EW(3) の下側フリンジ定数 C_l = 393/100 を 8.36分の1の 47/100 に縮小し、真の例外閾値 θ* の挟まりを (0.364, 0.831) から [0.364, 0.470] に。本体は log R の下側サンドイッチ (M(u) ≥ M(u_lo) を新初等証明 Gm0 で保証: 厳密恒等式 ca−(d−2)b = −(2d−3)/2、(d−2)b²−ca² = c(d−2)u(u+2)−1/4 が項別テイラーのペアキャンセルを保持。2層ウィンドウ W₁ = 4/d → c₀₁ = 51/100、W₂ = (3/5)/d → c₀⁻ = 47/100。e^δ ≥ 1+δ+δ²/2 は δ ≥ 0 のみで成立し上側ゲート不要 — EXC⁺ の (L7) 両側制約と対照的)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, asymptotics, number-theory, verification]
aliases: [caps-excminus, theorem-excminus]
relations:
- type: extends
  target: K8135
  note: 定理EW(3) は「E(d) ≥ −(C_l+KE/d⁸)/d、すなわち t_d = ⌊x⌋ ⟹ {x} ≤ (C_l+KE/d⁸)/d」という C_l = 393/100 での閉じ込めだった。EXC⁻ は [A′] {x} > 4/d ≥ (C_l+KE/d⁸)/d で EW(3) の対偶を引用し、[B′₁]/[B′₂] {x} ≤ 4/d を2層の下側チェーン (本項目の本体) で排除して、フリンジを 47/100 に全称精密化。EW(1) の3値集合は EXC⁺ (K8139) と合わせて実質 {⌊x⌋, ⌈x⌉} の2値で、⌊x⌋ は {x} ≤ 0.47/d の狭いフリンジでのみ起こり得る。
- type: extends
  target: K8134
  note: EU (K8134 §4) のピース構成 (Φ_hi/Φ_lo、b/a 恒等式、EM per-k Lagrange 境界) を下側向けに再利用 (S₄ は正級数部分和として下界、log1p_lo/logm1_lo は (L2)/正級数、pB′ = Φ_lo(b)−Φ_hi(a))。新規は Gm0 (M′ ≤ 0 の初等証明) と下側 Elo (top k+1/2 ≤ b_lo+c、bottom k−1/2 = a(u) ≥ a_bot)。
- type: related
  target: K8118
  note: CF の γ < 0・|γ| = 0.4277 と整合: lim(−d·R₃⁻) = 0.4277、d=28 での O(1/d) 補正は EXC⁺ と対称 (γ⁻(28) ≈ −0.50 vs γ⁺(28) ≈ −0.3546、±0.073 で 0.4277 を挟む)。経験的例外4個 (d = 278/1547/5819/10091) はすべて本定理のフリンジ内 (max d·{x} = 0.3636 @ d=5819) で、θ* ∈ [0.364, 0.470] が確定。次の目標は3変数ゲートで 0.43 近傍へ。
- type: related
  target: K8139
  note: EXC⁺ の Region-B サンドイッチ (上側) の完全な下側ミラー。相違点: (i) M′ の符号が逆 (M 単調減少) で MVT 不要 — M(u) ≥ M(u_lo) を Gm0 で直接保証、スラック Θ(d⁻³) は損失ゼロ; (ii) e^δ の下側境界 e^δ ≥ 1+δ+δ²/2 は δ ≥ 0 のみで成立 (EXC⁺ は δ < 1 もゲートした)、Gd0m のみでよい; (iii) eps ≤ KE/d⁹ を定量的に引用 (EXC⁺ は eps > 0 のみで足りた)。
artifact:
  path: research/experiments/caps-excminus-20261230/
  kind: experiment-kit
  entry: README.md
  contents:
  - scripts/excminus_derive.py
  - scripts/verify_excminus.py
  - output/constants_excminus.json
  - output/derive_run.log
  - output/verify_excminus.json
  - output/verify_run.log
  - MANIFEST.sha256
---

# 定理EXC⁻ (lower fringe sharpening, 全称)

## 主張

e を真のオイラー数、v := e−1、β(v) := (1+3v−6v²)/(2v)、x(d) := 2(e−1)d + β(e)、
t_d(d) := min{t ≥ 3 : I_d(t) < 0} (K8118 対角軸、(N)正規化)、{x(d)} := x(d)−⌊x(d)⌋ ∈ (0,1)。
このとき **∀ 整数 d ≥ 28: t_d(d) = ⌊x(d)⌋ ⟹ {x(d)} ≤ (47/100 + KE/d⁸)/d**。

- 定理EW (K8135) の下側フリンジ定数 C_l = 393/100 を **47/100 に 8.36分の1**。
- 経験的例外 (d ∈ {278, 1547, 5819, 10091}、max d·{x} = 0.36354) と合わせて
  **θ* ∈ [0.364, 0.470]** (従来の挟まり (0.364, 0.831) の幅 0.467 → 0.106)。
  CF (K8118) の予想 |γ| = 0.4277 と整合 (上側乖離 9.9%)。
- EXC⁺ (K8139) と合わせて、⌊x⌋ 型例外は {x} ≤ 0.47/d の狭いフリンジでのみ可能、
  ⌊x⌋+2 型は不発生、という対角軸の例外構造が確定。

## 証明構造 ({x} ∈ (0,1) の3ケース、W₁ = 4/d、W₂ = (3/5)/d、c₀₁ = 51/100、c₀₂ = 47/100)

- **[A′] {x} > 4/d**: 4 > C_l+KE/28⁸ (ゲートE0) より {x} > (C_l+KE/d⁸)/d。
  EW(3) の対偶で t_d > ⌊x⌋ ⟹ t_d ≠ ⌊x⌋。*(引用)*
- **[B′₁] (3/5)/d < {x} ≤ 4/d**: tier-1 チェーン (窓 W₁):
  f_d(⌊x⌋) ≥ R₃⁻₁+{x}−eps > −(51/100)/d+(3/5)/d−KE/d⁹ > 0 (ゲートE1a) ⟹ t_d ≠ ⌊x⌋。
- **[B′₂] (47/100+KE/d⁸)/d < {x} ≤ (3/5)/d**: tier-2 チェーン (窓 W₂):
  f_d(⌊x⌋) ≥ R₃⁻₂+{x}−eps > 0 (ゲートGmain2) ⟹ t_d ≠ ⌊x⌋。
- 残る {x} ≤ (47/100+KE/d⁸)/d が定理のフリンジ。eps ≤ KE/d⁹ は EW-W3 から引用。

### 下側サンドイッチ (log R(t) ≥ L̲₃、t ∈ [x−W, x])

log R = M(u)+ρ(t) の厳密分解に対し、
1. **M(u) ≥ M(u_lo)**: M′ ≤ 0 を **Gm0** で初等証明 (下記)。
2. M(u_lo) ≥ pA′+pB′ (S₄ 正級数部分和、log1p_lo = (L2)、logm1_lo 正級数、
   pB′ = Φ_lo(b_lo)−Φ_hi(a_lo)、b/a 恒等式)。
3. ρ(t) ≥ Elo = c/(24(b_lo+c)²) − c/(24·a_bot²) (EM per-k Lagrange、
   top k+1/2 ≤ b_lo+c、bottom k−1/2 = a(u) ≥ a_bot)。
4. R−1 ≥ (1+v)e^{δ⁻}−1 ≥ v+(1+v)(δ⁻+δ⁻²/2) = inner₃⁻
   (**e^δ ≥ 1+δ+δ²/2 は δ ≥ 0 のみで成立、上側ゲート不要** — Gd0m のみ)。
5. B(⌊x⌋) ≥ B(x−W) ⟹ f_d(⌊x⌋) ≥ R₃⁻+{x}−eps。

### Gm0 構造 (本項目の新規本体)

M′(u) = c·log(1+c/b) − (d−2)·log(1+c/a)。(L1)/(L2) と**厳密恒等式**
(L10) c·a−(d−2)·b = −(2d−3)/2 (u 非依存)、
(L11) (d−2)·b²−c·a² = c(d−2)u(u+2)−1/4
より M′ ≤ −c(2d−3)/(2ab) + c²[c(d−2)u(u+2)−1/4]/(2a²b²) + c⁴/(3b³)
(第1・第2括弧のペアキャンセルが厳密に保持される)。窓一様化で
sup M′ ≤ Gm0UB = −c(2d−3)/(2a_lo·b_lo) + c³(d−2)u_lo(u_lo+2)/(2a_bot²b_bot²) + c⁴/(3b_bot³) ≤ 0〔ゲート〕。
d=28 で Gm0UB = −4.6e−5 (真の sup M′ = −5.9e−5)、漸近 −0.034/d²。
**注意**: 素朴な項別テイラーの端点評価はこのキャンセルを破壊して正の境界を返し失敗する
(プロトタイプで確認)。(L10)/(L11) による厳密代入が本質。
tier-2 の窓は tier-1 の部分区間なので Gm0 一つで両層をカバー。

## ゲート・検証

- derive 37/37 PASS (291秒、sympy 厳密分数、y展開+ボックス判定は boxuniform/excplus と同一機構、
  全ゲート magnitude 法で一発合格): factor>0 ×25 (strict) + E0 + E1a + E1b + Gm0 (18 y係数)
  + Gd0m ×2 (42 y係数ずつ) + Gd1bm ×2 (情報) + G1cm ×2 (lim d·δ⁻ = (2v+1)/(4v) 記号恒等式)
  + Gmain1 (d·R₃⁻₁ ≥ −51/100、87 y係数) + Gmain2 (d·R₃⁻₂ ≥ −47/100、87 y係数)。
- verify 8/8 PASS (独立実装、sympy 不使用): V1 定数 (c₀₁=51/100, c₀₂=47/100, W₁=4, W₂=3/5、
  box/KE/Clp 再計算、E0/E1a/E1b)、V2 e-bracket、V3 配管 (9点×4量、厳密 Fraction 一致)、
  V4 意味論 (3066サンドイッチ点、worst margin logR−L̲₃ = 1.04e−14、M−M(u_lo) ≥ 0、
  Gm0UB−supM′ = 3.29e−10、ρ−Elo = 3.29e−18、f−bound = 1.56e−8、δ⁻ ≥ 1.29e−4、違反0)、
  V5 ゲート意味論 (28点)、V6 厳密整数 (フリンジ超過 d ∈ {28,40,100,500,1000,3000} で
  I_d(⌊x⌋) ≥ 0、最大40303桁; 例外4個は floor 型で d·{x} ≤ 0.47、最大153882桁)、
  V7 ピース補題 ((L1),(L2),(L3′),(L4′),(L5),(L6),(L7′)、b/a 恒等式、M′ 公式、
  **(L10),(L11) の数値検証**、Gm0UB ≥ M′ 点別)、
  V8 定理スキャン (d ∈ [28,20000] 全19973整数、d·{x} > 47/100+KE/d⁸ ⟹ f_d(⌊x⌋) ≥ 0、**違反0**、
  フリンジ下の例外は既知の4個のみ、max d·{x} = 0.3635)。
- 数値: sup(−d·R₃⁻₁) = 0.50083 @ d=28 → c₀₁ = 51/100、sup(−d·R₃⁻₂) = 0.46416 @ d=28 →
  c₀⁻ = 47/100、lim(−d·R₃⁻) = 0.4277 (CF の |γ| と整合)、
  d·δ⁻ ≤ 0.6835、lim d·δ⁻ = (2v+1)/(4v) ≈ 0.6454。

## 残る課題

1. **3変数 ({x}, d, v) ゲート化**: 2層の反復は c₀₁ = 0.51 > W₂num = 0.6 の制約で
   c₀⁻ ≈ 0.464 に停滞 ({x} 依存の B 評価が無いため)。{x} をゲート変数にすると
   B(x−{x}) を直接扱え c₀⁻ → ~0.43 (予想 |γ| = 0.4277 の +2%) が見込める。
2. C_u の d 依存縮小 (EW(2) 上側、EXC⁺ の shifted-base 流体の適用)。
3. θ* の下側 (0.364) の理論化: 例外発生条件の密度・分布 (CF の γ/d 摂動構造)。

## ステータス

- 11×11 空盤 UNKNOWN 不変、verdicts 不消費。
- check.py / build.py 未実行 (scheduled task 環境、PC 到達不可)。
- K番号: 作業開始時 K8140 は空きだったが、push 直前の再取得で 10:24Z の別レーン
  (subtree cut SG certificate) に使用済みと判明 → 本項目は K8141 に再採番 (AGENTS.md 規約)。
