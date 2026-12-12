---
id: K2207
title: "3×m・q=6 定数レベルの Cesàro 帰着（補題 C・初等証明）: K2051 等分布予想 S(x) ~ c*x から C₆ = c*/2・δ(m)·m⁴ → 4000c* が従う — K2204 §定数レベルの2極限は独立予想ではなく K2051 予想の帰結。あわせて K2043 計数公式による N₆(m) の m ≤ 300001 厳密延長（出版表の3000倍・決定的全列挙）で C₆ ≈ 0.24797 ± 0.0001・c* ≈ 0.4958〜0.4963・δ₁·m⁴ = 1983.4 (m = 3×10⁵) を観測。N₆/m² は単調でなく dip を含む。独立 r₂ 因子分解法と 11 点交叉一致（開発中に3実装バグを実際に検出・修正）"
kind: proposition
status: proved
date: 2026-12-12
experiment: research/experiments/three-row-q6-supply-extend-1615z-20261212/
topics: [rectangles, asymptotics, number-theory, verification, maximal-safe, variants]
aliases: [q6 cesaro reduction, C6 constant refinement, supply equidistribution consequence, q6 supply extension 300k]
relations:
- type: depends_on
  target: K2051
  note: "帰着先: 等分布予想 S(x) ~ c*x が真なら C₆ = c*/2・δ·m⁴ → 4000c*（補題 C + K2204 の δ/δ₁ → 1）。S(N) = Θ(N) の無条件定理は本項でも入力として使用（N₆ = Θ(m²) 再導出は K2204）。"
- type: depends_on
  target: K2043
  note: "6 点円計数公式 N₆c(m) = Σ_{全座標非零解, max ≤ m−1}(m−max) を全列挙に使用。順序対セマンティクスは出版キット partA 96/96 と同一。"
- type: extends
  target: K2204
  note: "§定数レベルの精密化: 予想「N₆/m² → c*/2 ≈ 0.248・δ·m⁴ → 4000c* ≈ 1984」を (a) 補題 C により K2051 予想の帰結と確定し、(b) 実測を m = 100 → 300001 に延長（N₆/m² = 0.222 → 0.24792・δ₁·m⁴ = 1830 → 1983.4）。"
- type: related
  target: K2052
  note: "q=5 の定数予想 N₅/m² → 3c*+κ は本項の帰着の直接適用外（q=5 は供給テンプレートが単一族でない可能性・κ の正体が先決）。対照として本項は q=6 が単一族（K2043 全単射）ゆえの完全帰着。"
- type: related
  target: K1667
  note: "出版 F 表 m = 5..100 の N 列が本キット sanity 96/96 で完全再現。"
artifacts:
- path: research/experiments/three-row-q6-supply-extend-1615z-20261212/README.md
  role: proof
  note: 補題 C の証明全文・系・検証スタック・数表・エピステミック状態
- path: research/experiments/three-row-q6-supply-extend-1615z-20261212/scripts/q6_supply_extend.js
  role: code
  note: 主計算（テンプレート全列挙 X = 10⁵/3×10⁵・sanity・表・3パラメータフィット・Richardson・窓揺れ・Cesàro 数値確認）
- path: research/experiments/three-row-q6-supply-extend-1615z-20261212/scripts/q6_supply_xcheck.js
  role: verifier
  note: 独立 r₂ 因子分解法（2(V−2)(V+2) の SPF 因数分解・r₂ = 4·Π_{p≡1(4)}(e+1)・境界帯直接探索）との交叉検証 11/11
- path: research/experiments/three-row-q6-supply-extend-1615z-20261212/output/output_q6_supply_extend_300k.json
  role: data
  note: 本表（X = 300000・N₆(300001) = 22,312,833,456）
- path: research/experiments/three-row-q6-supply-extend-1615z-20261212/output/output_q6_supply_extend_100k.json
  role: data
  note: 高速再現用（約45秒・X = 100000）
- path: research/experiments/three-row-q6-supply-extend-1615z-20261212/output/output_q6_supply_xcheck.json
  role: data
  note: 交叉検証出力（allOk = true・11 点）
scope: >-
  補題 C（S(x)/x → c ⟹ N₆(m)/m² → c/2・初等）と系（K2051 予想 ⟹
  C₆ = c*/2・δ·m⁴ → 4000c*）は無条件の数学的定理（証明はキット README に全文）。
  数表・フィット値は決定的有限計算に基づく観測であり、C₆・c* の存在と値の
  確定は未解決のまま（Hooley 型等分布）。N₆/m² の非単調性（dip）は有限範囲の
  観測。11×11 空盤の game-theoretic 値とは無関係。verdicts 不消費。
