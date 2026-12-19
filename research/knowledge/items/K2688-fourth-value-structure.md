---
id: K2688
title: "Y 族 (第四値達成族, s≥8) + apex 族 (s=6) の特定 + 第四値法則 Fourth = M·[g(2φ−e) − f((s−4)φ)] (両分岐統一) + 系 FOURTH (q0 族は第四値にもならない, rank ≥ 5, 偶数 s∈[8,30]両分岐+s=6 ep<0) + s=6 ep>0 で q0 rank = 4 exactly (系 THIRD sharp): 第四値達成 5 点集合は s≥8 で {r(k−3)a, r(k−2)a, r(k−2)b, r(k−1)a, r(k−1)b} (ep>0) / {r(k−3)a, r(k−2)a, r(k−1)a, r(k−1)b, rk a} (ep<0) + 鏡像 16 集合 (すべて corner block {r(k−3)..rk}×{a,b} の 5 点部分集合)、s=6 で apex 族 {apex±, r(k−3)a, r(k−3)c, rk b, rk d} (ep>0, box = box_q0 = 2Im(z^{s+2})) / {apex±, r(k−3)a, r(k−3)c, r(k−2)a, r(k−2)c} (ep<0, box = 2N²Im(z^{s−2}), u-span = v-span = 2sin4φ)。整数形: ep>0: Fourth = N²[Re+Im](z^{s−2}) − N³[Im−Re](z^{s−4})、ep<0: Fourth = [Im−Re](z^{s+2}) − N³[Im−Re](z^{s−4})。系 FOURTH chain: ep<0: D < minV < V_X < Y < box_q0 (Lemma XY: Y−X = M[g(δ)−g(e)] > 0 は単調性のみで全称、δ=2φ−e > e ⟺ φ > e)、ep>0: D < min{minV,F4} < max{minV,F4} < Y < box_q0 (I1: Y−F4 = M[g((s−2)φ)+cos(sφ)−sin(sφ)] 積和公式で (s−4)φ 項が崩壊、I2/I3 機械区間認証)、s=6 ep<0: apex chain (I7: H = 2cos2φ(1−2sin2φ) + ∫₀^e g(2φ−t)dt ≥ 5e/4 > 0 の積分論法、e→0 でも正で一様分割認証不能の正体)。s=6 ep>0 は 161 spot すべて fourth = box_q0 で q0 rank = 4 exactly → 系 THIRD の rank ≥ 4 は s=6 ep>0 で sharp [COMPUTED]。block containment: s≥8 は第一〜第四値がすべて block 56 部分集合の box 値 (first-4)、s=6 は第一〜第三値のみ (第四値は apex 族が block 外から達成)。RANK+F4RANK+THIRD+FOURTH で q0 族は勝者・第二値・第三値・第四値いずれでもない (s∈[8,30]両分岐+s=6 ep<0) [PROVED]、第四値法則・達成族・containment・rank=4 は 794 spot 完全列挙 + 9154 spot pin [COMPUTED]"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- y-family
- apex-family
- fourth-value
- closed-form
- integer-form
- even-s-generalization
- rank-structure
- block-containment
- machine-certified
relations:
- type: extends
  target: K2687
  note: 系 THIRD (rank ≥ 4) を rank ≥ 5 に拡張し、s=6 ep>0 で rank = 4 exactly を特定して sharpness を確定。X 族・V_X・NOCOLLIDE・minV ≠ F4 を chain で再使用。Lemma XY (Y−X = M[g(δ)−g(e)] > 0) は単調性のみで全 s≥6 ep<0 に成立
- type: extends
  target: K2682
  note: 第二値法則 (second = min{minV,F4}) と F4 族を chain の左端で再使用。第四値法則で第二値法則を 794 spot で再検証
- type: extends
  target: K2685
  note: rung 補題の (u,v) 値と box_q0 両分岐閉形式 (ep>0: 2M cos(2φ+e)、ep<0: M[cos(2φ−e)−sin(2φ−e)+g(2φ)]) を Lemma Y1 と I1-I4 で再使用
- type: extends
  target: K2686
  note: F4RANK の F4/M = 2sin2φ·g((s−2)φ) 形式を I1 で再使用
- type: related
  target: K2681
  note: SHARP-core の順位構造を第四値まで完成 (s∈[8,30]両分岐+s=6 両分岐で q0 族は 4 番目までの値すべてに厳密に上、s=6 ep>0 は 4 番目で一致)
