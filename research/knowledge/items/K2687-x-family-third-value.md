---
id: K2687
title: "X 族 (第三値達成族) の特定 + 定理 XV (box_q0 > box(X 族), 偶数 s≥6) + 定理 NOCOLLIDE (minV ≠ F4, 有理根定理による無条件証明) + 系 THIRD (q0 族は第三値にもならない, rank ≥ 4) [PROVED]: 第三値達成 5 点集合は {r(k−3)a, r(k−2)a, r(k−1)a, r(k−1)b, rk b} + Klein 軌道の 4 集合 (k≥4)、box 値 X は ep>0 で F4 と恒等 (X 族 = F4 族)、ep<0 で X = 2N(A²+2AB−B²)Re((A+Bi)^{s−2}) = minV·g(2φ) (整数恒等式 X·N = minV·(A²+2AB−B²))。XV の ep<0 証明: box_q0/M − X/M = cosδ−sinδ + g(2φ)(1−2sin(e+2φ)) が s=6 で (√3−1)/2 − ((1+√3)/2)(2sin(5π/26)−1) > 0.178 > 0、s≥8 で > cos(π/8)−sin(π/8) > 0.54、w-span ≤ √2−(cos e−sin e) < 0.545 < 1 ≤ box_q0/M。NOCOLLIDE: minV−F4 = −2F_s (F_s = Re(z^{s−2})C1 − Im(z^{s−2})D1, C1 = Re(z⁴)+2ABN, D1 = Im(z⁴)−2ABN) で f_s(t) = F_s(1,t) ∈ Z[t] は c₀=1・首項±1 → 有理根 ±1 のみ → 0<B<A で F_s ≠ 0。s ≡ 2 (mod 4) では境界 A=B でのみ衝突 (f_s(1) = 4Im((1+i)^{s−2}) = 0、例 (1,1) s=6 で minV = F4 = −32) で mod-p 証明書不可能の正体。RANK+F4RANK+THIRD で q0 族は偶数 s≥6 全有理 spot で勝者・第二値・第三値いずれでもない [PROVED]。第三値法則 third = ep>0 ? max{minV,F4} : min{F4,X} は 794 spot (s=6,8,10,12) で [COMPUTED]"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- x-family
- f4-family
- third-value
- closed-form
- integer-form
- even-s-generalization
- rational-root-theorem
- rank-structure
relations:
- type: extends
  target: K2686
  note: §残課題「第三値候補族の特定 + box_q0 > third の全称証明」を完全解決。762 spot 有限列挙 [COMPUTED] だった q0 非第三値が全称 [PROVED] に昇格。ep>0 の X = F4 恒等式 (g((s−2)φ) = g(2φ−e)) と F4RANK を再使用。mod-p 証明書の noCert (s ≡ 2 mod 4) は境界根 t=1 のためと説明がつき、証明書不要化
- type: extends
  target: K2682
  note: 第二値法則 second = min{minV,F4} と F4 族の ep>0 達成可能性・命題C (ep<0 で minV < F4) を系 THIRD の証明で再使用。第三値法則 (794 spot) で第二値法則を s=12 まで拡張再検証
- type: extends
  target: K2685
  note: rung 補題の (u,v) 値と box_q0 閉形式 (ep<0: cosδ−sinδ+g(2φ)) を Lemma X1 と定理 XV で再使用
- type: related
  target: K2681
  note: SHARP-core s≥6 の順位構造を第三値まで完成 (q0 族は D・second・third のすべてに厳密に上)
- type: related
  target: K2680
  note: (u,v) box 評価 (box 補題) と D = D(T) の順位左端性を再使用
artifacts:
- path: research/experiments/third-2310z-20261219/proof.md
  role: proof
  note: §0 記法・rung 補題、§1 X 族定義と妥当性、§2 Lemma X1 (v-span 特定の積和公式証明・w-bound)、§3 X 整数形、§4 定理 XV (両分岐・認証定数)、§5 定理 NOCOLLIDE (F_s 恒等式の導出と有理根定理・境界衝突の説明)、§6 系 THIRD (両分岐・無条件)、§7 認証定数 17 項目、§8 機械検証、§9 既存成果、§10 慣例開示
- path: research/experiments/third-2310z-20261219/scripts/thirdrank.js
  role: verifier
  note: sweep / enum / enummerge / factor / certify / collide / nocollide の 7 モード。sweep は X 族 4 集合の box5 が X 整数形に BigInt 一致 (ground-truth pin)・box_q0 > X・F_s 恒等式・X·N 恒等式を 9154 spot で検証。enum は 794 spot 完全列挙で第三値法則・q0 rank≥4・達成集合が X 族と一致を検証。nocollide は NOCOLLIDE の全代数ステップ (c₀・首項・根・斉次性・dehomogenization・境界デモ) を s∈[6,300] で検証。決定性 2 回バイト一致
- path: research/experiments/third-2310z-20261219/outputs/third-sweep.json
  role: certificate
  note: 9154 spot (ep>0 4581 / ep<0 4573)。xsetPin 9154/9154・boxGtX 9154・衝突 0・fsId 4581・xNid 4573・floatOK 9154。最小相対マージン 5.25×10⁻²
- path: research/experiments/third-2310z-20261219/outputs/third-nocollide.json
  role: certificate
  note: NOCOLLIDE 代数検証 allOK (148 偶数 s)。c₀=1・deg=s+2・首項±1 148/148、f_s(1)=0 ⟺ s≡2 mod 4 148/148、f_s(−1)≠0 148/148、斉次性・dehomogenization・境界デモ (1,1) で minV=F4 ⟺ s≡2 mod 4 (s=6: −32, s=10: 128)
