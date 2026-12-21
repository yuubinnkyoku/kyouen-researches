---
id: K2686
title: "定理 F4RANK (q0 族は F4 族にも厳密に勝る, 偶数 s≥6) [PROVED] + Lemma D0 (box−F4 差恒等式) + F4 整数形 (両分岐, ep>0 は列挙 pin) + ep=0 s=6 共鳴点 box_q0 = F4 = √3M + minV 統一形 2Msin(2φ+e) + s=4 逆転 (スコープ sharp): ep>0 は 2cos(5π/22) > 1.511 > (1+√3)sin(2π/11) の認証定数、ep<0 s=6 は Lemma D0 が θ₂ = π/4・θ₁ = 2φ に退化して D = 2√2M sin(π/6−e/3)[cos(π/4)−sin(π/4−e)] > 0 (e ∈ (0, π/26])、ep<0 s≥8 は box/M > 1+√2sin(π/8) > 1.541 > 1.421 > F4/M。RANK (K2685) と第二値法則 (K2682) と合わせ q0 族は偶数 s≥6 全有理 spot で勝者にも第二値にもならない (s=6,8,10 の 762 spot 有限列挙では第三値にもならない)。F4 整数形: ep>0 4AB·N·[Re+Im]((A+Bi)^{s−2}) (N 冪 s 非依存, (6,1) s=10 完全列挙で second = 2,023,788,408 として地面真理 pin)、ep<0 2(A+B)·N²·Re((A+Bi)^{s−3}) (K2685 記録形と代数一致, N² は s 非依存で claim 2200z 仮記載の N^{k−2} の訂正)"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- f4-family
- closed-form
- integer-form
- second-value
- third-value
- even-s-generalization
- sharpness-boundary
relations:
- type: extends
  target: K2685
  note: §8 残課題 1「box_q0 > F4 (s≥6) の証明」の解決。定理 RANK (box_q0 > minV) の F4 側補完で、q0 族の非勝者・非第二値が s≥6 全域で確定。box_q0 閉形式・sign(ep) = −sign(Re((A+Bi)^s)) の整数判定を再使用。ep<0 F4 整数形は K2685 記録形 N²[Re+Im]((A+Bi)^{s−2})+N³[Re−Im]((A+Bi)^{s−4}) と代数一致 (sweep 4573 spot BigInt 全一致)
- type: extends
  target: K2682
  note: F4 両分岐閉形式の整数化。ep>0 整数形 4AB·N·[Re+Im]((A+Bi)^{s−2}) は本項が初めて (列挙 pin 済み)。第二値法則 second = min{minV, F4} を 762 spot (K2682 の 581 を超える拡張ドメイン) で独立再検証
- type: related
  target: K2681
  note: SHARP-core s≥6 において D = D(T) (左端)・second・(有限検証) third のすべてに q0 族が厳密に上。F4 側の隙間を埋めて順位構造を完成
- type: related
  target: K2680
  note: (u,v) box 評価 (box 補題) と D = D(T) の順位左端性を再使用
- type: related
  target: K2683
  note: s=4 での F4 形式的値との逆転 (両分岐 box_q0 < F4, sweep 743 spot + factor grid) を記録し定理 F4RANK の s≥6 スコープが sharp であることを裏付け。s=4 での F4 族達成可能性は未確定のまま
artifacts:
- path: research/experiments/f4rank-2200z-20261219/proof.md
  role: proof
  note: §2 補題 E0 (Niven による ep≠0・境界非達成)、§3 F4 整数形 (両分岐, 代数導出+列挙 pin)、§4 定理 F4RANK ((a) ep>0 認証定数、(b) Lemma D0 導出と s=6 因数分解、(c) s≥8)、§5 帰結 (順位確定・ep=0 s=6 共鳴点・minV 統一形・s=4 逆転)、§6 認証定数 (π 交互級数の BigInt 有理数認証)、§7 機械検証、§8 既存成果、§9 慣例開示
- path: research/experiments/f4rank-2200z-20261219/scripts/f4rank.js
  role: verifier
  note: sweep / factor / certify / enum / enummerge の 5 モード。sweep は B≤60 A≤1200 gcd=1 偶数 s∈[2,30] の 10310 spot で box_q0 (K2685 形) vs F4 (本項整数形) の BigInt 比較 + minV 再検証 + float 十字検査 + bound chain 経験確認。factor は恒等式 grid 672 点 (maxErr < 10⁻¹⁵)。certify は 28 項目の厳密有理数認証。enum は s=6,8,10 完全列挙 762 spot (box_q0 > third は新規)。決定性 2 回バイト一致
- path: research/experiments/f4rank-2200z-20261219/outputs/f4-sweep.json
  role: certificate
  note: 10310 spot (s2 413 / s4p 374 / s4n 369 / s≥6 ep>0 4581 / ep<0 4573)。s≥6 9154/9154 で box>F4・box>minV、F4 両形式一致 4573/4573、float 一致 10310/10310。最小マージン box−F4 = 8320 (相対 2.14×10⁻⁵)。s=4 両分岐逆転 374+369
- path: research/experiments/f4rank-2200z-20261219/outputs/f4-factor.json
  role: data
  note: 恒等式 grid 672 点 allOK (ep>0 差恒等式 s≥6・s=4 ep>0 逆転式 D = 2sin2φ[1−g̃(2φ−e)]・Lemma D0・s=6 因数分解 24/24・minV 統一形 672/672・ep=0 境界 tie は s=6 のみ)