artifacts:
- path: research/experiments/fourth-2355z-20261219/proof.md
  role: proof
  note: §0 記法・rung 補題、§1 Y 族定義と妥当性、§2 角度の統一 (両分岐で v-原子 max が g(2φ−e) に統一)、§3 Lemma Y1 (v-原子順序・span 崩壊・u<v)、§4 整数形 (両分岐+s=6 apex・手計算厳密一致 4 件)、§5 系 FOURTH (chain 両分岐+s=6 ep<0、I7 積分論法)、§6 s=6 ep>0 rank=4 exactly、§7 達成族・block containment、§8 認証定数 412 項目、§9 機械検証、§10 既存成果、§11 慣例開示
- path: research/experiments/fourth-2355z-20261219/scripts/fourthrank.js
  role: verifier
  note: enum / sweep / factor / certify の 4 モード。enum は 794 spot 完全列挙で第四値法則・達成族特定・block containment・rank を検証、sweep は 9154 spot で canonical 集合の box5 が閉形式に BigInt 一致 (ground-truth pin)、factor は 576 点 float grid、certify は 412 項目の厳密有理数区間認証 (角度を kπ/2 で正確簡約、Maclaurin 次数 10・剰余 x^12/12!、π ∈ (333/106, 355/113)、窓 64 分割)。決定性 2 回バイト一致
- path: research/experiments/fourth-2355z-20261219/outputs/fourth-enum.json
  role: certificate
  note: 794 spot (s=6: 319 / s=8: 316 / s=10: 127 / s=12: 32) 完全列挙。fourthLaw 794/794・達成集合数 (s≥8: 16, s=6: 2) 794/794・canonical 一致・block containment・third < fourth・第二値/第三値法則再検証・rank5 (s≥8) 475/475・rank4exact+rank5 (s=6) 319/319・boxEqFourth (s=6 ep>0) 161/161 すべて allOK
- path: research/experiments/fourth-2355z-20261219/outputs/fourth-sweep.json
  role: certificate
  note: 9154 spot (B≤60 A≤1200, 偶数 s 6..30)。canonical pin 9154/9154・q0set pin (s=6) 717/717・third < fourth 9154・box_q0 vs fourth (s≥8+s=6ep<0: >, s=6 ep>0: =) 9154。最小マージン 19,880 at (6,4,1) s=6 ep<0
- path: research/experiments/fourth-2355z-20261219/outputs/fourth-factor.json
  role: data
  note: 576 点 float factor grid。span 恒等式 (box = 閉形式) 576/576・u ≤ v 576/576・I1-I4/I6/I7 margin 事前確認 (ep>0 は O(1/s²) 縮小、s=30: 0.0138、s6epN min I6=0.056 I7=0.0060)
- path: research/experiments/fourth-2355z-20261219/outputs/fourth-certify.json
  role: certificate
  note: 412 項目 allOK。ep>0 (s=8..30): v-原子 7+u-原子 7+v_gt_u+I1+I2+I3 (17/s)、ep<0: v-原子 7+u-原子 7+v_gt_u+I4 (16/s)、s=6 ep<0: I6 + point 定数 3 件 (g(3π/26) > 5/4 など)。代表値 I1(s=8) ≈ 0.1556
---

## 内容

K2687 (2310z) の次の順位構造 (第四値) を特定し、q0 族の rank を
5 以上に確定した (偶数 s ∈ [8,30] 両分岐 + s=6 ep<0)。
さらに s=6 ep>0 では rank = 4 exactly であることを特定し、
系 THIRD の rank ≥ 4 が sharp であることを示した。

### Y 族 (第四値達成族, s≥8) の特定

第四値を達成する 5 点集合は k ≥ 5 (s ≥ 8) で常に

- ep>0: {r(k−3)a, r(k−2)a, r(k−2)b, r(k−1)a, r(k−1)b}
- ep<0: {r(k−3)a, r(k−2)a, r(k−1)a, r(k−1)b, rk a}

とその鏡像を含む **16 集合 (Y 族)**。すべて corner block
{r(k−3), ..., rk} × {a, b} (8 点) の 5 点部分集合、またはその
x-鏡像 (c/d 側 block)。794 spot 完全列挙で達成集合の全列挙と厳密一致。

### 第四値法則 (両分岐統一閉形式) [COMPUTED]

**Fourth = M·[g(2φ−e) − f((s−4)φ)]** (s≥8、f = sin−cos、g = sin+cos)。

核心は角度の統一: ep>0 では v-原子 max = g((s−2)φ) = g(2φ−e)
(g の π/2 対称性)、ep<0 では v-原子 max = f((s+2)φ) = g(2φ−e)。
両分岐で v-原子 min = f((s−4)φ)。整数形:

