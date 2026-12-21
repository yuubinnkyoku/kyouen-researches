---
id: K2671
title: "定理 k2map（k=2 勝者地図の全称記述・t > 1 実数全域で機械検証付き証明: W(t) = x₁+x₂ (1,(2+√7)/3) / H₀+h₂ ((2+√7)/3,√3) / H₀+h₁ (√3,1+√2) / x₁+x₂ (1+√2,t₄) / H₀+h₂ (t₄,2+√5) / 2x₂ (2+√5,∞)・D(t) = x₁+x₂−h₁+h₂ (1,√3) / x₁+h₁+x₂−h₂ (√3,t₅) / 2(x₂+h₂) (t₅,t₆) / x₁+h₁+x₂−h₂ (t₆,2+√3) / 2x₂ (2+√3,∞)・failure ⟺ t ≥ 2+√5・t₄ = t⁴−3t³−2t²+t+1 の (1+√2,4) 根 ≈ 3.46944・t₅ = t⁴−t³−9t²+3t+1 の根 ≈ 2.19280・t₆ = 2t⁴+t³−9t²−3t+1 の根 ≈ 2.67673・定理F（k=2 failure = [2+√5,∞)）を独立手法で再証明・ギャップ域 [2+√3,2+√5) が定理化・K2670 の W 公式の有効域は [1+√2,∞) で (1,1+√2) では全滅（t=2 で 44 ≠ 40 = H₀+h₁）・K2670 の D 公式は (√3,t₅)∪(t₆,∞) で有効・(1,√3) と (t₅,t₆) で不成立・K2652 方式の全臨界分解（64 座標差の Sturm 根分離・100/96 スパンクラス・自己修復候補発見・43 部分区間で C(10,5)=252 全列挙リフト・両側 failure gcd 判定）・独立検証 852 有理点 0 不一致・決定性 2 回実行 byte 一致）"
kind: proposition
status: proved
topics:
- k-ladder
- k2-family
- winner-map
- failure
- sturm
relations:
- type: depends_on
  target: K2649
  note: 系 Tka（k-ladder モデル）。k=2 の 10 点 (0,±H₀), (±x₁,±h₁), (±x₂,±h₂) の座標多項式のみを使用。h₂ の絶対値は t = 1+√2（t⁴−6t²+1 の根）で分岐
- type: extends
  target: K2670
  note: K2670 の k=2 構造説明（W = min(2x₂, 階段), D = ペア構造値）の定義域を厳密化。W 公式は [1+√2, ∞) で正当・(1, 1+√2) で不成立（真の W は x₁+x₂ / H₀+h₂ / H₀+h₁ の 3 piece。t=2 で K2670 公式は 44、真値は H₀+h₁ = 40）。D 公式は (√3,t₅)∪(t₆,∞) で正当・(1,√3)（真値 x₁+x₂−h₁+h₂）と (t₅,t₆)（真値 2(x₂+h₂)）で不成立。K2670 の「k=2 完全構造説明」は W 側 t ≥ 1+√2 のみ完全であり、本項が修正された完全記述
- type: verifies
  target: K2670
  note: K2670 のグリッド検証（363 有理点 + 整数 296）を全称証明で置き換え。交叉 H₀+h₂ = 2x₂ ⟺ t = 2+√5 の代数と failure 判定 111/111 は全称側で正当化
- type: related
  target: K2669
  note: 定理 TT と整合: failure 域 [2+√5,∞) で W = D = 2x₂ は同側ペア構造 S(1,2) の値（TT の (T1)(T2) は k=2 では t ≥ 2+√3 で成立）。ギャップ域 [2+√3,2+√5) は「TT 条件は成立するが階段が W を奪う」領域として特徴づけ直された
- type: related
  target: K2652
  note: 手法の源流（全臨界分解・Sturm 厳密根分離・区間上の候補検証）。K2652 の σ₁（t⁴+4t³−6t²−4t+1 の根）と τ（t⁴−4t³−6t²+4t+1 の根）が k=2 の座標順序臨界点として再出現
artifacts:
- path: research/experiments/k2-trichotomy-1230z-20261219/proof.md
  role: proof
  note: 定理 k2map・3系・証明法・エピステミック状態の全文（[PROVED]/[COMPUTED] ラベル付き）
- path: research/experiments/k2-trichotomy-1230z-20261219/scripts/k2walk.py
  role: solver
  note: 全称証明エンジン（K2652 方式 3 層臨界分解・Sturm 鎖は −rem·正スカラー規約・squarefree・開区間端点処理・自己修復候補発見 15 ラウンド・Fraction 全列挙リフト・両側 failure gcd 判定）
