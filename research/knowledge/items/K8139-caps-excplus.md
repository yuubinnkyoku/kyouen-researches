---
id: K8139
title: CAPS 対角閾値の上側片側閉包全称定理 — 定理EXC⁺ (t_d(d) ≤ ⌈x(d)⌉ すなわち E(d) < 1 が ∀d ≥ 28 で無条件成立。Exc⁺ = {d: t_d = ⌊x⌋+2} = ∅、E>1 型例外は不発生、例外はすべて E<0 型。EW(4) の上側フリンジ閉じ込めを全称否定へ昇格。CF (K8118) の γ < 0 が予想した Exc⁺ = ∅ を証明確定。Region-B サンドイッチ (log R = M+ρ の Θ(d⁻³) スラック分解、MVT+項別テイラー+中点則 EM 境界) が本体。系: E(d) ∈ [−(C_l+KE/d⁸)/d, 1−{x(d)})、limsup E = 1 は不変)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, asymptotics, number-theory, verification]
aliases: [caps-excplus, theorem-excplus]
relations:
- type: extends
  target: K8135
  note: 定理EW(4) は「t_d = ⌊x⌋+2 ⟹ {x} ≥ 1−(C_u+KE/d⁸)/d」という上側フリンジへの閉じ込めだった。EXC⁺ は [A] s > 2/d でその対偶を使い、[B] s ≤ 2/d を Region-B チェーン (本項目の本体) で否定し、フリンジが空であることを全称証明。EW(1) の3値集合は実質2値集合 {⌊x⌋, ⌊x⌋+1} に縮小。EW(2) の上側 1+(C_u+KE/d⁸)/d は 1−{x} < 1 に強化。
- type: extends
  target: K8134
  note: EU (K8134 §4) のピース構成 (S₄+xtail、log1p_hi、logm1_hi、Φ_hi/Φ_lo、b/a 恒等式) を M(u_lo) ≤ pA+pB でそのまま再利用。EU チェーンの O(1/d²) 損失をすべて除去した Θ(d⁻³) スラックの Region-B サンドイッチが新規部分。
- type: related
  target: K8118
  note: 定理CF (T(d) = αd+β+γ/d+O(d⁻²)、γ < 0) から予想されていた「E>1 型例外ゼロ (Exc⁺ = ∅)」を証明確定。γ の全称定数追跡は不要で、d·R₃⁺ ≤ −17/50 の相対マージン一定化で十分。数値: sup d·R₃⁺ = −0.3546 @ d=28 → −0.4277 (d→∞) は CF の γ と整合。
- type: related
  target: K8129
  note: NL + EW で確定済みの limsup E = 1 は本定理で不変 (Weyl: {x}→0 部分列で E ≤ s → 1 なので上界は sup として sharp)。osc E = 1 ちょうど・E の (0,1) 種密も不変。
artifact:
  path: research/experiments/caps-excplus-20261230/
  kind: experiment-kit
  entry: README.md
  contents:
  - scripts/excplus_derive.py
  - scripts/verify_excplus.py
  - output/constants_excplus.json
  - output/derive_run.log
  - output/verify_excplus.json
  - output/verify_run.log
  - MANIFEST.sha256
---

# 定理EXC⁺ (upper one-sided closure, Exc⁺ = ∅)

## 主張

e を真のオイラー数、v := e−1、β(v) := (1+3v−6v²)/(2v)、x(d) := 2(e−1)d + β(e)、
t_d(d) := min{t ≥ 3 : I_d(t) < 0}、E(d) := t_d(d) − x(d)、s(d) := ⌈x(d)⌉ − x(d) ∈ (0,1)。
このとき **∀ 整数 d ≥ 28: t_d(d) ≤ ⌈x(d)⌉**。すなわち:

- **E(d) < 1 が無条件成立** (EW(2) の上側 1+(C_u+KE/d⁸)/d を 1−{x} < 1 に強化)。
- **Exc⁺ = {d : t_d = ⌊x⌋+2} = ∅**: E>1 型例外は不発生。例外はすべて E<0 型
  (t_d = ⌊x⌋)。EW(1) の3値集合は実質 {⌊x⌋, ⌊x⌋+1} の2値。
- 系: E(d) ∈ [−(C_l+KE/d⁸)/d, 1−{x(d)}) (下側は EW(3)/(4a)、上側が本定理)。
- limsup E = 1 は不変 (Weyl、{x}→0 部分列で E ≤ s → 1)。上界は sup として sharp。

CF (K8118) の γ < 0 が予想した「例外は片側のみ」を全称証明で確定。

## 証明構造 (3ケース、s = 1−{x} ∈ (0,1))

- **[A] s > 2/d**: C_u+KE/28⁸ < 2 (ゲート E1、初等) より 2/d ≥ (C_u+KE/d⁸)/d。
  {x} < 1−2/d で EW(4) の対偶 + EW(1) (K8135) ⟹ t_d ≤ ⌊x⌋+1 = ⌈x⌉。
