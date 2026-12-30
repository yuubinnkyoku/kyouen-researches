---
id: K8135
title: CAPS 対角閾値の単位窓全称定理 — 定理EW (E(d) = t_d − x(d) ∈ [−(C_l+KE/d⁸)/d, 1+(C_u+KE/d⁸)/d] for ALL d ≥ 28。EU の幅2窓を幅1窓 [0,1] + O(1/d) 両側フリンジに半減。EU チェーンの「2点適用」から「4点適用」への一般化のみで導出、新規解析ゼロ。NL (K8129) と合わせ osc E = 1 ちょうど・limsup = 1・liminf = 0 が無条件に確定 (K8129 は CF+ceil 恒等式仮定の条件付きだった)。Weyl で E は (0,1) 種密。経験的例外しきい値 θ* ∈ (0.364, 0.831)、E>1 型例外は d ≤ 20000 で 0 個)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, asymptotics, number-theory, verification]
aliases: [caps-unitwin, theorem-ew]
relations:
- type: extends
  target: K8134
  note: 定理EU のチェーン (U)/(L) は窓内の全整数 t で成立するが、EU は t± = ⌈x+ε⌉/⌊x−ε⌋ の2点にしか適用しなかった。EW は t ∈ {⌊x⌋−1, ⌊x⌋, ⌊x⌋+1, ⌊x⌋+2} の4点適用で (1) 3値集合、(2) 単位窓+フリンジ、(4) 例外の片側フリンジ閉じ込めを得る。外側2点のマージンは 0.86/0.93 と大きく (W1/W2)、eps の全称処理は self-contained (C(n,k) ≥ (n/k)^k + G8b/G8e + 帰納、W3)。定数は EU と完全同一 (C_u=187/100, C_l=393/100, KE 同一)。
- type: extends
  target: K8129
  note: 定理NL (任意の整数値列で osc ≥ 1) と EW(2) を合わせて osc E = 1 ちょうど・limsup E = 1・liminf E = 0 が無条件確定。K8129 はこの結論を「CF + ⌈T(d)⌉ = t_d が全 d で成り立れば」の条件付きで述べていた (CF は剰余項の完全定数追跡なし、K8123 注記)。また K8129 の例外 d=1547 (v = −1.20e−4) を厳密整数計算で独立検証 (X3)。K8129 の「残る本命は単位窓」に対し、EW がフリンジ付き全称版を与えた。
- type: related
  target: K8118
  note: 定理CF (T(d) = αd+β+γ/d+O(d⁻²)、γ < 0) の例外予測しきい値 |γ|/d は EW(4a) の C_l/d に全称化したもの (粗いが証明付き)。経験的に真のしきい値 θ* ∈ (0.364, 0.831) (例外 max frac·d = 0.364 @ d=10091、非例外 min = 0.831 @ d=65、d ≤ 20000 で 4 例外すべて E<0 型・E>1 型 0 個)。CF の γ < 0 から予想される Exc⁺ = ∅ (t_d ≤ ⌈x⌉ 無条件) は次課題。
- type: related
  target: K8128
  note: BETA の eps ≤ KE/d⁹ に依存しない self-contained な eps 全称証明を W3 に含む (二項下界 + G8b (t−1 ≥ 3d) + G8e (β<0) + seed/帰納)。チェーン・ピース構成自体は BETA→EU の系譜。
artifact:
  path: research/experiments/caps-unitwin-20261230/
  kind: experiment-kit
  entry: README.md
  contents:
  - scripts/unitwin_derive.py
  - scripts/unitwin_verify.py
  - output/unitwin_constants.json
  - output/unitwin_derive.log
  - output/unitwin_verify.log
  - output/unitwin_verify.json
  - MANIFEST.sha256
---

# 定理EW (universal unit window with O(1/d) fringe)

## 主張

e を真のオイラー数、v := e−1、β(v) := (1+3v−6v²)/(2v)、x(d) := 2(e−1)d + β(e)、
E(d) := t_d(d) − x(d)、{x} := x − ⌊x⌋。C_u = 187/100、C_l = 393/100、
KE = 120(2+2VHI)(567/566)⁶(28/27)⁵/3⁵ (K8134 と完全同一)。このとき ∀ 整数 d ≥ 28:

