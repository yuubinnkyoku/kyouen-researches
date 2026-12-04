---
id: K1671
title: "3×m・q=4 欠損率 δ(m)=1−F(m)/C(m,3)³ は Θ(1/m)・密度→1（証明）、N220 台形閉形式、IE 第1・2次項の厳密表 m=7..23、一般 q∈{4,5,6} の δ_q=O(1/m^{q−3})"
kind: proposition
date: 2026-12-04
experiment: research/experiments/three-row-q4-deficiency-asymptotics-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [q4 deficiency asymptotics, 3xm q4 density limit, trapezoid closed form N220, chord alignment lemma, IE first second order q4]
relations:
- type: extends
  target: K1670
  note: "K1670 が計上した F(3,4,m) m=16..20 と目録 m≤23 を入力として欠損率を構造分解。K1670 の限界欄に未実施とあった第1次項分解を実施し漸近定理まで到達"
- type: depends_on
  target: K1658
  note: "F 表 m=5..15・完全目録生成法を継承。K1658 の漸近密度 F(w,q,m)~C(m,q−1)^w 主張の w=3,q=4 における精密化（密度→1・欠損 Θ(1/m)）"
- type: related
  target: K1667
  note: "q=6 では δ/δ₁→1 が m≈100 で既に到達していたのに対し、q=4 は δ₁=Θ(1/m) の低速レジメ（m=20 で δ/δ₁=0.565・δ₁=1.33>1 の飽和域）。本項の一般 q 上界は q=6 で O(1/m³) を与え K1667 の観測と整合"
- type: related
  target: K0302
  note: "m≥24 では行フル9石=極大安全配置の総数が F(3,4,m) に一致するため、密度→1 は『行フル配置に占める極大安全配置の割合→1』を意味する"
artifacts:
- path: research/experiments/three-row-q4-deficiency-asymptotics-20261204/README.md
  role: proof
  note: "補題・定理の証明、IE 厳密化の方法、検証、再現コマンド、限界"
- path: research/experiments/three-row-q4-deficiency-asymptotics-20261204/output/deficiency3_m7_23.json
  role: data
  note: "δ₁・δ₂（重複サイズ別分割付き）m=7..23 の整数厳密値"
- path: research/experiments/three-row-q4-deficiency-asymptotics-20261204/output/trapezoid_check_m7_23.json
  role: data
  note: "台形族 m=7..23 全メンバーの整数幾何共円検証・目録一致（all true）"
- path: research/experiments/three-row-q4-deficiency-asymptotics-20261204/output/n220_closed_form.json
  role: data
  note: "N220 閉形式 3·Σf² と目録 s220 の全点一致"
- path: research/experiments/three-row-q4-deficiency-asymptotics-20261204/output/summary_deficiency_q4.json
  role: data
  note: "要約表（δ・比・Bonferroni・Poisson 近似）"
- path: research/experiments/three-row-q4-deficiency-asymptotics-20261204/scripts/deficiency3_q4.js
  role: verifier
  note: "δ₁・δ₂ 整数厳密計算（対重複分割）"
- path: research/experiments/three-row-q4-deficiency-asymptotics-20261204/scripts/trapezoid_check_q4.js
  role: verifier
  note: "台形族列挙・from-scratch 幾何検証・目録照合"
- path: research/experiments/three-row-q4-deficiency-asymptotics-20261204/scripts/n220_closed_form.js
  role: verifier
  note: "N220 閉形式検証"
- path: research/experiments/three-row-q4-deficiency-asymptotics-20261204/scripts/deficiency_q4.js
  role: verifier
  note: "第1次項（形状別閉形式・F表内蔵）"
status: proved
---

# 3×m・q=4 欠損率の漸近構造

## 主張

3×m・q=4（各行3石の行フル9石）に対し F(m) を安全配置数、
δ(m) = 1 − F(m)/C(m,3)³ を欠損率とすると：

1. **δ(m) = Θ(1/m)**。明示的な定数付きで
   13.5/m − O(1/m²) ≤ δ(m) ≤ 486/m（十分大きい m）。