- path: research/experiments/third-2310z-20261219/outputs/third-enum.json
  role: data
  note: s=6 (319) / s=8 (316) / s=10 (127) / s=12 (32) 完全列挙 794 spot。第三値法則 794/794・q0 rank≥4 794/794・third=X 達成集合 = X 族 4 集合 (ep>0 で F4<minV の 4 spot は third=minV)
- path: research/experiments/third-2310z-20261219/outputs/third-certify.json
  role: data
  note: 認証定数 17 項目 allOK (π 交互級数、s=6 chain: 366/1000 − 1367·1370/10⁷ > 0.178、s≥8 chain: cos−sin > 54/100、w-bound: √2 < 1.415・cos−sin > 87/100)
---

## 内容

K2686 §残課題 (第三値候補族の特定 + box_q0 > third の全称証明) を解決し、
q0 族の順位構造を偶数 s≥6 全域で完成させた。

### X 族 (第三値達成族) の特定

第三値を達成する 5 点集合は k ≥ 4 (s ≥ 6) で常に
{r(k−3)a, r(k−2)a, r(k−1)a, r(k−1)b, rk b} とその鏡像 (Klein 軌道) の
4 集合 (X 族)。box 値の閉形式:

- **ep>0**: X = F4 = 4AB·N·[Re+Im]((A+Bi)^{s−2})。X 族 = F4 族 (K2682)。
  恒等式 g((s−2)φ) = g(2φ−e) (g の π/2 対称性)。
- **ep<0**: X = 2N·(A²+2AB−B²)·Re((A+Bi)^{s−2}) = minV·g(2φ)。
  整数恒等式 X·N = minV·(A²+2AB−B²)。

**Lemma X1 [PROVED]** (ep<0): X 族の v-span は max = cos e+sin e・
min = cos(e+4φ)−sin(e+4φ) と特定され (pairwise 比較はすべて
積和公式で正値化)、span = 2sin(e+2φ)g(2φ) = X/M に崩壊。
u-span は w/M ≤ √2−(cos e−sin e) < 0.545。
鏡像は (u-span, v-span) を交換するだけなので 4 集合の box は
すべて M·max(w, X)。

### 定理 XV [PROVED]

box_q0 > X かつ box_q0 > wM、よって box_q0 > box(X 族) (両分岐)。

- ep>0: X = F4 なので F4RANK (K2686)。
- ep<0 s=6: D/M = cosδ−sinδ + g(2φ)(1−2sin(e+2φ)) > 0.178 > 0
  (e+2φ = π/2−4φ < 5π/26、2φ < π/6、δ < π/6)。
- ep<0 s≥8: 1−2sin(e+2φ) > 0 (e+2φ ≤ 5π/34 < π/6) なので
  D/M > cos(π/8)−sin(π/8) > 0.54。

### 定理 NOCOLLIDE [PROVED, 無条件]

ep>0 で minV ≠ F4 (全偶数 s≥6・全整数 0<B<A)。
恒等式 minV−F4 = −2F_s、F_s = Re(z^{s−2})·C1 − Im(z^{s−2})·D1
(C1 = Re(z⁴)+2ABN = A⁴+2A³B−6A²B²+2AB³+B⁴、D1 = Im(z⁴)−2ABN =
2AB(A²−3B²))。f_s(t) = F_s(1,t) ∈ Z[t] は c₀ = 1・次数 s+2・
首項 Re(i^{s−2}) = ±1 (Im(i^{s−2}) = 0・D1 は次数 3) なので有理根は
±1 のみ。b/a ∈ (0,1) は該当せず F_s ≠ 0。

s ≡ 2 (mod 4) では f_s(1) = 4Im((1+i)^{s−2}) = 0、すなわち境界 A = B
でのみ衝突が起こる ((1,1) s=6 で minV = F4 = −32、s=10 で 128)。
これが collide モードの mod-p 証明書が s ≡ 2 (mod 4) で原理的に
取得できなかった正体であり、NOCOLLIDE の無条件証明により
証明書は不要になった (K2686 が開いたままの Diophantine 条件が閉じた)。

### 系 THIRD [PROVED, 無条件]

q0 族の box 値より小さい相異なる達成値が常に 3 つ以上:
- ep<0: D < minV < V_X (= box(X 族) ≥ X = minV·g(2φ) > minV) < box_q0。
- ep>0: D < min{minV,F4} < max{minV,F4} < box_q0 かつ minV ≠ F4
  (NOCOLLIDE)。

よって **q0 族は偶数 s≥6 の全有理 spot で第三値にならない (rank ≥ 4)**。
RANK (K2685) + F4RANK (K2686) + THIRD により、q0 族は勝者・第二値・
第三値のいずれでもないことが s≥6 全域で [PROVED]。

### 第三値法則 [COMPUTED]

third = ep>0 ? max{minV, F4} : min{F4, X} が s=6,8,10,12 の
794 spot 完全列挙で成立。third = X のとき達成集合は X 族 4 集合と
厳密一致 (ep>0 で F4 < minV の 4 spot は third = minV)。
全称主張は現時点でしない (ただし系 THIRD は法則に依存せず成立)。

### 機械検証 [COMPUTED]

sweep 9154 spot (X 族 pin 9154・box_q0 > X 9154・衝突 0)、
factor grid 624 点 (maxErr < 10⁻¹⁵)、certify 17 項目 allOK、
enum 794 spot、nocollide 148 s allOK、collide (F_s 恒等式 1147・
衝突ハント 40463 で 0)。決定性 2 回バイト一致。
手証明の形式検証は未実施 (慣例開示)。
