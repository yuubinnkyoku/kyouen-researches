---
id: K8089
title: CAPS cross オフセット 2^{jk−1} の同値定理 (補題E: ⌈r_n⌉−⌈r_c⌉ = 2^{jk−1} ⟺ frac(r_n) > ε_jk) と被約定理 (定理R: δ_jk ∈ (1/2,2/3) + ε_jk ∈ (0,1/3) 全称 ⟹ 全 jk オフセット) — オフセット確認範囲を jk=4..60 に拡大 (厳密計算)、ε の一次公式 ε = 2^{jk−1}δ/r_c(1+O(1/r_c)) と δ = 1/2 + 5/(4jk) + O(1/jk²) 漸近形の機構解明
kind: proposition
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8080
  note: (R2) の機構特定 (⌈r_n⌉−⌈r_c⌉ = 2^{jk−1} ⟺ frac(r_c)+ε ≤ 1、jk=4..15 計算事実) を補題E (frac(r_n) > ε との同値、証明付き) に精密化し、K8080 積形式から δ_jk = σ_jk − s_jk − r_n 構造を抽出、定理R で全 jk 証明を有限形状 (δ・ε 範囲の全称証明) に被約。確認範囲を jk=4..60 に拡大
- type: extends
  target: K8073
  note: cross(j) オフセット cross(jk) = q*_{jk−2} − 2^{jk−1} の未解決事項 (全 jk 証明) に対する本キットの成果。root 級では jk=4..60 で厳密成立を確認
- type: depends_on
  target: K8076
  note: 定理Q (分母閉形式) により P/Q 表示が確定し、K8080 積形式 (本キットの全計算の基盤) が成立
- type: related
  target: K8086
  note: jk=16 の root 級閾値 (⌈r_n⌉ = 507948 = t*_14、⌈r_c⌉ = 475180 = tc(16)) が X5 回帰で完全一致。jk=17 の root 級予測 t*_15 = 1081395・cross(17) = 1015860 を記録 (engine 同定は次回の q*_15 キットで)
- type: related
  target: K8062
  note: 定理W* の各 jk 適用 (N 根なし正・マグニチュード) が root 級閾値の engine 同定を与える。本キットは root 級に留まり、jk ≤ 16 は出版 engine 閾値と回帰一致
artifacts:
- path: research/experiments/caps-cross-offset-20261229/README.md
  role: proof
  note: 補題E・定理R の証明、δ 構造、計算定理 (jk=4..60)、機構 (一次公式・δ 分解・漸近形)、ゲート一覧、スコープ明記 (全 jk ≥ 61 の δ・ε 範囲証明・engine 閾値 jk ≥ 17・w≥4・d=1/d=0・11×11 は主張しない)
- path: research/experiments/caps-cross-offset-20261229/scripts/verify_cross_offset.py
  role: verifier
  note: X1-X10 fail-closed 機械検証 (積形式回帰・Sturm 単一根 jk=4..60 両族・厳密有理数二分法 幅 ≤ 2^−60・オフセット exact・出版閾値回帰 13/13・δ ∈ (1/2,2/3)・ε ∈ (0,1/3)・補題E 整合・一次公式残差・非折り返し)
- path: research/experiments/caps-cross-offset-20261229/output/cross_offset_verification.json
  role: evidence
  note: 全 jk 行 (T・tc・ε・δ・frac(r_n) の厳密有理数区間、漸近統計)、all_pass: true
- path: research/experiments/caps-cross-offset-20261229/MANIFEST.sha256
  role: manifest
