---
id: K3173
title: "pencil–trace橋(奇数qノルム模型、全奇素数qでproved): トレース汎関数とpencil汎関数の一致 det(g_{c+h},g_c)·Tr(a/g_{c+h})=2·det(a,g_c)(LIN)、pencil判別式のt値差による厳密公式 2·N(g_{c+h})·Δ_c=(t−t_P(c))·det(g_{c+h},g_c)²(BRIDGE、全非拡散線で成立)、明示文字公式 χ(Δ_c)=χ(2)·(−1)^{c+h}·χ(t−t_P(c))、K3171 (P4)の定数の閉形式 κ_j=det(n,g_{c₀})²/(det(g_{i₁},g_{c₀})det(g_{i₂},g_{c₀}))、退化類の接線二分法 t=t_P(class(Nu))⟺det(n,g_{class(Nu)})=0⟺退化類が∞点で接線(非対称型のみ、双璧型は不発生)、接線判定のpencil側形式(全非拡散線)。0500zキット§8リード(a)の完全解決"
kind: theorem
status: proved
topics: [geometry, number-theory]
aliases:
- Pencil-trace bridge: for every odd prime q, the trace functional a -> Tr(a/g_{c+h}) and the pencil (det) functional a -> det(a, g_c) on K = GF(q^2) are the same up to the class-only constant 2/det(g_{c+h}, g_c) (LIN; both kernels are GF(q)*g_c). Hence the 2350z trace quadratic T_{c+h} IS the K3171 pencil quadratic P_c up to lambda_c, and K3109 Lemma (D) transfers verbatim to the pencil discriminant: 2*N(g_{c+h})*Delta_c = (t - t_P(c))*det(g_{c+h},g_c)^2 exactly in GF(q), for every class c and every NON-SPREAD line (BRIDGE-ALL, 0630z scope extension from asym M-pair a_-rep lines; the derivation uses only LIN and Lemma (D), both line-type-free, and the m-normalization is available on every non-spread line; verified on all 2q non-spread line orbits per q, q <= 37)
- tangency, pencil side, all non-spread lines: class c tangent to l iff Delta_c = 0 iff t(l) = t_P(c) (P_c(r,s) = det(N(ru0+sv2), g_c) vanishes exactly at the class-c points of the line, pure algebra for any line; K3071 Lem 2.2's criterion on the pencil side). Profile: class c secant/tangent/empty iff chi(2)(-1)^{c+h}chi(t - t_P(c)) = +1 / t = t_P(c) / -1 (K3071 Thm 2.3 on the pencil route, all non-spread lines)
- chi-level: chi(Delta_c) = chi(2)*(-1)^{c+h}*chi(t - t_P(c)) via chi_q(N(x)) = chi_K(x), chi_K(g2^k) = (-1)^k; the sign pattern of the pencil discriminant over the classes is the sign pattern of the t-gap twisted by the alternating class factor. With K3171 (P4): chi(det(g_{i1},g_c)det(g_{i2},g_c)) = chi(kappa_j)*chi(2)*(-1)^{c+h}*chi(t - t_P(c)) — the 0500z lead (a) normalization pinned down
- kappa closed form: at the degenerate class c0 = class(Nu) (P4 holds for all classes, Delta_{c0} = det(n,g_{c0})^2): kappa_j = det(n,g_{c0})^2 / (det(g_{i1},g_{c0})det(g_{i2},g_{c0})) whenever c0 not in tau_j; so chi(kappa_j) = chi(det(g_{i1},g_{c0})det(g_{i2},g_{c0}))
- degenerate-tangent dichotomy (asym-type only): t = t_P(class(Nu)) iff det(n, g_{class(Nu)}) = 0 iff the degenerate class is tangent (pencil P_{c0} = gamma s^2, double root at the infinity point <u0>, c0 in tau_j). Numerically 45 rows over q <= 37 (per q asym a_-orbits: 1,1,1,3,2,1,2,2,2,2; partner orbits: 2,1,3,2,4,2,2,2,4,6). The 0500z (P5b) C=0 case is a sub-case. TWIN-TYPE LINES NEVER HIT THIS CASE (T2): t not in {t_P} forces Delta_c != 0 for all c (T1), so beta_{c0} != 0. Otherwise chi(t - t_P(c0)) = chi(2)*(-1)^{c0+h}, a class-only value, and c0 -> chi is a function on ALL non-spread lines (T3, verified singleton fibers over all 2q orbits per q)
- tangency re-proof: Delta_c = 0 iff t = t_P(c) recovers K3109's t_P(tau_j) = t_j on the pencil side and gives K3171's "Delta vanishes exactly at the tangent pair" an independent route (LIN + Lemma D)
scope: 全奇素数q、W(3,q)ノルム模型の全非拡散線(0630zに非対称M-対a_-rep線から拡張。LINは線に依存せず、K3109 Lemma (D)(K3071 Lem 2.2/(2.3)と同値)は全非拡散線で成立、m正規化は全非拡散線で可用、よって導出は線種非依存。数値検証は各q全2q非拡散線軌道(非対称a_+双璧a_+パートナーb_軌道、拡散2軌道はスキップ)で実施)。証明は純代数(LINの3行証明+K3109 Lemma (D)の引用)で有限計算に依存しない。
evidence: research/experiments/oddq-pencil-trace-bridge-0600z-20261224/(橋キット: 証明ノート・独立検証スクリプト・出力。非対称rep線でLIN 5108検査・等式レベル全検査PASS)。research/experiments/oddq-pencil-trace-bridge-all-0630z-20261224/(拡張キット: 全非拡散軌道384個・類毎検査9812回・fails 0、双璧型系系(T1)-(T4)・c₀↦χ写像性・退化接線45行すべて非対称型)。
relations:
- type: depends_on
  target: K3171
  note: "pencil二次形式P_cと判別式Δ_cの定義・(P1)(P2)(P4)を使用。BRIDGEはΔ_cのt値差による厳密公式で、(P4)との組み合わせでκ_jの閉形式とχ(det(g_{i₁},g_c)det(g_{i₂},g_c))のpin-downを得る。(P4)/KAPPAと退化接線二分法のcase (b)は非対称型の文である点は0630zに明示化"
- type: depends_on
  target: K3109
  note: "Lemma (D) disc(T_{c+h})·N(g_{c+h})=2(t−t_P(c))(2350zキットで再導出・K3071 Lem 2.2/(2.3)と同値・全非拡散線)をBRIDGEの証明に使用。0630z拡張はこの全非拡散線スコープが本質。検証器はこの恒等式もこの正規化で再検証(DISC)"
- type: related
  target: K3071
  note: "φ_tフレームワーク(t_P・接線判定Lem 2.2・profile文字公式Thm 2.3)。CHI-EXPLICITはprofile公式のpencil側ルートでの再導出。0630z拡張でThm 4.1の軌道構造(各t値のファイバー=1 M-対=2軌道、非拡散軌道はq M-対の2q軌道のみ)を検証範囲の根拠に使用"
- type: related
  target: K3099
  note: "t_Pの閉形式Tr(m²ζ^c)/2とペア不変性(Lemma MU)を使用(PAIRC検証)"
- type: related
  target: K3111
  note: "t_jのデッキ側定義Tr(nn^q−4NuNv^q)/2とLemma DISC(n²−4NuNv=m²)。双璧型の定義(t∉{t_P} ⟺ χ(t²−N(m²))=+1)はK3111+K3109(iv)による(tのみの区別なのでM-対の両軌道で同型)"
- type: related
  target: K3136
  note: "E行列・G[Q][P]路線。§4のpin-downにより√Δ_cの障害物が√(κ_j(t_j−t_P(·))·類因子)とt座標で書けた(文字和評価の残課題)"
artifacts:
- path: research/experiments/oddq-pencil-trace-bridge-0600z-20261224/notes/notes-0600z.md
  role: proof
  note: "証明ノート(英語): §1 LIN補題と証明、§2 比例定数λ_cと(X1)、§3 BRIDGE定理と証明、§4 明示χ公式と(P4) pin-down、§5 κ_j閉形式・退化接線二分法・類のみのt差、§6 U1リード、§7 検証計画"
- path: research/experiments/oddq-pencil-trace-bridge-0600z-20261224/scripts/verify_bridge.py
  role: verifier
  note: "独立検証(0600z版): LIN・PAIRC・TAN・KAPPA・XLAM・DISC・BRIDGE・CHI・DEG、非対称rep線、q∈{5..37}全ALL PASS"
- path: research/experiments/oddq-pencil-trace-bridge-all-0630z-20261224/notes/notes-0630z.md
  role: proof
  note: "拡張ノート(英語): BRIDGE-ALLスコープ論証(LIN+Lemma (D)は線種非依存)、pencil側接線判定(全非拡散線)、双璧型系系(T1)-(T4)、検証計画・構造クロスチェック・リード"
- path: research/experiments/oddq-pencil-trace-bridge-all-0630z-20261224/scripts/verify_bridge.py
  role: verifier
  note: "拡張独立検証: 3つの線ループ(非対称a_・双璧a_・残り全軌道=パートナーb_)で各q全2q非拡散軌道を被覆。XLAM/DISC/BRIDGE/CHI全類・TAN/TANall(接線判定)・TWCHI(K3111再検証)・TWIN-COMP(GF(q)分割)・DEG(二分法+c₀↦χ写像性)、q∈{5..37}全ALL PASS(軌道384・類検査9812・fails 0)"
- path: research/experiments/oddq-pencil-trace-bridge-all-0630z-20261224/outputs/verify_bridge.json
  role: data
  note: "全10 qの拡張検証結果(ALL PASS、fails 0、軌道384、退化接線45行すべて非対称型、c0_chi singleton)"
---

# pencil–trace橋定理

K3171のpencil(類c割線二次形式、det座標)とK3109/K3071のt値
フレームワーク(トレース形式)の間の正規化を完全に確定する。
0500zクラスpencilキット§8リード(a)「χ(Δ_c)=χ(2(t_j−t_P))×
(類のみの因子)の正規化定数確定」の解決。0630zに全非拡散線へ拡張。

## 主張(すべて全称導出・証明済み)

1. **(LIN) 汎関数の一致**: 任意の奇素数q、任意の類c、任意の
   a ∈ K に対し
   $$\det(g_{c+h}, g_c)\cdot \mathrm{Tr}(a/g_{c+h}) = 2\cdot \det(a, g_c)$$
   両辺はaについてGF(q)線形で、核がどちらも GF(q)*g_c
   (左側は a^{q−1}=−g_{c+h}^{1−q}=ζ^c ⟺ class(a)=c)。張る
   {g_c, g_{c+h}} 上の検査(それぞれ 0=0、2det=2det)で全称成立。
   g2^hはトレース零((g2^h)^q=−g2^h)が本質。
2. **(BRIDGE) 判別式のt値公式(全非拡散線)**: 任意の非拡散線ℓ
   (m正規化基底)、全類cで
   $$2\cdot N(g_{c+h})\cdot \Delta_c = (t(\ell) - t_P(c))\cdot \det(g_{c+h}, g_c)^2$$
   (LIN ⟹ T_{c+h} = λ_c·P_c、disc(T_{c+h}) = 4Δ_c/det(g_{c+h},g_c)²、
   K3109 Lemma (D) に代入)。導出は線種非依存(LIN+Lemma (D)とも
   全非拡散線で成立、m正規化も可用)で、非対称M-対rep線限定は
   不要だった(0600zは非対称rep線のみ検証、0630zに全2q非拡散
   軌道で検証)。
3. **(CHI) 明示文字公式**:
   χ_q(N(x)) = χ_K(x)、χ_K(g2^k)=(−1)^k より
   $$\chi(\Delta_c) = \chi(2)\cdot (-1)^{c+h}\cdot \chi(t - t_P(c))$$
   Δ_cの類にわたる符号パターンはt差の符号パターンに
   交互因子(−1)^{c+h}と定数χ(2)をかけたもの。(P4)と合わせて
   χ(det(g_{i₁},g_c)·det(g_{i₂},g_c)) = χ(κ_j)·χ(2)·(−1)^{c+h}·
   χ(t−t_P(c)) — E行列路線の正規化pin-down。
4. **(K0) κ_jの閉形式(非対称型)**: c₀ = class(Nu)(退化類)で
   Δ_{c₀} = det(n,g_{c₀})² なので、c₀ ∉ τ_j のとき
   $$\kappa_j = \frac{\det(n,g_{c_0})^2}{\det(g_{i_1},g_{c_0})\cdot \det(g_{i_2},g_{c_0})}$$
   特に χ(κ_j) = χ(det(g_{i₁},g_{c₀})·det(g_{i₂},g_{c₀}))。
5. **(DEG) 退化類の接線二分法**: BRIDGEをc=c₀で評価して
   $$t = t_P(\mathrm{class}(Nu)) \iff \det(n, g_{\mathrm{class}(Nu)}) = 0$$
   ⟺ n ∈ GF(q)*g_{c₀} ⟺ 退化類が接線(P_{c₀}=γs²、∞点⟨u0⟩で
   二重根、c₀ ∈ τ_j)。det(n,g_{c₀})≠0のとき
   χ(t−t_P(c₀)) = χ(2)·(−1)^{c₀+h} は類のみの値
   (c₀ ↦ χ は全非拡散線上の写像)。
6. **(TANGENCY/T1-T4) 全非拡散線での帰結**:
   - 接線判定(pencil側): 類cが接線 ⟺ Δ_c=0 ⟺ t=t_P(c)
     (P_c(r,s)=det(N(ru0+sv2),g_c)は類c点ちょうどで消える。
     K3071 Lem 2.2のpencil側形式)。
   - (T1) 双璧型(t∉{t_P}、χ(t²−N(m²))=+1)の線は接線類を持た
     ず、Δ_c≠0 ∀c。
   - (T2) 双璧型ではβ_{c₀}≠0が強制され、退化接線case (b)は
     不発生(退化接線は非対称型専用の現象)。
   - (T3) n∉GF(q)*g_{c₀}の全非拡散線でχ(t−t_P(c₀))=χ(2)(−1)^{c₀+h}
     (類のみ)。c₀↦χは全非拡散線上の写像。
   - (T4) 類cのprofile(secant/tangent/empty)は
     χ(2)(−1)^{c+h}χ(t−t_P(c)) = +1 / t=t_P(c) / −1 でt空間から
     読める(K3071 Thm 2.3のpencil側ルート)。

## 意義

- 0500zキット§8リード(a)が完全解決: √Δ_cの障害物が
  √(κ_j·(t−t_P(·))·類因子) とt座標で明示化された。
  G[Q][P]の文字和評価は√(t−t_P(c))のj和の処理に帰着。
- Δ_cの符号パターン(=割線/空類の選択ビット [c割線]=[χ(Δ_c)=+1])
  がt空間だけで読める。K3071 Thm 2.3のprofile公式への
  pencil側ルート。
- 退化接線(degtan)はデッキの中間係数nの類だけで決まる:
  class(n) = class(Nu) の行がちょうど該当(q≤37で45行、すべて
  非対称型)。0500z (P5b)(C=0、{class(Nu), class(λ²Nu−4Nv)})は
  その下位ケース。
- 非対称型/双璧型の区別はtのみで決まる(χ(t²−N(m²))の符号)ので、
  M-対の両軌道(a_, b_)は常に同型。パートナー軌道も含めた
  全非拡散線で同じBRIDGE公式が成り立つ。

## 限界・今後

- G[Q][P] = Σ_j E[j][Q]E[j][P] の文字和評価(√(t−t_P(c))の
  処理)が次課題。ker B零和3分割(K3163)のt空間構造への
  BRIDGE経由の接続も未着手。
- q=41は幾何構築が300s窓を超えるため未検証(証明は全称)。
  分割実行(build→cache→verify)が必要。バックグラウンド実行は
  このsandboxではツール呼び出し間で生存しない(q=37のnohup試行
  で確認、0630zキットREADME)。

## 検証状況

| 検証 | 範囲 | 結果 |
|---|---|---|
| LIN・LAM・XLAM・DISC・BRIDGE・CHI・TAN・KAPPA・DEG・PAIRC | 全類×全非対称rep線、q∈{5,7,11,13,17,19,23,29,31,37} | 全ALL PASS(0600zキット。LIN 5108検査・fails 0・ndegtan 17) |
| LIN・PAIRC・XLAM・DISC・BRIDGE・CHI・TAN/TANall・TWIN・TWCHI・TWIN-COMP・DEG | 全類×全2q非拡散軌道(非対称a_+双璧a_+パートナーb_)、q∈{5,7,11,13,17,19,23,29,31,37} | 全ALL PASS(0630zキット。軌道384・類検査9812・LIN 5108・fails 0・退化接線45行すべて非対称型・c₀↦χ singleton) |

検証は独立実装(独自のt・t_P・トレース・det実装)による照合で
あり、証明の一部ではない。0630z拡張検証は各qの非拡散線軌道
すべて(2q個)を被覆する(拡散2軌道はm=0でスキップ)。