- **[B] s ≤ 2/d**: t* := ⌈x⌉ ∈ [x, x+2/d]。Region-B チェーン (v = v_true):
  f_d(t*) ≤ R₃⁺ − s − eps ≤ −c₀/d − s − eps < 0
  (ゲート Gmain: d·R₃⁺ ≤ −c₀ = −17/50; s > 0 は x の超越性、eps > 0 は初等)
  ⟹ (T) 系 (K8098): t_d ≤ t* = ⌈x⌉。
- eps ≤ KE/d⁹ チェーンは不要 (eps > 0 のみ)。EW(3) でなく **EW(4) の対偶**を使うことで
  下側条件が不要になり、窓は W = 2/d に単純化。

### Region-B サンドイッチ (本体、スラック Θ(d⁻³))

log R(t) = M(u) + ρ(t) の厳密分解 (u = t−1、M(u) = c·log(b/a) + Φ(b) − Φ(a)、
b = cu+1/2、a = (d−2)u−1/2、ρ = 中点則 EM 剰余)。t ∈ [x, x+W] で:

1. M(u*) ≤ M(u_lo) + W·sup M′ (MVT)
2. sup M′ ≤ RBsup (M′ は厳密公式、項別テイラー (L1)/(L2) + 各項の単調端点評価)
3. M(u_lo) ≤ pA + pB (EU と同一ピース: S₄+xtail、log1p_hi、logm1_hi、Φ_hi/Φ_lo、b/a 恒等式)
4. ρ(t*) ≤ Em₃ = c/(24 b_lo²) (中点則 per-k Lagrange 境界)

L̄₃ = pA+pB+W·RBsup+Em₃、δ₃ = L̄₃−1、inner₃ = v+(1+v)(δ₃+δ₃²/(2(1−δ₃)))
(e = 1+v_true 正確、e^δ 境界 (L7) は **δ ∈ [0,1) のみ**成立 → Gd0/Gd で両側ゲート)、
R₃⁺ = 2B(x+W)·inner₃ − (x−1)。EU チェーンの O(1/d²) 損失をすべて除去した
Θ(d⁻³) スラックが、s ≤ 2/d の狭い窓で −c₀/d の一定相対マージンを可能にする。

## ゲート・検証

- derive 24/24 PASS (173 秒、sympy 厳密分数、y 展開+ボックス判定は boxuniform と同一機構):
  factor>0 ×18 (strict) + E1 + Gd0 (δ₃≥0) + Gd (δ₃<1, strict) + Gd1b (d·δ₃≤7/10)
  + G1c3 (lim d·δ₃ = (2v+1)/(4v) 記号恒等式) + Gmain (d·R₃⁺ ≤ −17/50、101 y 係数)。
- verify 7/7 PASS (独立実装、sympy 不使用): V1 定数、V2 e-bracket、V3 配管 (厳密 Fraction
  等価)、V4 サンドイッチ意味論 (1533 点、worst margin 2.07e−12、違反 0)、V5 ゲート意味論
  (28 点)、V6 厳密整数インスタンス (I_d(⌈x⌉) < 0 を d ∈ {28,40,100,278,500,1000,1547,3000}、
  例外 278/1547 は floor 型)、V7 ピース補題 (L1)–(L7)・b/a 恒等式・M′ 公式。
- 数値: sup d·R₃⁺ = −0.3546 @ d=28 → −0.4277 (d→∞、CF の γ と整合)、
  d·δ₃ ≤ 0.6839、lim d·δ₃ = (2v+1)/(4v)。

## 本セッションで見つかった・修正したバグ (検証器の健全性向上)

1. (L7) e^δ ≤ 1+δ+δ²/(2(1−δ)) は δ < 0 では不成立 (δ=−1 で反例)。δ₃ ≥ 0 を
   ゲート Gd0 として本体に追加、検証器の (L7) チェックも δ ∈ [0,1) に制限。
2. b/a 恒等式チェックで c/(c−1) が int/int の float64 除算になる問題 (mp.mpf 化)。
3. M′ 数値チェックの中心差分誤差 1.7e−20 > 許容 1e−30 (mp.diff に変更、誤差 1e−59)。
4. termsf_of の id(P) キャッシュの GC による id 再利用 → 強参照で修正。
5. float スキャンの d^99 オーバーフロー → ピースごと評価に変更。

## 残る課題

1. 下側の鏡像 (Exc⁻ の構造): E<0 型例外の発生条件・密度 (CF の θ* ∈ (0.364, 0.831) の
   挟まり撃を縮める第3次解析)。
2. C_u の d 依存縮小 (EW(2) 上側の定数改善、機械的)。
3. Region-B サンドイッチの下側版 (f_d の下界) を使った t_d ≥ ⌊x⌋ の直接証明
   (EW(4a) の C_l を真の θ* に近づける可能性)。

## ステータス

- 11×11 空盤 UNKNOWN 不変、verdicts 不消費。
- check.py / build.py 未実行 (scheduled task 環境、PC 到達不可)。