```
(1) t_d(d) ∈ {⌊x⌋, ⌊x⌋+1, ⌊x⌋+2}
(2) −(C_l + KE/d⁸)/d ≤ E(d) ≤ 1 + (C_u + KE/d⁸)/d
(3) (C_l+KE/d⁸)/d < {x} < 1 − (C_u+KE/d⁸)/d ⟹ t_d = ⌈x⌉
(4) t_d = ⌊x⌋ ⟹ {x} ≤ (C_l+KE/d⁸)/d;  t_d = ⌊x⌋+2 ⟹ {x} ≥ 1 − (C_u+KE/d⁸)/d
```

系 (無条件): limsup E ≤ 1、liminf E ≥ 0。NL (K8129) と合わせ **osc E = 1 ちょうど、
limsup E = 1、liminf E = 0**。Weyl 一様分布 (α = 2(e−1) 無理) と (3) から **E は (0,1) に種密**。
E の漸近的な値域はちょうど [0,1] に確定。

## 証明の核心 (K8134 との差分のみ、全体は kit README)

EU のチェーンは窓内の全整数 t で成立:
(U) t ∈ [x, x+2): f_d(t) ≤ R⁺ − (t−x) − eps、R⁺ ≤ C_u/d
(L) t ∈ (x−2, x]: f_d(t) ≥ R⁻ + (x−t) − eps、−R⁻ ≤ C_l/d。
4点適用: (L)@⌊x⌋−1 で f_d > 0 (マージン 0.86、W1) → t_d ≥ ⌊x⌋;
(U)@⌊x⌋+2 で f_d < 0 (マージン 0.93、W2) → t_d ≤ ⌊x⌋+2;
(L)@⌊x⌋ と (U)@⌊x⌋+1 の対偶で例外の片側フリンジ閉じ込め (4)。
eps ≤ KE/d⁹ は self-contained に全称証明 (W3: C(n,k) ≥ (n/k)^k、t−1 ≥ 3d (G8b)、
分子 ≤ 2(1+VHI)d (β<0、G8e)、d=28 seed (マージン 10^106) + 帰納ステップ > 1)。
x は e の非定数有理関数なので超越数、{x} ∈ (0,1)。

## データ (X4、d ∈ [28,20000]、mpmath dps 40)

- 例外 (t_d ≠ ⌈x⌉) は 4 個 (d = 278, 1547, 5819, 10091)、すべて t_d = ⌊x⌋ 型 (E < 0)、
  frac·d ≤ 0.364 ≪ C_l = 3.93。E > 1 型は 0 個 (CF の γ < 0 と整合)。
- 真の例外しきい値 θ\* (CF の |γ| に対応) は経験的に (0.364, 0.831) に挟まれる。
- d = 1547 の E < 0 は厳密整数計算で独立確認 (X3、K8129 観察の検証)。
- 漸近フリンジ定数: lim d·R⁺ = 1.8307、lim −d·R⁻ = 3.6556 (数値)。
  証明済み C_u/C_l は真値の ~2%/~7.5% 上。フリンジは Θ(1/d) (改善不能のオーダー)。
- frac(x) 十分位はほぼ完全一様 [1997,1998,...,1997]。

## 検証 (5/5 PASS、28 秒)

X0: EU derive in-process 再実行 (34/34 ゲート・定数一致) / X1: 定数三方回帰 /
X2: 厳密整数走査 [28,300] (273 点、例外 d=278) / X3: 厳密疎点 {500,1000,1547,2000,3000} /
X4: mpmath [28,20000]。derive 9/9 ゲート (<1 秒)。

## 限界と次課題

- 主張は t_d(d) (K8118 対角軸) のみ。11×11 空盤 UNKNOWN 不変、verdicts 不消費。
- 証明は EU (K8134) のゲート・チェーンに完全依存 (X0 で再検証)。X4 は数値で証明の一部ではない。
- 次課題: (1) (4a) の C_l を真の θ\* (~0.4–0.8) に縮める第3次解析 (3変数一括ゲート)、
  (2) Exc⁺ = ∅ の証明 (E ≤ 1 の無条件化、上側第3次解析)、(3) C_u の d 依存縮小 (機械的)。