- path: research/experiments/k2-trichotomy-1230z-20261219/outputs/k2walk.json
  role: certificate
  note: 本番 walk 出力。43 部分区間（領域 A 29 + 領域 B 14）・臨界点 ident 付き・勝者部分集合 winners_W/D 収録
- path: research/experiments/k2-trichotomy-1230z-20261219/scripts/k2validate.py
  role: verifier
  note: 独立実装検証器（walk とコード共有なし・閉形式から再構築・252 部分集合全列挙）
- path: research/experiments/k2-trichotomy-1230z-20261219/outputs/k2validate.json
  role: certificate
  note: 852 有理点（整数 2..300 + Farey q ≤ 16）で W/D/failure 全て 0 不一致
- path: research/experiments/k2-trichotomy-1230z-20261219/README.md
  role: source
  note: kit 概要・再現手順・エピステミック状態・check.py/build.py 不適用開示
- path: research/experiments/k2-trichotomy-1230z-20261219/MANIFEST-sha256.txt
  role: manifest
aliases:
- THEOREM k2map (universal k=2 winner map over all real t > 1; machine-checked exact proof + independent 852-point validation, 0 mismatches; deterministic, two runs byte-identical): with H_0 = (t^2+1)^2, x_1 = 2t^3+2t, h_1 = t^4-1, x_2 = 4t^3-4t, h_2 = |t^4-6t^2+1|, r_1 = (2+sqrt(7))/3, alpha = 1+sqrt(2), t_4 = root in (alpha,4) of t^4-3t^3-2t^2+t+1 (~3.46944), t_5 = root in (sqrt(3),alpha) of t^4-t^3-9t^2+3t+1 (~2.19280), t_6 = root in (alpha,2+sqrt(3)) of 2t^4+t^3-9t^2-3t+1 (~2.67673): W(t) = x_1+x_2 on (1,r_1) and (alpha,t_4); H_0+h_2 on (r_1,sqrt(3)) and (t_4,2+sqrt(5)); H_0+h_1 on (sqrt(3),alpha); 2x_2 on (2+sqrt(5),inf). D(t) = x_1+x_2-h_1+h_2 on (1,sqrt(3)); x_1+h_1+x_2-h_2 on (sqrt(3),t_5) and (t_6,2+sqrt(3)); 2(x_2+h_2) on (t_5,t_6); 2x_2 on (2+sqrt(3),inf). FAILURE (W = D) IF AND ONLY IF t >= 2+sqrt(5) (Theorem F re-derived by an independent method); the gap region [2+sqrt(3),2+sqrt(5)) (pair structure ties D but the staircase still wins W) is now a theorem with exact endpoints. K2670's W-formula min(2x_2, max(x_1+x_2, H_0+h_2)) is valid exactly on [alpha,inf) (7831/7831 Farey q<=40 points agree) and false on (1,alpha) (1958/1958 disagree; at t=2 it gives 44 vs the true W = H_0+h_1 = 40); K2670's D-formula is valid on (sqrt(3),t_5) u (t_6,inf) and false on (1,sqrt(3)) (580/580) and (t_5,t_6) (398/398). PROOF METHOD: K2652-style three-level critical decomposition — level 1: all 64 pairwise coordinate differences root-isolated by exact Sturm chains over the two h_2-branch regions (interior order-critical points sigma_1, sqrt(3), 2+sqrt(3), tau); level 2: 252 subsets grouped into 100/96 span classes, self-healing candidate discovery, critical set = switch roots + class-vs-piece differences + W-vs-D failure crossings, all isolated to 1e-12; level 3: on each of the 43 final sub-intervals an exact rational sample is brute-forced over all 252 subsets (Fractions) and the equality lifts by sign-constancy (every class-vs-candidate-piece difference is rootless on the sub-interval); critical points decided by continuity + both-side gcd tests. All proof steps integer/Fraction-exact; floats only in candidate discovery, which verification may reject. INDEPENDENT VALIDATION: fresh implementation, 852 exact rational points (integers 2..300 + Farey q<=16 in (1,8)), 0 mismatches in W, D and the failure predicate.
---

# 定理 k2map: k=2 勝者地図の全称記述

## 命題

k=2 ラダー（Tka・K2649）の 10 点に対し、W(t) = min over C(10,5)=252
部分集合、D(t) = 45° 回転座標での同様の min、failure := (W = D)
とする。t > 1 実数全域で:

- **W(t)**（6 piece）: x₁+x₂ (1, r₁)、H₀+h₂ (r₁, √3)、
  H₀+h₁ (√3, α)、x₁+x₂ (α, t₄)、H₀+h₂ (t₄, 2+√5)、
  2x₂ (2+√5, ∞)。r₁ = (2+√7)/3、α = 1+√2。