- ep>0: Fourth = N²·[Re+Im](z^{s−2}) − N³·[Im−Re](z^{s−4})
- ep<0: Fourth = [Im−Re](z^{s+2}) − N³·[Im−Re](z^{s−4})

手計算厳密一致: (5,1) s=8 ep>0 → 15,412,800、
(16,3) s=8 ep<0 → 1,700,824,736,754。

**s=6 は別構造 (apex 族)**:
- ep>0: 達成族 {apex±, r(k−3)a, r(k−3)c, rk b, rk d} の 2 集合、
  box 値 = box_q0 = 2·Im(z^{s+2}) (s=6 における q0 族の index 構造特定)。
- ep<0: 達成族 {apex±, r(k−3)a, r(k−3)c, r(k−2)a, r(k−2)c} の 2 集合、
  box 値 = 2N²·Im(z^{s−2}) (u-span = v-span = 2sin4φ)。
  手計算: (4,1) → 138,720、(15,4) → 5,826,685,920。

### Lemma Y1 [PROVED]

Y 族の v-原子順序 (min = f((s−4)φ)、max = g(2φ−e)) は
単調性 (cos−sin の減少性・g の (0,π/4) 増加性) で示せる比較が多く、
f((s+2)φ) vs f((s−2)φ) 等の一部と u-span < v-span は
機械区間認証 (s∈[8,30]) による。v-span は統一形に崩壊し、
box(Y 族) = Fourth。

### 系 FOURTH (q0 rank ≥ 5) [PROVED]

- **ep<0 (s≥6)**: D < minV < V_X < Y < box_q0。
  **Lemma XY [全称・機械不要]**: Y − X = M·[g(δ) − g(e)] > 0
  (δ = 2φ−e > e ⟺ φ > e、両者 ∈ (0, π/4)、g 増加)。
  I4 (box_q0 − Y > 0) は機械区間認証 (s∈[8,30])。
- **ep>0 (s≥8)**: D < min{minV,F4} < max{minV,F4} < Y < box_q0
  (minV ≠ F4 は K2687 NOCOLLIDE)。
  I1: Y − F4 = M·[g((s−2)φ) + cos(sφ) − sin(sφ)] > 0
  (積和公式で (s−4)φ 項が崩壊する美しい形)、I2/I3 とともに機械認証。
- **s=6 ep<0**: D < minV < V_X < apex4th < box_q0。
  I7 は積分論法: H = box_q0 − apex4th = H(φ,0) + ∫₀^e g(2φ−t)dt、
  H(φ,0) = 2cos2φ(1−2sin2φ) ≥ 0、積分項 ≥ e·g(3π/26) > 5e/4 > 0。
  e → 0 でも正だが一様分割の機械認証が困難な理由がこれで説明される。

よって **q0 族は第四値にもならない (rank ≥ 5)**:
偶数 s ∈ [8,30] 両分岐 + s=6 ep<0 [PROVED]。
s > 30 は主張しない (factor grid で I1-I4 下界は O(1/s²) > 0 の
漸近証拠のみ)。

### s=6 ep>0: q0 rank = 4 exactly [COMPUTED] → 系 THIRD sharp

161 spot (enum) すべてで fourth = box_q0、達成集合は apex 族 2 集合のみ。
sweep でも s=6 717 spot (両分岐) で apex 集合の box5 === box_q0。
**系 THIRD (K2687) の rank ≥ 4 は s=6 ep>0 で sharp**。
「第三値と box_q0 の間に達成値がない」gap 主張を含むため
全称化は有限列挙 [COMPUTED] とする。

### block containment [COMPUTED]

s≥8 では全盤面の第一〜第四値が corner block の 56 部分集合の
box 値に一致 (first-4 containment)。s=6 は第一〜第三値のみ
(第四値は apex 族が block 外から達成)。11×11 長期レーンへの
接続: block 局在は大盤面での値域計算を block 8 点に帰着させる
枝刈りとして使える。

### 機械検証 [COMPUTED]

enum 794 spot (第四値法則・達成族・containment・rank・第二値/第三値法則
再検証 allOK)、sweep 9154 spot (canonical pin・q0set pin・box_q0 比較)、
factor 576 点、certify 412 項目 (厳密有理数区間、角度は kπ/2 正確簡約、
Maclaurin 剰余評価、窓 64 分割で全成功)。決定性 2 回バイト一致。
手証明の形式検証は未実施 (慣例開示)。
