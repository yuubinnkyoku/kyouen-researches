---
id: K3174
title: "pencil正規化定理(奇数qノルム模型、全奇素数qでproved): 類pencil判別式はt値差のアフィン関数 Δ_c = γ_q·η^c·(t(ℓ)−t_P(c))(γ_q = −2/(ηδ²) ∈ GF(q)* は q-only・線類非依存、η = N(g2)、δ = (g2−g2^σ)/τ_K)。補題 TP: Tr(z/(g·τ_K)) = −(δ/N(g))·det(z,g)(全 z ∈ K、g ∈ K*)で trace 形は −(δ/η^c)·P_c(r,s) と比例(外隙も含む全類で零集合 = ℓ∩(類 c))。(D) 恒等式(K3109/2350z)と合成して証明。系: (PN-eps) profile−1 = χ(γ_q)(−1)^c·χ(t−t_P)(2100z Lemma R ε_i = χ(2)(−1)^{i+h} の独立再導出・既知)、(PN-TDF) t値差の接線類因数分解 κ_j·det(g_{i₁},g_c)det(g_{i₂},g_c) = γ_q·η^c·(t−t_P)、(PN-recon) 任意1線から t_P 表再構成、(PN-deck) deck からの t(ℓ) 閉形式。独立数値検証は q≤41 全 PASS"
kind: proposition
status: proved
topics: [geometry, algebra, number-theory]
aliases:
- Pencil normalization theorem (PN): for every odd prime q, every non-spread line l = <u0, v2> (m(u0,v2) = tau*tau_K) of the odd-q norm model and every class c in Z_{q+1} (rep g_c = g2^c): Delta_c = gamma_q * eta^c * (t(l) - t_P(c)), where Delta_c = beta_c^2 - 4 alpha_c gamma_c is the class-pencil discriminant (K3171 (P1)), t(l) = Tr(n n^sigma - 4 Nu Nv^sigma)/2 the line t-value, t_P(c) = Tr(m^2 zeta^c)/2 the pair t-value, and the constants eta = N(g2) = g2^{q+1} (generator of GF(q)*), delta = (g2 - g2^sigma)/tau_K in GF(q)*, gamma_q = -2/(eta delta^2) in GF(q)* depend on q ONLY (no per-line, per-class or per-row normalization factor)
- Lemma TP (trace-pencil proportionality): for all z in K and g in K*, Tr(z/(g tau_K)) = -(delta/N(g)) det(z,g) with delta = (g2-g2^sigma)/tau_K in GF(q)* (delta^sigma = delta since tau_K^sigma = -tau_K); corollary (TP'): the trace form with class rep g2^{c+h} equals -(delta/eta^c) P_c(r,s), so the trace form's projective zero set is exactly l ∩ (class c) for EVERY class (secant, tangent and exterior alike - the explicit identity closes the exterior gap left by the naive 1-dimensionality argument) and disc(g2^{c+h}) = (delta/eta^c)^2 Delta_c
- proof method: (TP') gives the disc proportionality; the (D) identity disc(chat_c) N(chat_c) = 2(t(l) - t_P(c)) at the RAW rep chat_c = g2^{c+h} (N = eta^{c+h}) then gives Delta_c = 2 eta^{c-h}(t - t_P)/delta^2; chi(eta) = -1 forces eta^h = -eta, so 2 eta^{c-h} = -2 eta^{c-1} = gamma_q eta^c with gamma_q = -2/(eta delta^2). The derivation never uses asymmetry: PN holds for twin lines (t(l) not in {t_P}, Delta_c != 0 for all c, both sides consistently nonzero), at the degenerate class c = class(Nu) (alpha_c = 0) and at the tangent classes (both sides vanish exactly there)
- corollary PN-eps (known result, independent re-derivation): for non-tangent c, profile_l(c) - 1 = chi(Delta_c) (K3171 (P4) + K3071 Thm 2.3), hence profile_l(c) - 1 = chi(gamma_q) (-1)^c chi(t(l) - t_P(c)) with chi(gamma_q) = -chi(-2); since (-1)^h = -chi(-1), chi(gamma_q)(-1)^c = chi(2)(-1)^{c+h}, recovering 2100z Lemma R's eps_i = chi(2)(-1)^{i+h} by a new route (no novelty claimed on the formula itself; the new content is the pinned constant gamma_q = -2/(eta delta^2))
- corollary PN-TDF (t-difference tangent-determinant factorization): for asymmetric l with tangent pair {i1,i2} and pencil constant kappa_j (K3171 (P4)): kappa_j det(g_i1,g_c) det(g_i2,g_c) = gamma_q eta^c (t(l) - t_P(c)) for ALL classes c - the t-difference factorizes through the two tangent-class linear forms with a universal constant (the exact form of the 0500z §8 lead)
- corollary PN-recon: t_P(c) = t(l) - Delta_c/(gamma_q eta^c) for every non-spread l; every line's pencil data reproduces the global pair t-value table (j-independence verified per line, B8)
- corollary PN-deck (0500z residual 5 closed): composing K3109 (t(l) = t_P(i) for the tangent classes i) with K3171 (P5) (tangent classes from deck data alone) gives the fully explicit deck -> t(l) map: C != 0: t(l) = Tr(m^2 zeta^class(W - 2s Nu))/2 = Tr(m^2 zeta^class(W + 2s Nu))/2 with W = C n + 2A Nu, s = sqrt(A^2+BC); C = 0: t(l) = t_P(class(Nu)) = t_P(class(lambda^2 Nu - 4 Nv)). Corollary of published proved results, recorded with an independent numerical check (B7) because it makes the deck -> t-value map explicit (no line geometry needed)
- convention note (§2a of the notes): the 2350z kit computes trace forms at the REDUCED rep g2^{(c+h) mod (q+1)}; since g2^{c+h} = g2^{(c+h) mod (q+1)} eta^k with k in {0,1}, the reduced disc is eta^{-2k} times the raw one and (D) holds in both conventions (eta^{k(q+1)-2k} = eta^{k(q-1)} = 1); the verifier uses the raw convention matching (TP') verbatim - a reduced-convention implementation of B1/B2 shows spurious failures that are pure convention artifacts
scope: 全奇素数 q、W(3,q) ノルム模型の非拡散線(非対称・双璧とも)。証明は純代数(Lemma TP の直接展開 + K3171 §1 の座標恒等式 + (D) 恒等式)で有限計算に依存しない。数値検証(q≤41)は独立実装による照合であり証明の一部ではない。
evidence: 全称導出はキット notes/notes-0540z.md(Lemma TP §1、Theorem PN §2、系 §3、規約注記 §2a、U1 リード §4)。独立数値検証 verify_pn.py(B0-B8、q∈{5,7,11,13,17,19,23,29,31,37,41} ALL PASS、fails 0、B4 は全類で等式レベル、B8 は線ごとの t_P 再構成)。outputs/verify_pn.json。あわせて 0500z キット verify_struct.py の q=41 照合(S0-S7 ALL PASS、outputs/verify_struct_q41.json、0500z 残課題4の解消)。
relations:
- type: depends_on
  target: K3171
  note: "類pencil定義 (P1)(α_c,β_c,γ_c と Δ_c)、§1 座標恒等式 z^σ g − z g^σ = D·det(z,g)、(P4) 判別式因数分解と κ_j、(P5) 接線類のデッキ公式(PN-deck の合成相手)"
- type: depends_on
  target: K3109
  note: "trace 形 (D) 恒等式 disc(ĉ_c)·N(ĉ_c) = 2(t(ℓ)−t_P(c))(2350z 再導出、K3071 Lem 2.2 と正規化違いで同値)が Theorem PN 証明の最終段。接線 t 値定理 t(ℓ)=t_P(τ_ℓ) は PN-deck のもう一方の合成相手"
- type: depends_on
  target: K3071
  note: "(D) の正規化の原典(φ_t(s_P)=2(t−t_P)s_P)。Thm 2.3 profile 文字公式は PN-eps で使用"
- type: related
  target: K3079
  note: "Lemma R の ε_i = χ(2)(−1)^{i+h} を PN-eps として独立再導出(既知結果・新規性なし。定数が γ_q = −2/(ηδ²) まで pinned されたことが新しい)"
- type: related
  target: K3162
  note: "U1 ⟺ det C≠0 のコア還元に対し、√Δ_c が √(γ_q·η^c·(t−t_P)) = t 値差の平方根(×q-only 因子)と特定された。G = E^T E の文字和評価を t 値差代数上で q-universal 係数のみで組織できる(§4 リード)"
- type: related
  target: K3134
  note: "G の非対角成分が小さい事実の説明に向けて: 和項の √Δ_c 障害の正体が t 値差で書けた"
- type: related
  target: K3099
  note: "ペア t 値の閉形式 t_P = Tr(m²ζ^i)/2 と相異なる性(R4)が PN の右辺"
- type: related
  target: K3173
  note: "pencil–trace橋(K3173 BRIDGE: 2·N(g_{c+h})·Δ_c=(t−t_P)·det(g_{c+h},g_c)²)との整合・精密: PNはBRIDGEの類因子 det(g_{c+h},g_c)²/(2·N(g_{c+h})) を η^c で正規化すると q-only 定数 γ_q に落ちることを示す(det(g_{c+h},g_c)² = 2γ_q·η^{2c+h}・N(g_{c+h})=η^{c+h})。両キットの独立数値検証(B4 全類等式 vs BRIDGE/DISC)は相互整合。0630zの全非拡散線スコープ拡張とPNの全ケース成立(双璧・退化・接線含む)は同型の全称性"
- type: related
  target: K3077
  note: "デッキ係数 (A,B,C)・Thm SZ。PN-deck により deck → t(ℓ) が完全に明示化(s = √(A²+BC) は K3077/K3111 で存在)"
- type: related
  target: K3183
  note: "PN/PN-eps を主原料とする T1c 転移定理(c_P(ρa) = ext_{sP}(a)+h mod ncls、K3177 NEG との初等合成)が 1130z に全称証明閉鎖。1130z キット(oddq-t1c-proof-1130z)は本項目の追加証拠として、模型 kdet チャート規約での値レベル・全軌道(asym+twin)横断検査(q=5..23、verify_pn.py B4 とは別実装・別チャート、恒等式 Δ_c = −2η^c(t_a+t(c))/Dg2²、定数一致 γ_q = −2/(ηδ²) = −2/Dg2² は τ_K = g2^h ⟹ τ_K² = η で厳密)と、行不変量 T0(n²−4NuNv = m2、Lemma Z「n²−4NN = m²」+キット正規化、PN の行レベルの影として新規明示・全非スプレッド線で検査 0 失敗)を記録"
artifacts:
  - path: research/experiments/oddq-pencil-normalization-0540z-20261224/scripts/verify_pn.py
    role: verifier
    note: "B0-B8 検証器(定数・Lemma TP 形レベル・disc 比例・(D) 再検査・(PN) 全類等式・profile 公式・(TDF) 双璧側含む・(DECK)・(RECON) 線ごと)"
  - path: research/experiments/oddq-pencil-normalization-0540z-20261224/outputs/verify_pn.json
    role: output
    note: "q∈{5,...,41} 全結果(ALL PASS、fails 0)"
  - path: research/experiments/oddq-pencil-normalization-0540z-20261224/outputs/verify_struct_q41.json
    role: output
    note: "0500z キット verify_struct.py の q=41 照合(S0-S7 ALL PASS。0500z 残課題4の解消)"
  - path: research/experiments/oddq-pencil-normalization-0540z-20261224/notes/notes-0540z.md
    role: proof-note
    note: "§1 Lemma TP/(TP')、§2 Theorem PN と §2a 規約注記、§3 系(PN-eps/TDF/recon/deck)、§4 U1 リード、§5 検証"
  - path: research/experiments/oddq-t1c-proof-1130z-20261224/scripts/verify_disc_exact.py
    role: verifier-addendum
    note: "1130z 追加証拠: 模型規約での値レベル全軌道検査(asym+twin、q=5..23 ALL PASS 0 失敗、exact 3276 検査)+行不変量 T0 検査+κ_q = −2/Dg2² 閉形式・χ(Dg2²) = −1。verify_pn.py とは別実装・別チャート(kdet)による相互確認"
date: 2026-12-24
---

# pencil正規化定理

## 命題(status: proved、全称)

非拡散線 ℓ = 〈u₀, v₂〉(m = ττ_K)、類代表 g_c = g2^c、
類pencil判別式 Δ_c = β_c² − 4α_cγ_c(K3171 (P1))に対して:

1. **(TP) trace-pencil 比例補題**: 任意の z ∈ K、g ∈ K* で
   Tr(z/(g·τ_K)) = −(δ/N(g))·det(z,g)。
   δ = (g2−g2^σ)/τ_K ∈ GF(q)*。系として trace 形は
   Tr(Q/g2^{c+h}) = −(δ/η^c)·P_c(r,s)(全類で比例、零集合は
   ちょうど ℓ ∩ (類 c)、外隙も閉じる)。
2. **(PN) 主定理**:
   Δ_c = γ_q·η^c·(t(ℓ) − t_P(c))、
   γ_q = −2/(ηδ²) ∈ GF(q)*。
   定数は q のみに依存(線・類・行に依存する正規化因子は
   存在しない)。双璧線・退化類 c = class(Nu)・接線類でも成立
   (両辺の零はちょうど接線類で一致)。
3. **(PN-eps) 再導出(既知)**:
   非接線類で profile_ℓ(c) − 1 = χ(γ_q)·(−1)^c·χ(t(ℓ)−t_P(c))、
   χ(γ_q) = −χ(−2)。χ(2)(−1)^{c+h} の形で 2100z Lemma R と
   一致(独立な別ルート。公式自体に新規性はない)。
4. **(PN-TDF) t値差の接線類因数分解**:
   非対称 ℓ の接線類対 {i₁,i₂} と κ_j(K3171 (P4))に対し
   κ_j·det(g_{i₁},g_c)·det(g_{i₂},g_c) = γ_q·η^c·(t(ℓ)−t_P(c))
   (全類 c)。t 値差が2つの接線類線形形式で因数分解される。
5. **(PN-recon) 1線からの t_P 再構成**:
   t_P(c) = t(ℓ) − Δ_c/(γ_q·η^c)(任意の非拡散 ℓ)。
   各線の pencil データが大域ペア t 値表を再現する。
6. **(PN-deck) deck → t(ℓ) 閉形式**(0500z 残課題5):
   C≠0: t(ℓ) = Tr(m²·ζ^{class(W−2sNu)})/2 = Tr(m²·ζ^{class(W+2sNu)})/2
   (W = C·n + 2A·Nu、s = √(A²+BC))。
   C=0: t(ℓ) = t_P(class(Nu)) = t_P(class(λ²Nu−4Nv))。
   K3109 + K3171 (P5) の系(線幾何不要の明示写像として記録)。

## 意義

- 0500z 残課題1(χ(Δ_c) の正規化)を解消: 選択ビットが
  [c 割線] = [χ(γ_q)·(−1)^c·χ(t−t_P) = +1] として t 値差の
  χ だけで閉じた。正規化定数は行依存ですらなく q-only。
- E 行列成分の √Δ_c 障害(2015z/2215z の純文字公式否定の
  正体、K3171)が √(γ_q·η^c·(t−t_P)) = t 値差の平方根と特定
  された。(U1)(K3162: ⟺ det C≠0)への G = E^T E 文字和路線
  (K3134)を t 値差代数上で q-universal 係数のみで組織できる。
- (PN-deck) により deck 側データ (A,B,C,Nu,n,Nv) から
  接線類対・t(ℓ) まで完全に明示的に計算できる。

## 根拠

- 証明: キット notes/notes-0540z.md §1–§3(全称、純代数)。
  Lemma TP は直接展開、(PN) は (TP') の disc 比例と (D)
  恒等式(K3109/2350z、原典 K3071 Lem 2.2)の合成。η^h = −η
  (χ(η) = −1)が定数を q-only まで落とす。
- 独立検証: verify_pn.py B0–B8、q ∈ {5,...,41} ALL PASS
  (fails 0。B4 は全類等式、B8 は線ごとの t_P 再構成)。
  検証は証明の代替ではなく照合。
- q=41 では 0500z キット verify_struct.py(S0–S7)も ALL PASS
  (0500z 残課題4の解消)。

## 限界・今後

- (PN) は非拡散線に限る(拡散線は pencil が自明)。
- G = E^T E の文字和評価そのものは未着手(§4 リード:
  t 値差代数での再攻撃、ker B 零和3分割(K3163)の
  pencil 幾何化との接続は open)。
- (PN-eps) は既知結果の再導出であり新規主張ではない。