- **D(t)**（5 piece）: x₁+x₂−h₁+h₂ (1, √3)、x₁+h₁+x₂−h₂ (√3, t₅)、
  2(x₂+h₂) (t₅, t₆)、x₁+h₁+x₂−h₂ (t₆, 2+√3)、2x₂ (2+√3, ∞)。
- **failure ⟺ t ≥ 2+√5**。W < D on (1, 2+√5)。

t₄, t₅, t₆ は上の 4 次式の指定開区間内の根。全 piece は切替点で
連続（h₁ = h₂ at √3、H₀ = x₂ ∧ h₁ = x₁ at α、H₀+h₂ = 2x₂ at
2+√5 = K2670 の交叉代数 A²−4AB−B² = 0）。

**系 1（定理Fの再証明）**: k=2 の failure 集合はちょうど
[2+√5, ∞)。元証明とも K2670 のグリッド検証とも独立な手法による。

**系 2（ギャップ域の定理化）**: [2+√3, 2+√5) では D 勝者はすでに
ペア構造（D = 2x₂）だが階段が W を奪う（W = H₀+h₂ < 2x₂）。
「構造タイだが failure でない」領域が端点付きで全称定理化された。

**系 3（K2670 定義域修正）**: K2670 の W 公式は [α, ∞) で正当、
(1, α) で不成立（t=2 で 44 ≠ 40）。K2670 の D 公式は
(√3, t₅) ∪ (t₆, ∞) で正当、(1, √3) と (t₅, t₆) で不成立。
K2670 の「k=2 完全構造説明」は W 側 t ≥ α のみ完全であり、
定理 k2map が (1, ∞) 全域での修正された完全記述である。

## 根拠

K2652 方式の 3 層全臨界分解（`k2walk.py`・全演算整数/Fraction）:

1. **層 1（順序一定性）**: 10 点の座標差 64 個（x, y, u, v 4 帧）
   を h₂ の符号分岐領域 A = (1, α)、B = (α, ∞) それぞれで
   Sturm 鎖により根分離。内部根は A では σ₁ と √3、B では
   2+√3 と τ のみ。根と根の間で全帧の座標順序は一定。
2. **層 2（勝者比較）**: 各順序一定区間で 252 部分集合を
   スパン多項式クラス（A: 100、B: 96〜100 クラス）に帰約。
   候補勝者クラスを float グリッドで発見（不一致時は真の勝者
   クラスを追加して最大 15 ラウンド再試行する自己修復）。
   臨界集合 = 候補切替多項式の根 ∪ クラス vs 候補 piece 差の根
   （帧ごと 4 本）∪ W 候補 vs D 候補差（failure 交叉）の根。
   全根を Sturm 二分法で幅 1e-12 に厳密分離。
3. **層 3（検証）**: 最終 43 部分区間（A 29 + B 14）の各々で
   有理サンプル点を取り、252 部分集合の完全列挙（Fraction）で
   W/D を計算し、主張 piece の min と一致することを確認。
   クラス vs 候補 piece 差が部分区間上で根を持たないため、
   サンプルでの一致が全区間へリフトする。臨界点は連続性で
   極限として確定し、failure は両側区間からの gcd 判定で一致
   （α では failure False を両側から確認）。

出力 `k2walk.json` は 43 区間すべてで検証 PASS・両側 failure 判定
一致・候補被覆チェック成立。決定性: 2 回実行で byte 一致
（sha256 45683ec9…）。

**独立検証 [COMPUTED]**: `k2validate.py` は閉形式から 10 点を
再構築する完全別実装で、852 有理点（整数 2..300 + (1,8) の
Farey q ≤ 16）で W・D・failure 判定すべて 0 不一致
（sha256 0c2369f4…）。t=5: W=D=960、t=2: W=40, D=52、
t=3/2: W=69/4, D=165/8 など既知値と整合。

## 限界

- 証明は機械検証付きであり、Sturm 根分離・有限列挙・符号一定性
  リフト・連続性の 4 つの義務すべてを整数/Fraction 演算で実行。
  float は候補発見のみで、検証層が棄却し得る。
- 系 3 の不一致カウント（7831/7831、1958/1958、580/580、398/398）
  は Farey q ≤ 40 グリッド上の有限計算。有効域の正当性は
  定理 k2map から従うが、無効域の反例は有限個（t=2 など単点
  反例は厳密）。
- k ≥ 3 の sparse failure・(T1)(T2) 前段フィルタ census 拡張
  （K2670 次課題 (b)）は本項の対象外・未実施。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