- path: research/experiments/f4rank-2200z-20261219/outputs/f4-certify.json
  role: data
  note: 認証定数 28 項目 allOK (333/106 < π < 22/7、2cos(5π/22) > 1511/1000、(1+√3)sin(2π/11) < 14781/10000、√2sin(π/8) > 541/1000、2cos(5π/17)g̃(π/16) < 14201/10000、整数単調条件)
- path: research/experiments/f4rank-2200z-20261219/outputs/f4-enum.json
  role: data
  note: s=6 (319) / s=8 (316) / s=10 (127) 完全列挙 762 spot。D < second・second = min{minV, F4}・box_q0 > third (新規)・box_q0 > F4 すべて 762/762。補助統計 third = max{minV, F4} は約半数の spot
---

## 内容

K2685 §8 残課題 1「box_q0 > F4 (s≥6) の証明」を解決し、
q0 族の順位構造 (s≥6) を完成させた。

### 定理 F4RANK [PROVED]

偶数 s≥6・有理 t ∈ (0,1) で box_q0 > F4 (両分岐・厳密)。

- **(a) ep>0**: box_q0/M = 2cosδ₊ ≥ 2cos(5π/22) (δ₊ = (s+2)φ−π/2 ≤
  5π/(4s−2) ≤ 5π/22 < π/2)。F4/M = 2sin2φ·g̃(2φ−e) ≤ (1+√3)sin(2π/11)
  (sin2φ ≤ sin(2π/(2s−1)) ≤ sin(2π/11)、2φ−e = π/2−(s−2)φ ∈
  [3π/(4s−2), π/s] ⊂ (0, π/6] で g̃ 単調増加、g̃(π/6) = (1+√3)/2)。
  認証: 2cos(5π/22) > 2cos(5/7) > 2S₃(5/7) > 1.511 >
  2.7321·0.541 > (1+√3)sin(2π/11)。
- **(b) ep<0, s=6**: Lemma D0 (差恒等式)
  (box−F4)/M = 2√2[sinθ₁cosθ₂ − sin2φ·sin(π/4−e)]、
  θ₁ = π/4−φ−e/2、θ₂ = 3φ+e/2 (積和公式による直接展開で証明)。
  s=6 では e = π/2−6φ より θ₂ = π/4・θ₁ = 2φ がちょうど成立し
  D = 2√2M·sin(π/6−e/3)·[cos(π/4)−sin(π/4−e)]。
  e ∈ (0, π/26] (φ ∈ [π/13, π/12)、境界は Niven で非達成) で両因数が
  厳密に正。ep→0 で D→0。
- **(c) ep<0, s≥8**: box_q0/M = cosδ₋−sinδ₋+g̃(2φ) >
  cos(π/8)−sin(π/8)+1 = 1+√2sin(π/8) > 1.541
  (δ₋ = 2φ−e < 2π/(2s+1) ≤ 2π/17 < π/8、g̃(2φ) > 1)。
  F4/M = 2cos((s−3)φ)g̃(φ) < 2cos(5π/17)g̃(π/16) < 1.421
  ((s−3)φ ∈ (5π/17, π/2)、φ < π/(2s) ≤ π/16)。

### 帰結

1. RANK + F4RANK + 第二値法則より **q0 族は偶数 s≥6 全有理 spot で
   勝者にも第二値にもならない** [PROVED]。
   762 spot 有限列挙では第三値にもならない [COMPUTED]
   (third > box_q0 の全称証明は次課題: 第三値候補族が未特定)。
2. **ep=0 s=6 共鳴点** [COMPUTED, 境界非達成]: φ = π/(2s) で
   box_q0 = 2Mcos(π/s)、F4 = 2cos((s−3)π/(2s))g̃(π/(2s)) は
   s=6 でともに √3M (唯一の tie)、s≥8 では box > F4。
   (b) の D→0 と整合し、s=6 が F4 との最接近点であることを定量化。
3. **minV 統一形** [PROVED]: 両分岐で minV = 2Msin(2φ+e)
   (K2679 の 2 分岐形の崩壊)。
4. **s=4 逆転** [COMPUTED]: 両分岐で box_q0 < F4 (形式的値)。
   スコープ s≥6 は sharp。

### F4 の整数形 (本項の副産物)

- ep>0: F4 = 4AB·N·[Re+Im]((A+Bi)^{s−2})。N 冪は k−1−(s−2)/2 = 1 で
  s 非依存。(6,1) s=10 ep>0 (F4 < minV の spot) の C(26,5) 完全列挙で
  second = 2,023,788,408 として地面真理で pin (ep>0 整数形の列挙 pin は初めて)。
- ep<0: F4 = 2(A+B)·N²·Re((A+Bi)^{s−3})。N 冪は k−(s−2)/2 = 2 で
  s 非依存 (claim 2200z 仮記載の N^{k−2} の訂正。s=6 (k=4) では
  偶然一致していたため probe では検出されず、s=14 で発覚)。
  K2685 記録形と代数一致・sweep 4573 spot 全一致。

### 機械検証 [COMPUTED]

sweep 10310 spot (s≥6 9154 全て box>F4・box>minV、最小マージン 8320)、
factor grid 672 点 allOK (maxErr < 10⁻¹⁵)、certify 28 項目 allOK、
enum 762 spot (D < second = min{minV,F4} < third < box_q0)。
決定性 2 回バイト一致。手証明の形式検証は未実施 (慣例開示)。