2. **密度→1**: F(m)/C(m,3)³ → 1 (m→∞)。
3. **δ/δ₁ → 1**（δ₁ は第1次 IE 項 = 原子のユニオン項）。
4. **一般 q**: 3行・q点円 q∈{4,5,6} で δ_q = O(1/m^{q−3})、密度→1。
   q≥7 は円が3行と交わる点数≤6のため原子なし。

いずれも有限実験ではなく全称命題として証明する（下記）。
経験的補足（computed）: δ₁·m は 40.2(m=7)→25.6(m=23) と単調減少、
δ₂/(δ₁²/2) ≈ 1.09〜1.11、|A∩B|≥1 の対が δ₂ の 97〜98%。

## 証明

**補題A（行カウント簡約）**。セル集合 S の行 r の点数を c_r とすると、
S の全セルを石として含む行フル配置数は行ごとに独立で
Π_r C(m−c_r, 3−c_r)（c_r>3 なら 0）。よって任意のセル集合族の
同時確率は行ごとの点数のみで決まり、IE の各次は分母 C(m,3)³ の
整数として厳密計算できる（double で 2^53 未満）。

**補題B（弦整列）**。(2,2,0) 形の共円4点集合（行 r1<r2 に各2点、
第3行に0点、列 a<b・c<d）について：
(⟸) a+b = c+d なら共円。円の中心 (h,k) は弦 [(a,r1),(b,r1)] の
垂直二等分線 x=(a+b)/2 上にある。a+b=c+d なら行 r2 の弦の
垂直二等分線も同一の鉛直線なので、中心を x=(a+b)/2 上に取れば
2つの弦の等距離条件は k の一次方程式（r1≠r2 なので常に可解）で
4点全てが等距離になる。
(⟹) 共円なら中心は両弦を垂直二等分するので a+b = 2h = c+d。
よって (2,2,0) 原子 = 中央整列4点集合（凸二等辺台形）であり

N220(m) = 3·Σ_s f_m(s)², f_m(s) = #{(x,y): 0≤x<y≤m−1, x+y=s}

は閉形式（3は行対の選択）。m=7..23 全点で目録の s220 計数と一致、
台形族の全メンバーを整数幾何検証でも共円確認済み。

**定理1（原子数）**。N(m) = Θ(m³)。
上界: 各円は3つの水平線と各行高々2点で交わるので k≤6。
各3点組は高々1円上にある（非共線なら一意、共線なら0）ので
Σ_c C(k_c,3) ≤ C(3m,3)。C(k,4) = C(k,3)(k−3)/4 ≤ (3/4)C(k,3) (k≤6) より
N = Σ_c C(k_c,4) ≤ (3/4)C(3m,3) = O(m³)。
下界: N ≥ N220 = 3Σf² ≥ 3(Σf)²/(2m−3) ≥ 3m(m−1)²/8 = Ω(m³)
(Cauchy–Schwarz、Σf = C(m,2) = m(m−1)/2)。

**定理2（δ の上下界）**。原子 A の形状は (2,2,0)/(2,1,1) のみで
p220 = [6/(m(m−1))]² > p211 = 54/(m³(m−1)) (m≥4)。ゆえに
δ ≤ δ₁ ≤ N·p220 ≤ (3/4)C(3m,3)·36/(m²(m−1)²) ≤ 486/m。
下界は Bonferroni δ ≥ δ₁ − δ₂ から。δ₁ ≥ N220·p220 ≥ 13.5/m。
δ₂ は対を重複 |A∩B|=t∈{0,1,2,3} で分割する：
t=0（互いに素）は行ごとの超幾何因子の単調性
C(m−a−b,3−a−b)C(m,3) ≤ C(m−a,3−a)C(m−b,3−b)
(a,b∈{0,1,2}、全ケース確認) から P[A∧B] ≤ P[A]P[B] ゆえ
寄与 ≤ δ₁²/2。t≥1 は「点 p を含む原子数 ≤ 10·C(3m−1,2) = O(m²)」
（p を含む円は他2点で高々 C(3m−1,2) 個、各円の p を含む
4点部分集合は C(k−1,3)≤10）と |A∪B| の行カウント上限から
各 t とも O(1/m²)。よって δ₂ = O(1/m²) となり
δ ≥ 13.5/m − O(1/m²) = Ω(1/m)。□
（t≥1 の定数は粗いが漸近オーダーには十分。）