scope:
  claimed: (補題E、全称・証明付き) r_n 非整数なら ⌈r_n⌉−⌈r_c⌉ = 2^{jk−1} ⟺ frac(r_n) > ε_jk (ε_jk := (r_n−r_c) − 2^{jk−1})。(定理R、条件付き全称・証明付き) 全 jk ≥ 4 で (a) P_n/P_c が [jk,∞) に唯一実根 (根より下で負)、(b) δ_jk := σ_jk − fl(fl+2)/2 − r_n ∈ (1/2, 2/3)、(c) ε_jk ∈ (0, 1/3) なら全 jk ≥ 4 で ⌈r_n⌉−⌈r_c⌉ = 2^{jk−1}。(計算定理、jk=4..60、厳密計算) (a)(b)(c) とオフセットが全 jk ∈ [4,60] で成立、jk=4..16 は出版 engine 閾値と一致。(機構、導出+機械検証) ε_jk = 2^{jk−1}δ_jk/r_c(1+O(1/r_c)) (jk ≥ 10 で相対残差 ≤ 0.5%)、δ_jk = 1/2 + 5/(4jk) + O(1/jk²) の様子 ((δ−1/2)jk は jk ≥ 20 で 5/4 + 0.63/jk と 0.005 以内)
  not_claimed: δ_jk ∈ (1/2,2/3)・ε_jk ∈ (0,1/3) の全 jk ≥ 61 証明 (したがって cross(jk) = q*_{jk−2} − 2^{jk−1} の全 jk 証明は未解決 — ただし定理R により有限形状に被約済み)、(δ−1/2)jk → 5/4 の証明、jk ≥ 17 の engine 閾値 (root 級予測 t*_15 = 1081395・cross(17) = 1015860 等を記録するのみで engine 同定は K8062 マシナリーの各 jk 適用が必要)、w ≥ 4、d=1/d=0 ティア、11×11 (verdicts 不消費)
evidence: X1-X10 ALL GATES PASS (~45秒)。X1 積形式 vs 出版表 (NUM_P_12/13/14 → jk=14/15/16、CROSS_P_15/16) + 直接導出 jk=5..12 両族 0 bad。X2 Sturm 単一根 57/57 両族 + 符号。X3 二分法区間幅 ≤ 2^−60・整数近傍曖昧さ 0。X4 オフセット ⌈r_n⌉−⌈r_c⌉ = 2^{jk−1} 57/57 (exact)。X5 出版閾値回帰 13/13 (jk=4..16)。X6 ε ∈ (0,1/3) 57/57 (max 0.2794 at jk=4、min 0.0089 at jk=60)。X7 δ ∈ (1/2,2/3) 57/57 (max 0.6405 at jk=8、min 0.5210 at jk=60)。X8 補題E 整合 57/57。X9 一次公式相対残差 ≤ 0.5% 51/51 (jk ≥ 10)。X10 非折り返し 57/57。検証器: caps-cross-offset-20261229
---

# K8089: cross オフセットの同値定理・被約定理と機構解明

## 問題設定

r_n(jk), r_c(jk): num/cross 族の分子 (K8080 定理P 積形式) の
[jk, ∞) における実根、h = 2^{jk−1}、ε_jk := (r_n − r_c) − h。
未解決事項は ⌈r_n⌉ − ⌈r_c⌉ = h の全 jk 証明
(engine 級では cross(jk) = q*_{jk−2} − 2^{jk−1}、jk=5..16 確認済み)。

## 補題E (同値定理、証明付き)

r_n = m + f (0 < f < 1) とおくと r_c = m − h + (f − ε) なので

**⌈r_n⌉ − ⌈r_c⌉ = h ⟺ f > ε_jk** (⟺ frac(r_c) + ε ≤ 1、
K8080 (R2) と同値)。

障害は frac(r_c) の分布ではなく **frac(r_n) > ε の単一不等式**。

## δ 構造 (積形式から)

σ_jk (P_n 全根の和、整数)・s_jk = fl(fl+2)/2 (O_n 根の和) と
**δ_jk := σ_jk − s_jk − r_n** (= 非支配根和 − O_n 根和) とおくと
r_n = σ_jk − s_jk − δ_jk。σ 整数・s は fl 奇数のときちょうど半整数:

```
fl 偶数: frac(r_n) = 1 − δ_jk      fl 奇数: frac(r_n) = 3/2 − δ_jk
```

## 定理R (被約定理、証明付き)

全 jk ≥ 4 で (a) 単一根 (根より下で負)、(b) δ_jk ∈ (1/2, 2/3)、
(c) ε_jk ∈ (0, 1/3) なら **全 jk ≥ 4 で ⌈r_n⌉ − ⌈r_c⌉ = 2^{jk−1}**。

