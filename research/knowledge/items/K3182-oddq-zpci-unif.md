---
id: K3182
title: "ZPCI-UNIF（secant/tangent ラベル積の統一閉形式・全行タイプ・全奇素数qでproved）: 正規化デッキ(u,v2)・類cの二元二次形式F_c(a,b)=det(Q(a,b),g2^c)とκ=(C_c,B_c,A_c)の最初の非零要素に対し、類c軌跡（重複度込み・secantはz̃₁z̃₂・tangentはz̃²）のチャートラベル積が∏z̃·κ²=A²+BC。除法なし二元二次形式終結式Res(F_c,H)=D′²(A²+BC)（H=det(Q,g2^{c+h})、K基底(g2^c,g2^{c+h})の(α,β)展開）で場合分けなしに証明。secant case1=K3176 VIETA、tangent case1=K3181 UNIF-HALFBIT(y₀=∓s/α)と同値。新規: 統一証明・case3（B=0行のv2接線・κ=A_c）・twin行スコープ・z_stored=a²z̃同一視（870/870点）・ALT1/ALT2否定"
kind: proposition
status: proved
topics: [geometry, number-theory, algebra]
aliases: [ZPCI-UNIF, ZPCI, RES-D2ABC, case3-tangent-v2, stored-a2-rescaling, ALT1, ALT2]
relations:
- type: extends
  target: K3176
  note: "secant側の積公式y₁y₂=(A²+BC)/α²（VIETA）・退化類・C=0行はK3176と同値。本項目はz̃積レベルを1本の終結式恒等式Res(F_c,H)=D′²(A²+BC)で統一し、tangent・case3・行タイプ選別なしに証明。K3176の「μ²-rescale」注意はz_stored=a²z̃として精密化（有限点はチャートa座標の²倍、v2点はb²倍）"
- type: extends
  target: K3181
  note: "tangent C≠0はy₀=∓s/α（UNIF-HALFBIT）と同値。K3181でverified-onlyのtangent C=0（c₀=cls(Nu)）は本チャートではcase1 tangent（二重アフィン根t=0）で、本恒等式からz̃(u0)=±A/γ_{c₀}が即座に出る→proved昇格の直接ルート（錨規約との符号合わせが残作業）"
- type: related
  target: K3171
  note: "接線類対{cls(Y₁),cls(Y₂)}（P5）とκの類依存性の接続は次課題（notes §6a）"
artifacts:
- path: research/experiments/oddq-zpci-1300z-20261224/notes/notes-1300z.md
  role: proof
  note: "§0規約（チャートdet・split・s∈GF(q)確認）・§1定理（3場合のκ）・§2統一証明（根積表示+除法なし(α,β)展開）・§3 a²同一視・§4検証表・§5 ALT否定・§6残課題"
- path: research/experiments/oddq-zpci-1300z-20261224/scripts/zpci_verify3.py
  role: verifier
  note: "q∈{5,7,11,13,17,19,23,29}全asym+twin rep行×全類: secant case1/case2・tangent（case3含む）・z_stored=a²z̃・s∈GF(q)・χ帰結・full-label構造、ALL PASS"
- path: research/experiments/oddq-zpci-1300z-20261224/outputs/zpci_verify3.json
  role: data
  note: "8素数の全検証カウンタ（fails 0）"
- path: research/experiments/oddq-zpci-1300z-20261224/scripts/alt_probe.py
  role: verifier
  note: "ALT1/ALT2交代性プローブ（17素数の抽出データ、和/積分布記録）"
- path: research/experiments/oddq-zpci-1300z-20261224/outputs/alt_probe.json
  role: data
  note: "ALT1/ALT2失敗数（~50%、否定）とA[j][j′]+A[j′][j]値分布"
scope: 全奇素数q・全行（asym/twin両方）・全類（secant/tangent・退化含む）。証明は代数的（有限計算に依存しない）。検証は独立実装による照合であり証明の一部ではない。ALT1/ALT2は反例による否定（refuted）。
evidence: research/experiments/oddq-zpci-1300z-20261224/（検証キット: zpci_verify3.py・q=5..29全rep行でfails 0・sec case1 391+29全PASS・tangent全PASS・stored=a²z̃ 870/870・ALT1/ALT2 17素数否定）。
date: 2026-12-24
---

# ZPCI-UNIF: ラベル積の統一閉形式（K3176 VIETA/K3181のz̃積レベル統一）

## 主張

行 ℓ（asym/twin 任意）、正規化デッキ (u,v2)、デッキ係数
A = det(Nu,Nv)、B = det(n,Nv)、C = det(n,Nu)。類 c の
F_c(a,b) = det(Q(a,b), g2^c) = A_c a² + B_c ab + C_c b²、
κ = (C_c, B_c, A_c) の最初の非零要素。類 c の軌跡（F_c の射影根、
重複度込み2個）のチャートラベル z̃(P) = Q(a,b)/g2^c（正規形
[1:t]/[0:1]）に対し

    ∏z̃ · κ² = A² + BC。

- case 1 (C_c≠0): アフィン根2個。κ=C_c。secant（K3176 VIETAと同値）
  でもtangent（K3181 y₀=∓s/αと同値）でも成立。
- case 2 (C_c=0≠B_c): 根[1:t₁]と[0:1]=v2。κ=B_c=λB（K3176退化類と同値）。
- case 3 (C_c=B_c=0≠A_c): 二重根[0:1]=v2、B=0行のv2接線。κ=A_c。
  **本項目が初出**。

## 証明（除法なし・場合分けなし）

H(a,b) = det(Q(a,b), g2^{c+h})、D' = det(g2^c, g2^{c+h})。
(i) 根では Q = z̃g2^c（z̃∈GF(q)\*）より H = z̃D'、終結式の根積表示
Res(F_c,H) = κ²·∏H(根) = κ²D′²∏z̃。
(ii) K基底(g2^c, g2^{c+h})で x=α_x g2^c+β_x g2^{c+h}（x∈{Nu,n,Nv}）
と展開すると A_c=−β₀D' 等の係数表と A=(α₀β₂−β₀α₂)D' 等から
Res = D′²(A²+BC) が恒等的に成立（多項式なので退化を含む全場合で有効）。
(i)+(ii)で完結。

## 新規性と既知との関係

- K3176（SEC-CHAR）: secant積・退化類・C=0行は同値（証明連鎖
  PLUECK→TANSEC→VIETA→CHI-SQはχレベルのδ用）。本項目はz̃積を
  1本の終結式恒等式で出すので場合分けが消える。
- K3181（UNIF-HALFBIT）: tangent C≠0は同値。tangent C=0は本チャート
  ではcase1で、z̃(u0)=±A/γ_{c₀} が即座に出る（proved昇格ルート）。
- twin行: K3176/K3181はasym行が対象。本命題は行タイプ非依存で、
  twin rep行でも数値確認（q=5..29）。
- z_stored = a²z̃（保存ラベル=チャートラベル×平方）を870/870点で
  厳密確認。χ(z₁z₂)=χ(A²+BC)（Thm SZと合わせasym/twinのχ構造を再導出）。

## ALT1/ALT2 否定

τ同一視（列P↔行j(P)）した接線ゼロE行列A[j][j′]=E[j][τ_{j′}]の
交代性（素のALT1・u因子再スケールのALT2）は17素数で~50%失敗、
ランダムレベル。否定確定（alt_probe.py・alt_probe.json）。