**系（δ/δ₁→1）**。δ₂/δ₁ ≤ δ₁/2 + O(1/m) → 0 より
δ₁ − δ₂ ≤ δ ≤ δ₁ の両側から δ/δ₁ → 1。

**定理3（一般 q）**。q∈{4,5,6} では原子の形状は
q=4: (2,2,0)/(2,1,1)、q=5: (2,2,1)、q=6: (2,2,2) に限られる。
N_q = Σ_c C(k_c,q) ≤ ρ_q·C(3m,3)（ρ_4=3/4, ρ_5=3/10, ρ_6=1/20）。
最大原子確率は閉形式で
p4 = [6/(m(m−1))]²、p5 = [20/(m(m−1))]²·(5/m)、p6 = [30/(m(m−1))]³。
ゆえに δ_q ≤ ρ_q·C(3m,3)·p_q = O(m³·m^{−q}) = O(1/m^{q−3}) → 0。□

## 厳密 IE 表（computed・m=7..23）

δ₁・δ₂ は補題Aにより整数厳密（実験 output/deficiency3_m7_23.json）。

| m | 原子数 | δ₁ | δ₂ | δ₁−δ₂ | δ（F既知） |
|---|---|---|---|---|---|
| 7 | 250 | 5.7376 | 18.262 | −12.52 | 0.99851 |
| 10 | 687 | 3.4453 | 6.564 | −3.118 | 0.97658 |
| 13 | 1427 | 2.3630 | 3.112 | −0.749 | 0.91905 |
| 16 | 2562 | 1.7764 | 1.746 | 0.030 | 0.84647 |
| 18 | 3579 | 1.5183 | 1.269 | 0.249 | 0.79723 |
| 20 | 4850 | 1.3289 | 0.967 | 0.362 | 0.75145 |
| 21 | 5575 | 1.2475 | 0.851 | 0.396 | （計算中） |
| 23 | 7254 | 1.1144 | 0.678 | 0.436 | （計算中） |

- δ₂ の内訳: |A∩B|=0/1/2/3 の寄与は m=20 で
  0.018/0.326/0.451/0.172（重複対が 97.5%）。
- δ₂/(δ₁²/2) = 1.1095(m=7)→1.0922(m=23)。
- Poisson 近似 δ ≈ 1−e^{−δ₁} は m=7..20 で誤差 ≤ 0.017（経験則・非定理）。
- δ₁·m: 40.2→25.6。220寄与は閉形式から →18、
  211寄与は m=23 で 7.17（→ 約6?）。lim δ₁·m の存在と値は未確定。

## 限界

- δ₂ = O(1/m²) の t≥1 部の定数は粗い（~10⁷/m² 級）。Bonferroni 区間を
  実用域で狭めるには δ₃（クラスター展開）が必要。
- N211 の漸近定数（≈0.11m³?）と lim δ₁·m（≈24-25?）は未確定。
- q=5,6 の Θ 下界（δ_q = Ω(1/m^{q−3}) を与えるリッチ円族の構成）は未解決。
- F(3,4,m) m≥24（K0302 の意味で総数）への外挿には目録 m≥24 が先決。
  本定理より F(m) ~ C(m,3)³(1−δ₁(m))・δ₁~K/m という予測形式は得られる。

## ステータスの内訳

- 定理1〜3・系: 証明済み（本項目 status: proved の根拠）。
- IE 表 m=7..23: 有限計算（computed）。
- Poisson 近似・δ₁·m 極限・N211 定数: 観察・予想（本文中に明示）。
