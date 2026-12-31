---
id: K8268
title: "3xM q=4 comp2: 解密度 μρ の精確漸近値 μρ∞ = 5√2·arsinh(√((√2−1)/2))/(4π) ≈ 0.24797344(1/4ではない)"
kind: proposition
status: established
date: 2026-12-31
lanes: [fast-lane]
depends_on: [K1671, K2068, K8267]
experiment: research/experiments/three-row-q4-comp2-mult-theory-20261231/
---

# K8268: 3xM q=4 comp2 解密度の精確漸近値

K8267 が残した「解密度 μρ = T(S)/S は ≈0.248 で安定している。lim = 1/4 か?」
への理論的回答。**lim μρ は 1/4 ではなく
μρ∞ := 5√2·arsinh(√((√2−1)/2))/(4π) = 0.247973444070...**
である(モデル極限は定理、センサス極限は床誤差キャンセルの仮定に条件付き)。
0035z レーン(b87995d0)の実験値 0.2460/0.2480/0.2478 (S=2e3/1e4/5e4)と
本セッションの新規測定 0.24788 (1e6)・0.24795 (1e7)はこの値へ収束。

## 主定理

記法: 正準方程式 a₂(s−a₂) = 2a₁(s−a₁)+2 (0 ≤ a₁,a₂ < s/2, s ≥ 3)、
解 (a₁,a₂)、span s、mult(s) = span s の解数、T(S) = s ≤ S の解総数、
μρ(S) = T(S)/S。K8267 パラメータ化: u = a₂−2a₁ (1 ≤ u ≤ a₂)、
v = (a₂²+4)/u、v > 2a₂+u、s = a₂+(v−u)/2。

**定理A (A(X) = X/π)。** V := {奇数 u : u の全素因数 ≡ 1 (mod 4)} とし
A(X) := Σ_{u∈V, u≤X} 2^{ω(u)}。このとき A(X) = X/π + o(X)。

証明: ディリクレ級数の閉形式
F_o(s) = Σ_{u∈V} 2^{ω(u)} u^{−s} = ∏_{p≡1(4)} (1+p^{−s})/(1−p^{−s})
      = ζ(s)·L(s,χ₄) / ((1+2^{−s})·ζ(2s))
(オイラー積の代数的変形: (1+x)/(1−x) = (1−x²)/(1−x)²、
ζ₁² = (1−2^{−s})ζL·∏_{p≡3(4)}(1−p^{−2s})、および
∏_{p>2}(1−p^{−2s}) = (1−2^{−2s})/ζ(2s))。
s=1 における留数は L(1,χ₄)/((3/2)ζ(2)) = (π/4)·(2/3)·(6/π²) = **1/π**。
係数は非負なので Wiener–Ikehara タウバー定理が適用できる。∎

機械検証: F_o(2) = 1.11368062(直接和と閉形式で8桁一致)。
A(X)/X = 0.31732 (10³) → 0.31832 (10⁷)、1/π = 0.31830989。

**定理B (列モデルの極限)。** K8267 の列分解(奇数列 u ∈ V、偶数列
d ∈ V、偶数列 d = 2m, m ∈ V)の各列における厳密モデル個数
2^{ω}·(a₂max−thr+1)/(2u) 等を、A(X) = X/π に対して部分和分で足し合わせると

lim_{S→∞} M(S)/S = (J_o + J_e + J_e2)/π = 5·J_o/(2π)
  = 5√2·arsinh(√((√2−1)/2))/(4π) = 0.247973444070...,

ここで J_o = (√2/2)·arsinh(√((√2−1)/2)) = 0.311612620070 は奇数列の
窓積分(被積分関数の w = √t 置換で厳密に計算)、置換 w → √2w、w → 2w により
J_e = J_o、J_e2 = J_o/2 が恒等的に成立。∎

**μρ∞ の導出(定理B+条件付きステップ)。** T(S) = M(S) + E(S) と分解すると
E(S) は各根クラス(クラス数 Σ2^{ω} ≈ 0.21S/π)ごとの ±1 以下の床誤差の和。
|E(S)|/S ≤ 5×10⁻⁴ (S = 2e3..1e7 で実測、減衰 ~ S^{−1/2})。
E(S) = o(S) を仮定すれば **lim T(S)/S = μρ∞ = 0.24797344...**。
モデル極限(定理B)自体は無条件。E(S) = o(S) は根クラス剰余の均等分布に
由来するキャンセルで、ヒューリスティックには√Sオーダー、未証明。

**帰結:** μρ∞ ≠ 1/4(差 2.0×10⁻³)。K8267 の「lim = 1/4 か?」は否定。
C(m) = μρ·m²(1+o(1)) の定数も精確化される:
C(m) = μρ∞·m²(1+o(1))(E(S) = o(S) の仮定込み)。

## セッションの他の成果(実験キットに詳細)

- **Pell 正規形の全単射**(K8268宣言スコープ(a)): 解 ⟺ (X,W):
  X²−2W² = s²+8、s < X < 2s、X−s ≤ W < X/2、W 偶、X ≡ s (mod 2)、
  X = 2u+s、W = a₂+u。S=300/2000/10000 で0失敗の全単射を機械検証。
  T(2e3) = 492、T(1e4) = 2480 は 0035z レーンの出版値と一致。
