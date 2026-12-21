---
id: K2685
title: "定理 QG (q0 族 box の全偶数 s 閉形式・位相図) [PROVED] + 定理 RANK (q0 族の順位) [PROVED]: q0 族 {q0+, rung1 x 鏡像対, rung k x 鏡像対} の box は δ = (s+2)φ−π/2、Θ = (s+4)φ/2 とおくと 4 種の閉形式に落ち、選択は (sign cosΘ, sign ep) の位相図で完全決定 (s=2: 2Mcosφ(sin3φ−cos3φ) / s=4 ep>0: 2Msin2φ / ep<0: M[(cosδ−sinδ)+(sin2φ+cos2φ)] / s≥6 ep>0: 2Mcosδ = 2·Im((A+Bi)^{s+2})。核は恒等式 g̃_k−f̃₁ = 2√2cos(e/2)cosΘ、f̃_k−g̃₁ = 2σ√2sin(e/2)cosΘ)。min-u スイッチ (−g̃₁ ↔ −f̃_k) は交叉点 φ=π/(s+4) により s=4→s=6 境界でちょうど 1 回 = SHARP-core s≥6 境界の q0 族側機構。定理 RANK: s≥6 両分岐・s=4 ep<0 で box_q0 > minV (ep>0: δ<π/4、ep<0: box/M > 1.366 > minV/M (s=6 < 1.14、s≥8 < 1)、s=4: sin4φ+cos4φ > 1) ⟹ q0 族はどの偶数 s でも勝者 (s=2・s=4 ep>0) か第二値より厳密に上であり決して第二値にならない。s=4 ep<0 の順位は box_q0 > minV が正しい (addendum 事前分析の符号誤りを機械検証が訂正、addendum の D(T) 比較には影響なし)。sweep 10310 spot BigInt 閉形式一致+順位、enum 762+22 spot 完全列挙で D < second < box_q0 と K2682 第 2 値法則の独立再検証 (拡張ドメイン)、certify allOK。K2681 の s=6 C0 候補 u-span 下界 2cos(2φ+e) = 2cosδ が全 s≥6 の box 正確値と確定"
kind: theorem
status: proved
topics:
- k-ladder
- q0-family
- closed-form
- phase-diagram
- sharpness-boundary
- second-value
- even-s-generalization
relations:
- type: extends
  target: K2683
  note: 定理 S24 の q0 族閉形式 (s=2: 2Mcosφ(sin3φ−cos3φ)、s=4 ep>0: 2Msin2φ) と addendum (s=4 ep<0: box_q0 = cot2φ·D(T)、M[(cosδ−sinδ)+(sin2φ+cos2φ)] 行と同一式) を全偶数 s に一般化。q0 族の反対角線対称の議論 (x 鏡映が (u,v)→(−v,−u) を誘導) を s 非依存として再使用。s=4 ep<0 の順位は本項で box_q0 > minV と確定 (addendum は D(T) との比較のみ主張で影響なし)
- type: extends
  target: K2681
  note: SHARP-core s=6 の C0 候補 {q0,A1,D1,A4,D4} = q0 族、u-span 下界 2cos(2φ+e) = 2cosδ は定理 QG の s≥6 ep>0 行の正確値。本項は全 s≥6・両分岐への一般化 + box 完全確定 (max/min 達成) + 順位を与える。min-u スイッチが s=4→s=6 境界でちょうど 1 回 (交叉点 φ=π/(s+4)) であることが SHARP-core の s≥6 前提の q0 族側機構
- type: related
  target: K2682
  note: 定理 RANK は minV との比較で閉じ、第 2 値法則 second = min{minV, F4box} と合わせて q0 族が第二値達成集合に属さないことを導く。enum-small/big 784 spot で second = min{minV, F4} を独立再検証 (K2682 の 581 spot より広い B≤40 A≤400 / B≤25 A≤250 / s=12-16 ドメイン)
- type: related
  target: K2684
  note: K2684 が s=2 の q0 族達成を全称化。本項の s=2 行 (定理 QG 第 1 行) は K2683/K2684 と同一式で、位相図 (cosΘ, ep) の (−,−) セルに位置づけ。s≥6 への一般化は K2684 の scope 外で重複なし
- type: related
  target: K2680
  note: D = D(T) (s≥6、SHARP-core 本体) が順位の左端。定理 RANK により q0 族は s≥6 全域で D より厳密に上"
artifacts:
- path: research/experiments/q0-general-2150z-20261219/proof.md
  role: proof
  note: 定理 QG (§1 rung 補題 H_r = Mcos2rφ・x_r = −Msin2rφ、§2 q0 族 u 値多重集合 M{−1,−g̃₁,f̃₁,−f̃_k,g̃_k}、§3 位相図 (補題 P 比較恒等式・分岐範囲・cosΘ 符号・max/min 決定・交叉点)、§4 閉形式 4 種と整数式)、定理 RANK (§5 (a)-(c) 厳密比較・認証定数)、§6 機械検証、§7 既存成果との関係、§8 残課題 (box_q0 > F4 の証明など)、§9 慣例開示。[PROVED]/[COMPUTED] ラベル分離
- path: research/experiments/q0-general-2150z-20261219/scripts/q0_general.js
  role: verifier
  note: sweep / enum-small / enum-big / certify 4 モード。sweep は B≤60 A≤1200 gcd=1 偶数 s∈[2,30] の 10310 spot で box5(q0 族) vs 閉形式 BigInt 一致 + 順位検査。enum は C(n,5) 完全列挙で D < second < box_q0 と second = min{minV,F4} を検査。certify は §5 定数の厳密有理数検証。model.js は 1930z kit verbatim (sha256 0819e248…)。決定性 2 回バイト一致
