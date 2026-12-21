---
id: K2669
title: "定理 TT（k-ladder 同側ペア構造タイ双条件・手証明全称: S = {rung0 の 1 点, 同側水平ペア(r'), 同側水平ペア(R)} について W(S) = D(S) = 2|x_R| ⟺ (T1) x_R+h_R ≥ x_{r'}+h_{r'} かつ (T2) 2x_R+min(h_R,h_{r'}) ≥ H_0・全比較が斉次化整数で厳密・D(S)=2x ⟺ (T1) と W(S)=2x ⟺ (T2) はそれぞれ独立に成立・機械検証 8,832 (構造, spot) ケース 0 不一致・値 2x 以外の構造内タイ 0・補題 P2（片側構造で uspan = vspan が恒等的成立: u値多重集合 {H_0, ±(x'+h'), ±(x+h)}・v値 {−H_0, ±(x'−h'), ±(x−h)}・max u = M, min u = −δ, max v = δ, min v = −M・P1 の x 反転閉性は不要で P1 の非例）・系: 予備命題 M の (C2) h'≥h ∧ (C3) x≤h は (T1)(T2) の十分条件にすぎず（ε_{r'} ≤ ε_R ≤ π/4 ⟹ f 単調性で (T1)・(T2) は [0,π/2] で恒成立）、ε_R > π/4 のタイを TT は初めて覆盖（k=2 t=5: ε_2 = 4φ > π/4 で (C3) 不成立だが W=D=960 でタイ）・(T1) ⟺ sin ε_R+cos ε_R ≥ sin ε_{r'}+cos ε_{r'}（ε_r = dist(2r·arctan(1/t), πℤ)）・(T2) ⟺ 2sin ε_R+cos(max(ε_R,ε_{r'})) ≥ 1・x=x' ⟹ ε_R=ε_{r'} ⟹ h=h' でラベル不問）"
kind: proposition
status: proved
topics:
- k-ladder
- pair-structure
- tie-biconditional
- eps1
- integer-failure
relations:
- type: depends_on
  target: K2649
  note: 系 Tka（k-ladder モデル z_r = (t−i)^{k+r}(t+i)^{k−r}・rung 座標 |x_r| = m·sin ε_r, |H_r| = m·cos ε_r, m = (t²+1)^k = H_0）。TT の証明はこの座標恒等式のみを使う（t は実数全体、有理 t は斉次化で同一コードパス）
- type: extends
  target: K2656
  note: TIE 三角法の構造理論への拡張。K2656 は rung 間の TIE 因子の三角法を確立したのに対し、TT は「どの 5 点部分集合が W=D を達成するか」を正確に双条件で特徴づける。交換点・崩壊点の TIE 因子の根という K2656/K2667 の描像と整合（failure 区間の内部 = ペア構造がタイかつ勝者となる領域）
- type: related
  target: K2664
  note: Theorem CG（崩壊分類 W=D=0）と対になる非自明タイの分類。TT は D(S)=W(S)≠0 側の構造機構を与える。崩壊点では任意の構造がタイするため TT の条件は自明化し、非崩壊点でのみ内容を持つ
artifacts:
- path: research/experiments/intfail-1515z-20261219/proof.md
  role: proof
  note: 補題 P1・P2・定理 TT・命題 M 系の手証明全文（[PROVED]/[COMPUTED]/[OBSERVED] ラベル付き）
- path: research/experiments/intfail-1515z-20261219/scripts/intfail_tie.py
  role: verifier
  note: TT 双条件検証器。k=1..10 × 整数 t=2..25 と k=1..7 × 有理 t=A/B（B=2..7, 2 ≤ A/B ≤ 4）の全 rung ペア
- path: research/experiments/intfail-1515z-20261219/outputs/tie.json
  role: certificate
  note: 8,832 ケース・不一致 0・値 2x 以外の構造内タイ 0・biconditional_holds = true
- path: research/experiments/intfail-1515z-20261219/scripts/intfail_mechanism.py
  role: verifier
  note: P1 検証（x 反転閉 5 点部分集合 946 + ランダム 200、uspan=vspan 全成立）
- path: research/experiments/intfail-1515z-20261219/outputs/p1.json
  role: certificate
  note: P1 all_ok = true
- path: research/experiments/intfail-1515z-20261219/MANIFEST-sha256.txt
  role: manifest