- **mult(s) 分布の 1e7 拡張**(0035z の 5e4 を超える新域):
  mult初出 4@309・5@6984・6@11319・8@14487・9@149365・10@2248083・
  12@32031・16@103465・18@2416377・20@3250335・24@1352568・32@912597、
  max mult = 32(20 spans)。分布は2の冪(mult 2,4,8,16,32)に強く偏り、
  ℤ[√2] 因子分解構造(split素数 p≡1(8) 自由、inert素数 q≡3(8) 強制)と
  定性的に整合。
- **スパン密度の減衰**(観察): N(S)/S = 0.1622 (1e4) → 0.1303 (1e6) →
  0.1199 (1e7)。N√(ln S)/S は 0.493 → 0.4812 と緩やかに減衰。
  LR型定数の同定は窓ヒットの包除排除が必要で次課題。
- **素因子法則の実例検証**(スコープ(b)): s²+8 の奇素因数は ≡1,3 (mod 8)
  のみ(p≡5,7 mod 8 は不可能)、≡3 (mod 8) は偶数指数(スパン資格条件)。
  s=5 (33=3·11: 11≡3(8) 指数1 → 非スパン)、s=35 (1233=3²·137 → スパン)、
  s=63 (3977=41·97、双方 1(8) split → mult=2)。
- **訂正記録**: 宣言 7f3a65f5 の Selberg–Delange スケッチ(C²P×窓積分、
  予測 ~0.83)は誤りだった。離散 Mertens 定数 c₁ = −0.28673(3e7 まで
  実測で収束)は s→1 でのオイラー積に入る定数とは異なり(γ/2 差)、
  半密度素数集合に対する素朴な ζ₁² 留数計算は不成立。正しい道具は
  F_o の閉形式(留数 1/π)で、これに置き換えて全定数を機械検証済み。

## 未解決・次課題

1. ~~ℤ[√2] コンボ全数検証(宣言スコープ(c))~~ **完了(同セッション継続)**:
   mult(s) = 窓ヒット数が全スパンで一致(1e5、第三独立系)に加え、
   mult(s) の閉形式 mult(s) = ⌈∏_{p≡1(8)}(f+1)/2⌉ − [s=4y_Pell] が
   判明・全スパン s ≤ 1e6 で機械検証済み。→ **K8269**。
2. E(S) = o(S) の証明(根クラス剰余の均等分布)。
3. N(S) の LR 型漸近定数(窓ヒットの包除排除): **部分前進(0100z継続3)**:
   指数は 1/2 に確定(多項式値 s²+8 の局所奇数指数確率が一様数の
   2 倍: 2/(p+1) vs 1/(p+1)、p≡3(8) は Dirichlet密度 1/4 → 指数
   2·(1/4) = 1/2。実効指数実測 0.543→0.537→0.537 で 1/2 へ収束)。
   Mertens定数 L = 0.70346、定数は理論ブラケット
   [L(1−t), L·e^{−t}] = [0.45966, 0.49742](t = (1/2)log2)の内部に
   観測値 0.48139 (1e7)、外挿極限 ~0.477±0.005。T(S) = N(S)·平均mult
   の2因子分解(平均mult ~ 0.52√log S)の積が μρ∞ = 0.248 と整合。
   厳密な Ricci/Wirsing 型定理は未達。詳細はキット README §5・
   lr_constant.js。
4. ~~mult 分布の冪優位構造の理論化~~ **定式化済み**: mult(s) = 2^{ω₁−1}
   (典型的場合、ω₁ = s²+8 の p≡1(8) 素因数の個数)、奇数 mult は高次
   split 冪から。→ **K8269**。
5. μρ∞ への s 側ルート: T(S) = Σ mult(s) の閉形式(K8269)による
   split 素除数問題としての再定式化と、u 側 F_o エンジンとの双対性検証。

## 慣例開示

verdicts 不消費・11×11 空盤 UNKNOWN 不変・全行 adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権・repo の check/build ツール未実行
(ローカル checkout なし、レーン慣例により開示)・PC 到達不可
(scheduled task 実行)。0035z レーン(b87995d0)の実験値は再出版せず引用。

## 参照

- experiment: research/experiments/three-row-q4-comp2-mult-theory-20261231/
- {path: research/experiments/three-row-q4-comp2-mult-theory-20261231/scripts/fast_census.js, role: root-class-census-and-model}
- {path: research/experiments/three-row-q4-comp2-mult-theory-20261231/scripts/pell_bijection.js, role: pell-bijection-verifier}
- {path: research/experiments/three-row-q4-comp2-mult-theory-20261231/scripts/lambda_and_constants.js, role: lambda-trajectory-and-mertens}
- {path: research/experiments/three-row-q4-comp2-mult-theory-20261231/scripts/diff_brute.js, role: brute-diff-verifier}
- {path: research/experiments/three-row-q4-comp2-mult-theory-20261231/output/trend_and_model.txt, role: all-results-report}
- 0035z レーン: research/experiments/three-row-q4-comp2-diophantine-20261231/
  (mult_distribution.js, mu_rho_trend.txt; K8267 item)
- 継続成果: research/knowledge/items/K8269-three-row-q4-comp2-mult-closed-form.md
  (mult 閉形式、スコープ(c) 完了)
