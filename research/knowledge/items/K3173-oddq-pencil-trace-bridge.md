---
id: K3173
title: "pencil–trace橋(奇数qノルム模型、全奇素数qでproved): トレース汎関数とpencil汎関数の一致 det(g_{c+h},g_c)·Tr(a/g_{c+h})=2·det(a,g_c)(LIN)、pencil判別式のt値差による厳密公式 2·N(g_{c+h})·Δ_c=(t_j−t_P(c))·det(g_{c+h},g_c)²(BRIDGE)、明示文字公式 χ(Δ_c)=χ(2)·(−1)^{c+h}·χ(t_j−t_P(c))、K3171 (P4)の定数の閉形式 κ_j=det(n,g_{c₀})²/(det(g_{i₁},g_{c₀})det(g_{i₂},g_{c₀}))、退化類の接線二分法 t_j=t_P(class(Nu))⟺det(n,g_{class(Nu)})=0⟺退化類が∞点で接線(c₀∈τ_j)。0500zキット§8リード(a)の完全解決"
kind: theorem
status: proved
topics: [geometry, number-theory]
aliases:
- Pencil-trace bridge: for every odd prime q, the trace functional a -> Tr(a/g_{c+h}) and the pencil (det) functional a -> det(a, g_c) on K = GF(q^2) are the same up to the class-only constant 2/det(g_{c+h}, g_c) (LIN; both kernels are GF(q)*g_c). Hence the 2350z trace quadratic T_{c+h} IS the K3171 pencil quadratic P_c up to lambda_c, and K3109 Lemma (D) transfers verbatim to the pencil discriminant: 2*N(g_{c+h})*Delta_c = (t_j - t_P(c))*det(g_{c+h},g_c)^2 exactly in GF(q), for every class c and every asymmetric M-pair rep line j (BRIDGE)
- chi-level: chi(Delta_c) = chi(2)*(-1)^{c+h}*chi(t_j - t_P(c)) via chi_q(N(x)) = chi_K(x), chi_K(g2^k) = (-1)^k; the sign pattern of the pencil discriminant over the classes is the sign pattern of the t-gap twisted by the alternating class factor. With K3171 (P4): chi(det(g_{i1},g_c)det(g_{i2},g_c)) = chi(kappa_j)*chi(2)*(-1)^{c+h}*chi(t_j - t_P(c)) — the 0500z lead (a) normalization pinned down
- kappa closed form: at the degenerate class c0 = class(Nu) (P4 holds for all classes, Delta_{c0} = det(n,g_{c0})^2): kappa_j = det(n,g_{c0})^2 / (det(g_{i1},g_{c0})det(g_{i2},g_{c0})) whenever c0 not in tau_j; so chi(kappa_j) = chi(det(g_{i1},g_{c0})det(g_{i2},g_{c0}))
- degenerate-tangent dichotomy: t_j = t_P(class(Nu)) iff det(n, g_{class(Nu)}) = 0 iff the degenerate class is tangent (pencil P_{c0} = gamma s^2, double root at the infinity point <u0>, c0 in tau_j). Numerically 17 rows over q <= 37 (per q: 1,1,1,3,2,1,2,2,2,2). The 0500z (P5b) C=0 case is a sub-case. Otherwise chi(t_j - t_P(c0)) = chi(2)*(-1)^{c0+h}, a class-only value (c0 -> chi is a function)
- tangency re-proof: Delta_c = 0 iff t_j = t_P(c) recovers K3109's t_P(tau_j) = t_j on the pencil side and gives K3171's "Delta vanishes exactly at the tangent pair" an independent route (LIN + Lemma D)
scope: 全奇素数q、W(3,q)ノルム模型の非対称M-対rep線(丸レーンのK3109と同じ枠)。LINは線に依存しないK上の補題。双璧線への拡張はK3109 Lemma (D)の全非拡散軌道検証(2350z)から従うはずだが本キットでは未検証(非対称rep線のみ)。証明は純代数(LINの3行証明+K3109 Lemma (D)の引用)で有限計算に依存しない。
evidence: research/experiments/oddq-pencil-trace-bridge-0600z-20261224/(橋キット: 証明ノート・独立検証スクリプト・出力。q∈{5,7,11,13,17,19,23,29,31,37}でLIN 5108検査・行毎類検査2554・fails 0、退化接線17行)。
relations:
- type: depends_on
  target: K3171
  note: "pencil二次形式P_cと判別式Δ_cの定義・(P1)(P2)(P4)を使用。BRIDGEはΔ_cのt値差による厳密公式で、(P4)との組み合わせでκ_jの閉形式とχ(det(g_{i₁},g_c)det(g_{i₂},g_c))のpin-downを得る"