aliases:
- THEOREM TT (same-side pair-structure tie biconditional, universal over real t > 1, all k, all rung pairs; hand proof + 8,832-case machine check, 0 mismatches): for the k-ladder point set, the same-side pair structure S = {(0,-H_0)} ∪ {(±x_{r'},-h_{r'})} ∪ {(±x_R,-h_R)} (one rung-0 point plus two horizontal pairs on the same open side; h_r = |H_r|, x_r = |x_r|; label R = larger |x|) satisfies W(S) = D(S) = 2|x_R| if and only if (T1) x_R + h_R >= x_{r'} + h_{r'} and (T2) 2 x_R + min(h_R, h_{r'}) >= H_0 — all comparisons between homogenized integers. Moreover D(S) = 2x ⟺ (T1) and W(S) = 2x ⟺ (T2) separately. In eps form: (T1) ⟺ sin ε_R + cos ε_R >= sin ε_{r'} + cos ε_{r'}, (T2) ⟺ 2 sin ε_R + cos(max(ε_R, ε_{r'})) >= 1, where ε_r = dist(2r·arctan(1/t), πZ). LEMMA P2 (proved): uspan(S) = vspan(S) identically (u-values {H_0, ±(x'+h'), ±(x+h)}, v-values {−H_0, ±(x'−h'), ±(x−h)}, max u = M, min u = −δ, max v = δ, min v = −M with M = max(H_0, x'+h', x+h), δ = max(x'−h', x−h)) — S is one-sided, so this is NOT an instance of Lemma P1 (x-reflection-closed sets), it is a new mechanism. COROLLARY: the previous session's Proposition M conditions (C2) h' >= h, (C3) x <= h are merely SUFFICIENT ((C2)∧(C3) ⟺ ε_{r'} <= ε_R <= π/4 ⟹ (T1) by monotonicity of sin+cos on [0,π/4] and (T2) trivially); Theorem T covers ties with ε_R > π/4 for the first time (k=2, t=5: ε_2 = 4·arctan(1/5) > π/4, (C3) fails, yet W(S) = D(S) = 960 = 2|x_2|). Edge case x = x' forces ε_R = ε_{r'} (sin injective on [0,π/2]) hence h = h', so the R-labeling is immaterial. Machine verification: all rung pairs of k = 1..10 at integer t = 2..25 and k = 1..7 at all rationals A/B with 2 <= A/B <= 4, B = 2..7 — 8,832 cases, 0 mismatches, 0 structure-internal ties at any value other than 2x.
---

# 定理 TT: 同側ペア構造のタイ双条件

## 命題

k-ladder（K2649 の系 Tka、実数 t > 1、有理 t = A/B は斉次化整数で同一）
の点集合において、rung 0 の 1 点と 2 つの水平ペアからなる同側構造

S = {(0, −H_0)} ∪ {(±x_{r'}, −h_{r'})} ∪ {(±x_R, −h_R)}

（h_r = |H_r|, x_r = |x_r|、R は |x| が大きい方の rung）に対し、

W(S) = D(S) = 2|x_R| ⟺ (T1) ∧ (T2)
  (T1) x_R + h_R ≥ x_{r'} + h_{r'}
  (T2) 2 x_R + min(h_R, h_{r'}) ≥ H_0

が成立する。ただし W = max(xspan, yspan)、D = 45° 回転フレーム
u = x−y, v = x+y での同種の span。さらに D(S) = 2x ⟺ (T1)、
W(S) = 2x ⟺ (T2) はそれぞれ独立に成立する。

## 根拠

- 手証明（`proof.md` §2–3）: 補題 P2 で uspan = vspan = M + δ を示し、
  (T1) ⟹ M = x+h（x+h ≥ H_0 は sin+cos ≥ 1 で恒真）かつ
  δ = x−h（g(ε) = sin ε − cos ε の単調性と x ≥ x' ⟺ ε_R ≥ ε_{r'}）を
  導いて D(S) = 2x。(T1) 不成立なら D(S) > 2x。W 側は
  W(S) = max(2x, H_0 − min(h,h')) の直接計算。
- 機械検証: 8,832 ケース 0 不一致（`outputs/tie.json`）。
- P1（x 反転閉集合の uspan = vspan）も再検証 946 + 200 ケース。

## 限界

- TT は構造 S 自身のタイのみを特徴づける。S が全 5 点部分集合の
  勝者（W 側で最小）になるかは別問題で、K2670 のセンサス・観察が担う。
- 値 2x 以外のタイ（例えば W(S) = D(S) = H_0 − h' 型）は検証範囲では
  0 件だが、全称否定は証明していない。