- path: research/experiments/q0-general-2150z-20261219/outputs/q0-sweep.json
  role: certificate
  note: 10310 spot (s2 413 / s4p 374 / s4n 369 / s≥6 ep>0 4581 / ep<0 4573)。boxOK・rankOK 全満点。s≥6 最小マージン box−minV = 65542、box−F4 = 155710
- path: research/experiments/q0-general-2150z-20261219/outputs/q0-enum-small.json
  role: data
  note: s=6,8 (B≤40 A≤400)・s=10 (B≤25 A≤250) 完全列挙 762 spot。D < second < box_q0 762/762、second = min{minV,F4} 762/762 (K2682 法則の拡張ドメイン独立再検証)
- path: research/experiments/q0-general-2150z-20261219/outputs/q0-enum-big.json
  role: data
  note: s=12 (8)・s=14 (8)・s=16 (6) サンプル完全列挙 22/22
- path: research/experiments/q0-general-2150z-20261219/outputs/q0-certify.json
  role: data
  note: §5 定数の厳密有理数検証 allOK (c1: 1.732²<3、c2: π 収束分数、c3: cos(4π/13)<0.57、c4: 1.14<1.366、c5: (s−2)/(2s+1)>1/3、c6: 5/(4s−2)<1/4)
---

## 内容

K2683 (s ∈ {2,4}) と addendum の q0 族閉形式を全偶数 s に
一般化し、box の完全確定と順位を与えた。

### 定理 QG (位相図) [PROVED]

δ := (s+2)φ − π/2 = ep + 2φ、Θ := (s+4)φ/2、
f̃_k = cosδ+sinδ、g̃_k = cosδ−sinδ とおくと
q0 族の box は次の 4 行に完全分離する:

| 領域 | (cosΘ, ep) | box_q0 |
|---|---|---|
| s=2 | (−, −) | 2Mcosφ(sin3φ−cos3φ) |
| s=4, ep>0 | (−, +) | 2Msin2φ |
| s=4 ep<0 ∪ s≥6 ep<0 | (+, −) | M[(cosδ−sinδ)+(sin2φ+cos2φ)] |
| s≥6, ep>0 | (+, +) | 2Mcosδ = 2·Im((A+Bi)^{s+2}) |

- rung 補題 rc[r] = Me^{−2irφ i} ⟹ H_r = Mcos2rφ、x_r = −Msin2rφ。
  u 値多重集合 = M{−1, −g̃₁, f̃₁, −f̃_k, g̃_k}。
- 比較恒等式 g̃_k−f̃₁ = 2√2cos(e/2)cosΘ、
  f̃_k−g̃₁ = 2σ√2sin(e/2)cosΘ (σ = sign ep) が
  max/min を決定。cosΘ の符号は s=2: 負、s=4: π/2 跨ぎ、
  s≥6: 正 ((s+4)π/(2(2s+1)) < π/2 ⟺ s > 3)。
- **min-u スイッチは交叉点 φ = π/(s+4) で s=4→s=6 境界に
  ちょうど 1 回**。SHARP-core (K2681) の s≥6 前提の
  q0 族側機構。
- s≥6 ep>0 行の整数式 2·Im((A+Bi)^{s+2}) は
  K2681 の C0 下界 2cos(2φ+e) = 2cosδ の正確値化。

### 定理 RANK [PROVED]

- s≥6 ep>0: box = 2Mcosδ > 2Msinδ = minV (δ < π/4)。
- s≥6 ep<0: box/M > (√3−1)/2 + 1 > 1.366、
  minV/M: s=6 < 2cos(4π/13) < 1.14、s≥8 < 2cos(π/3) = 1。
- s=4 ep<0: box = 2Mcos2φ(sin4φ+cos4φ) > 2Mcos2φ = minV
  (4φ ∈ (4π/9, π/2) で sin4φ+cos4φ > 1)。
- **帰結**: q0 族は勝者 (s=2・s=4 ep>0) か第二値
  min{minV, F4box} より厳密に上。**どの偶数 s でも
  第二値達成集合に属さない**。

### 訂正 (addendum 事前分析の符号誤り)

s=4 ep<0 の順位は box_q0 > minV が正しい
(cos(4π/9) = +0.1736 を負と誤認した事前分析の誤りを
sweep の rankOK 不一致 369 (= s4n 全数) が検出)。
addendum (ccc4207) は box_q0 = cot2φ·D(T) > D(T) の
D(T) 比較のみを主張しており影響なし。
F4 の ep<0 整数式も N²[Re+Im]((A+Bi)^{s−2}) +
N³[Re−Im]((A+Bi)^{s−4}) に訂正 ([cos−sin] → [cos+sin]。
enum の second 不一致が検出)。

### 機械検証 [COMPUTED]

- sweep: 10310/10310 (閉形式 BigInt 一致 + 順位)。
- enum-small: 762/762 (s=6,8,10 完全列挙。
  D < second < box_q0 と second = min{minV,F4})。
- enum-big: 22/22 (s=12,14,16)。
- certify: allOK (§5 定数の厳密有理数検証)。
- すべて決定性 2 回バイト一致 (md5 記録)。

## 残課題

- box_q0 > F4 (s≥6) の証明 (sweep 9154/9154 [COMPUTED]。
  s=6 ep>0 は cosδ ≥ cos(5π/22) ≈ 0.756 vs F4/M ≤ 0.732 で
  認証定数による証明が見える)。
- Θ = (s+4)φ/2 位相図の T 族・F4 族・minV 族への拡張。
- 11×11 接続: box_q0 閉形式は D 側探索の追加枝刈り候補。

詳細は kit `research/experiments/q0-general-2150z-20261219/`
(proof.md・README.md・MANIFEST-sha256.txt・scripts 2・outputs 4)。