---

## 補題 C（Cesàro 帰着・無条件）

**主張**: S(x)/x → c（有限）ならば N₆(m)/m² → c/2。
ここで S(x) = #{テンプレート順序解: max ≤ x}・N₆(m) = Σ_{x ≤ m−1} S(x)
（出納替え恒等式）。

**証明**: ε > 0 をとり、x ≥ X₀ ⟹ |S(x)/x − c| < ε とする。
N₆(m)/m² = (1/m²)Σ_{x ≤ X₀}S(x) + (1/m²)Σ_{X₀ < x ≤ m−1}(S(x)/x)·x。
第1項 = O(1)/m² → 0。第2項は (c−ε)·Σx/m² と (c+ε)·Σx/m² で挟まれ、
Σ_{X₀<x≤m−1}x = (m(m−1)−X₀(X₀+1))/2 より lim は [(c−ε)/2, (c+ε)/2]。
ε 任意 ⟹ 極限 c/2。∎

**系**: K2051 の等分布予想 S(x) ~ c*x が真ならば C₆ = c*/2 かつ
δ₁(m)·m⁴ → 4000c*（δ₁ = N₆·[20/(m(m−1))]³）。K2204 の無条件定理
δ/δ₁ → 1 と合わせて δ(m)·m⁴ → 4000c*。
**K2204 §定数レベルの2極限は独立予想ではなく K2051 予想の帰結である。**

逆は一般に不成立（平均の収束は被平均関数の収束を含意しない）。
計算データは S(x)/x が ±0.001 程度で振動する一方、その Cesàro 平均
N₆(m)/m² は滑らかに接近するという補題の構図そのものを示す。

## 厳密延長（決定的全列挙・K2043 計数公式）

N₆(m) を m ≤ 300001 まで厳密計算（出版表 m ≤ 100 の 3000 倍）:

| m | N₆(m) | N₆/m² | δ₁·m⁴ |
|---|---|---|---|
| 100 | 2,220 | 0.222000 | 1830.36 |
| 1,000 | 244,258 | 0.244258 | 1959.94 |
| 10,000 | 24,736,326 | 0.247363 | 1979.50 |
| 100,000 | 2,479,546,322 | 0.247955 | 1983.70 |
| 300,001 | 22,312,833,456 | 0.247919 | 1983.37 |

- **C₆ ≈ 0.24797 ± 0.0001**（3パラメータフィット・m ≥ 3×10⁴）。
  Richardson 外挿（O(1/m) 仮定）: 0.248074。N₆/m² は m = 10⁵ → 3×10⁵ で
  0.247955 → 0.247919 と一旦 dip（単調でない）。
- **c* ≈ 0.4958〜0.4963**（S(x)/x フィット・窓依存の振れ。
  S(300000) = 148,694・0.49565）。
- **Cesàro 整合**: N₆(m)/m² − S(m−1)/(2(m−1)) = −1.3e-4 (m = 10⁵)・
  +9.5e-5 (m = 3×10⁵)。
- **δ·m⁴ → 4000c* ≈ 1983〜1985**（K2051 予想の帰結・未証明）。
  実測 δ₁·m⁴ = 1983.4 (m = 3×10⁵)。

## 検証スタック（全 PASS・キット参照）

1. 出版 N(m) 96/96 再現（m = 5..100）。
2. 既知供給点 4/4（S = 48/232/494/2456 @ x = 100..5000）。
3. 独立 r₂ 因子分解法との交叉検証 11/11（x ≤ 30000）。
   この交叉検証は開発中に3つの実装バグを検出した: (a) r₂→順序対換算は
   ÷4（各正の順序対に Z² の4点 ±U,±W）で ÷2 ではない、(b) 境界帯の
   直接 U 探索は順序対を一度ずつ列挙するので +2 ではなく +1、(c) SPF 篩
   範囲外の n の直接因数分解は無限ループ（タイムアウトで検出）。
   検証器として機能した記録を残す。
4. X = 10⁵ と 3×10⁵ の実行間で N₆(100000) = 2,479,546,322 が一致。

## エピステミック状態

- 補題 C・系は無条件定理（初等証明・README に全文）。
- 数表は決定的有限計算（単回実行）。フィット値は有限範囲の外挿で
  振動成分を含む誤差 ±0.0001〜0.0002 を伴う。
- C₆・c* の存在と値は未解決（Hooley 型等分布）。K2204 の Θ 定理の
  内容は変わらない。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。