fl 奇数: frac(r_n) = 3/2−δ > 5/6 > 1/3 > ε。fl 偶数:
frac(r_n) = 1−δ > 1/3 > ε。補題E を適用。∎

**全 jk 証明が「δ ∈ (1/2, 2/3) と ε ∈ (0, 1/3) の全称証明」
という有限形状の問題に被約された** (残課題: jk ≥ 61 の
明示的定数付き漸近解析のみ)。

## 計算定理 (jk = 4..60、厳密計算)

Sturm (両族で [jk,∞) に根数 1) + 厳密有理数二分法 (幅 ≤ 2^−60)
で全 jk ∈ [4, 60] を検証:

- **オフセット ⌈r_n⌉ − ⌈r_c⌉ = 2^{jk−1} が 57/57 で成立**
  (root 級確認範囲を jk=5..16 から 4..60 に拡大)
- δ_jk ∈ (1/2, 2/3): max 0.6405 (jk=8) → min 0.5210 (jk=60)
- ε_jk ∈ (0, 1/3): max 0.2794 (jk=4) → min 0.0089 (jk=60)
- jk=4..16 で出版 engine 閾値と完全一致 (13/13):
  ⌈r_n⌉ = t*_{jk−2}、⌈r_c⌉ = cross(jk) − 1
- 補題E 整合 (frac(r_n) > ε ⟺ オフセット) 57/57

## 機構 (導出 + 機械検証)

**ε の一次公式**: MVT より r_n − r_c = D(r_c)/P_n'(ξ)
(D = 2^{half+1}t·O_n、K8080 系1)。D と P_n' の主項展開で

```
ε_jk = h·δ_jk/r_c·(1 + O(1/r_c))
```

(jk ≥ 10 で相対残差 ≤ 0.5%、jk=16 で 1e-6 級、X9)。

**δ の分解**: δ_jk = η_jk + π_jk。η は追加根 (0.45 近傍に収束)、
π は O_n の半整数根 1.5..fl+0.5 に近い fl 根の摂動和
(大きな i では摂動 ~1e-6、小さな i (1.5, 2.5, 3.5) では
O(0.1-0.5)、一部は複素対に合流)。

**δ の漸近**: (δ_jk − 1/2)·jk は 5/4 + 0.63/jk と
jk ≥ 20 で 0.005 以内 (jk=60 で 1.2605)。つまり
δ_jk = 1/2 + 5/(4jk) + O(1/jk²)、ε_jk = 1/(2jk) + O(1/jk²) の様子。
定理R の条件 (b)(c) は漸近的に大きな余裕で成立。

## root 級予測 (engine 主張ではない)

jk=17..60 の ⌈r_n⌉, ⌈r_c⌉ を output JSON に記録。
jk=17 → t*_15 予測 1081395 (q*_15 = 1081396)、cross(17) 予測
1015860 = q*_15 − 2^16 ✓。jk=18 → q*_16 = 2293820、
cross(18) = 2162748 = q*_16 − 2^17 ✓。engine 同定には
K8062 マシナリー (N 根なし正・マグニチュード bigint) の
各 jk 適用が必要 (次回の q*_15 キット課題)。

## 検証 (X1-X10、fail-closed、ALL GATES PASS)

- X1: 積形式 vs 出版表 + 直接導出 (jk=5..12 両族)
- X2: Sturm 単一根 + 符号 (jk=4..60 両族)
- X3: 二分法 (幅 ≤ 2^−60) + 整数近傍曖昧さなし
- X4: オフセット 57/57 (exact)
- X5: 出版閾値回帰 13/13 (jk=4..16)
- X6: ε ∈ (0, 1/3) 57/57
- X7: δ ∈ (1/2, 2/3) 57/57
- X8: 補題E 整合 57/57
- X9: 一次公式残差 ≤ 0.5% (jk ≥ 10) 51/51
- X10: 非折り返し frac(r_c) = frac(r_n) − ε 57/57