- type: depends_on
  target: K3109
  note: "Lemma (D) disc(T_{c+h})·N(g_{c+h})=2(t_j−t_P(c))(2350zキットで証明済み)をBRIDGEの証明に使用。本キットの検証器はこの恒等式もこの正規化で再検証(DISC)"
- type: related
  target: K3071
  note: "φ_tフレームワーク(t_P・接線判定Lem 2.2・profile文字公式Thm 2.3)。CHI-EXPLICITはprofile公式のpencil側ルートでの再導出に相当(2350zノート§3のtrace側の対応物)"
- type: related
  target: K3099
  note: "t_Pの閉形式Tr(m²ζ^c)/2とペア不変性(Lemma MU)を使用(PAIRC検証)"
- type: related
  target: K3111
  note: "t_jのデッキ側定義Tr(nn^q−4NuNv^q)/2とLemma DISC(n²−4NuNv=m²)"
- type: related
  target: K3136
  note: "E行列・G[Q][P]路線。§4のpin-downにより√Δ_cの障害物が√(κ_j(t_j−t_P(·))·類因子)とt座標で書けた(文字和評価の残課題)"
artifacts:
- path: research/experiments/oddq-pencil-trace-bridge-0600z-20261224/notes/notes-0600z.md
  role: proof
  note: "証明ノート(英語): §1 LIN補題と証明、§2 比例定数λ_cと(X1)、§3 BRIDGE定理と証明、§4 明示χ公式と(P4) pin-down、§5 κ_j閉形式・退化接線二分法・類のみのt差、§6 U1リード、§7 検証計画"
- path: research/experiments/oddq-pencil-trace-bridge-0600z-20261224/scripts/verify_bridge.py
  role: verifier
  note: "独立検証: LIN(Lagr... )全類×Kの張成系、PAIRC、TAN、KAPPA((P4)のc独立性+閉形式)、XLAM、DISC(K3109再検証)、BRIDGE(全類・全非対称rep線・等式レベル)、CHI、DEG(二分法と類関数性)、q∈{5,7,11,13,17,19,23,29,31,37}全ALL PASS"
- path: research/experiments/oddq-pencil-trace-bridge-0600z-20261224/outputs/verify_bridge.json
  role: data
  note: "全10 qの検証結果(ALL PASS、fails 0、ndegtan=17、c0_list・c0_chi統計)"
---

# pencil–trace橋定理

K3171のpencil(類c割線二次形式、det座標)とK3109/K3071のt値
フレームワーク(トレース形式)の間の正規化を完全に確定する。
0500zクラスpencilキット§8リード(a)「χ(Δ_c)=χ(2(t_j−t_P))×
(類のみの因子)の正規化定数確定」の解決。

## 主張(すべて全称導出・証明済み)

1. **(LIN) 汎関数の一致**: 任意の奇素数q、任意の類c、任意の
   a ∈ K に対し
   $$\det(g_{c+h}, g_c)\cdot \mathrm{Tr}(a/g_{c+h}) = 2\cdot \det(a, g_c)$$
   両辺はaについてGF(q)線形で、核がどちらも GF(q)*g_c
   (左側は a^{q−1}=−g_{c+h}^{1−q}=ζ^c ⟺ class(a)=c)。張る
   {g_c, g_{c+h}} 上の検査(それぞれ 0=0、2det=2det)で全称成立。
   g2^hはトレース零((g2^h)^q=−g2^h)が本質。
2. **(BRIDGE) 判別式のt値公式**: 非対称M-対rep線j、全類cで
   $$2\cdot N(g_{c+h})\cdot \Delta_c = (t_j - t_P(c))\cdot \det(g_{c+h}, g_c)^2$$
   (LIN ⟹ T_{c+h} = λ_c·P_c、disc(T_{c+h}) = 4Δ_c/det(g_{c+h},g_c)²、
   K3109 Lemma (D) に代入)。Δ_c=0 ⟺ t_j=t_P(c) で、K3109の
   接線特徴付けのpencil側再証明。
3. **(CHI) 明示文字公式**:
   χ_q(N(x)) = χ_K(x)、χ_K(g2^k)=(−1)^k より
   $$\chi(\Delta_c) = \chi(2)\cdot (-1)^{c+h}\cdot \chi(t_j - t_P(c))$$
   Δ_cの類にわたる符号パターンはt差の符号パターンに
   交互因子(−1)^{c+h}と定数χ(2)をかけたもの。(P4)と合わせて
   χ(det(g_{i₁},g_c)·det(g_{i₂},g_c)) = χ(κ_j)·χ(2)·(−1)^{c+h}·
   χ(t_j−t_P(c)) — E行列路線の正規化pin-down。
4. **(K0) κ_jの閉形式**: c₀ = class(Nu)(退化類)で
   Δ_{c₀} = det(n,g_{c₀})² なので、c₀ ∉ τ_j のとき
   $$\kappa_j = \frac{\det(n,g_{c_0})^2}{\det(g_{i_1},g_{c_0})\cdot \det(g_{i_2},g_{c_0})}$$
   特に χ(κ_j) = χ(det(g_{i₁},g_{c₀})·det(g_{i₂},g_{c₀}))。
5. **(DEG) 退化類の接線二分法**: BRIDGEをc=c₀で評価して
   $$t_j = t_P(\mathrm{class}(Nu)) \iff \det(n, g_{\mathrm{class}(Nu)}) = 0$$
   ⟺ n ∈ GF(q)*g_{c₀} ⟺ 退化類が接線(P_{c₀}=γs²、∞点⟨u0⟩で
   二重根、c₀ ∈ τ_j)。det(n,g_{c₀})≠0のとき
   χ(t_j−t_P(c₀)) = χ(2)·(−1)^{c₀+h} は類のみの値
   (c₀ ↦ χ は写像)。

## 意義

- 0500zキット§8リード(a)が完全解決: √Δ_cの障害物が
  √(κ_j·(t_j−t_P(·))·類因子) とt座標で明示化された。
  G[Q][P]の文字和評価は√(t_j−t_P(c))のj和の処理に帰着。
- Δ_cの符号パターン(=割線/空類の選択ビット [c割線]=[χ(Δ_c)=+1])
  がt空間だけで読める。K3071 Thm 2.3のprofile公式への
  pencil側ルート。
- 退化接線(detztan)はデッキの中間係数nの類だけで決まる:
  class(n) = class(Nu) の行がちょうど該当(q≤37で17行)。
  0500z (P5b)(C=0、{class(Nu), class(λ²Nu−4Nv)})はその下位ケース。

## 限界・今後

- 双璧線への拡張はK3109 Lemma (D)の全非拡散軌道検証から
  自明に従うはずだが、本キットの検証は非対称rep線のみ
  (双璧のデッキ正規化は2350z流が必要)。
- G[Q][P] = Σ_j E[j][Q]E[j][P] の文字和評価(√(t_j−t_P(c))の
  処理)が次課題。ker B零和3分割(K3163)のt空間構造への
  BRIDGE経由の接続も未着手。
- q=41は幾何構築が300s窓を超えるため未検証(証明は全称)。

## 検証状況

| 検証 | 範囲 | 結果 |
|---|---|---|
| LIN・LAM・XLAM・DISC・BRIDGE・CHI・TAN・KAPPA・DEG・PAIRC | 全類×全非対称rep線、q∈{5,7,11,13,17,19,23,29,31,37} | 全ALL PASS(LIN 5108検査・行類検査2554・fails 0・ndegtan 17) |

検証は独立実装(独自のt_j・t_P・トレース・det実装)による照合で
あり、証明の一部ではない。途中のサンドボックスリセット
(~05:15Z、n11レーンも記録)後、依存スクリプトをmainから
sha256検証付きで再取得し全q再実行(リセット前後で結果一致)。
