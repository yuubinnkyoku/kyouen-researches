---
id: K3181
title: "ANCHOR-TRANSFER バンドル (奇数qノルム模型・asym行): Y-アンカー統一半ビット公式（secant+tangent 全ケース proved）・ρ-アンカースワップ Y_i^{ρa} = κ_i·τ_K·Y_{σ(i)}^a（σ ∈ {id,swap}、存在部 proved・不変積 κ₁κ₂ = −(−1)^{flip}·det^{ρa}/(η·det^a)、parallel 変種は q=17 で初出現）・RHO-TRANSFER E[ρa][P] = χ(−1)(−1)^{m+isB+flip}χ(κ₁(a))v̂_a(ê)u[P]^{ε₂}（E の ρ 行を行 a のチャート関数から再構成、導出+全件検証）・T3-RANK1（T3 = E[a][sP]·E[ρa][P] が rank-1、q≤23）と UW (K3179) への含意ルート・ディスク法則 γ_q = −χ(−2)・EPS-XOR。検証は7素数 q=5..23 全主張 0 失敗"
kind: proposition
status: proved (UNIF-HALFBIT 全ケース: secant = K3176、tangent C≠0 = VIETA退化極限+TANSEC、tangent C=0 = K3185 TAN-C0 (c₀、1330z、厳密等式 y₀ = A/γ_{c₀}) + K3186 TAN-C1 (第2接線類 c₁、1400z、厳密等式 y₁ = −A/α); T1c = K3183 として全称証明閉鎖(1130z、PN+NEG の初等合成); EPS-XOR閉形式 ξ(P) = [(P+h) mod ncls < (d−P−h) mod ncls] も T1c から初等導出ゆえ proved; ディスク法則 γ_q = −χ(−2) は K3174 PN/PN-eps により proved——1100z 時点の「not proved」残課題は K3174 の見落としで、1130z に訂正) + derived (RHO-TRANSFER = UNIF-HALFBIT+ANCHOR-SWAP+T1c からの初等帰結; 未証明原料なし見込み——ANCHOR-SWAP 存在部は K3187、C2b は K3189、tangent C=0 半ビットは K3185/K3186 で proved 化、κ₁ 値公式は K3192 により UW 構造ルートから外れ正確値版の転送のみが依存、残作業は導出本体の書き下ろし) + computed (T3-RANK1の検証 q=5..23)
topics: oddq, cprime, quadratic-character, involution, half-bit, anchor, chart, rank-one
aliases: [UNIF-HALFBIT, ANCHOR-SWAP, RHO-TRANSFER, T3-RANK1, T3-UW, EPS-XOR, DISC-LAW-GAMMA, parallel-variant]
relations:
  - type: depends_on
    target: K3176
    note: "secant 半ビット = SEC-CHAR（proved）。Y-アンカーは C≠0 行では Z₁,Z₂ と同一、C=0 行では kit の退化錨に A スケーリング（Y₁ = A·Nu, Y₂ = A·(λ²Nu−4Nv)）——C=0 secant で χ(A) のズレを吸収し全行統一"
  - type: depends_on
    target: K3174
    note: "ディスク法則 γ_q = −χ(−2) は PN/PN-eps により proved（定数 γ_q = −2/(ηδ²) = −2/Dg2²、τ_K = g2^h ⟹ τ_K² = η。1100z 残課題#2 の「not proved」は K3174 の見落としで 1130z に訂正）。T1c（c_P(ρa) = ext_{sP}(a)+h mod ncls）は PN+NEG から全称証明閉鎖（K3183）。TRANSFER の ê 整列は T1c そのもの"
  - type: depends_on
    target: K3183
    note: "T1c の全称証明（1130z、K3174+K3177+K3099 の初等合成）。本バンドルの T1c と EPS-XOR 閉形式の status は K3183 により proved に昇格。RHO-TRANSFER の T1c 脚は proved になった"
  - type: related
    target: K3185
    note: "tangent C=0 半ビットの c₀ = cls(Nu) 側が K3185 TAN-C0 で proved 化（1330z、厳密等式 y₀ = A/γ_{c₀}、モデル橋も本ケースは proved）。1100z §8 残課題 3 が閉鎖。ただし C=0 行の接線類は2個（K3171 P5b）で、第2類 c₁ 側は K3186 TAN-C1 で proved 化——これで UNIF-HALFBIT の全ケース（両接線類込み）が proved になった。残る未証明原料は ANCHOR-SWAP とチャート rank-1 恒等式のみ"
  - type: related
    target: K3186
    note: "tangent C=0 の第2接線類 c₁ = cls(Y₂)（接線点 −(λ/2)u0+v2）が K3186 TAN-C1 で proved 化（1400z、厳密等式 y₁ = −A/α、生存錨 Y₁、モデル橋も proved）。UNIF-HALFBIT は全類・両接線類で完全 proved"
  - type: depends_on
    target: K3187
    note: "ANCHOR-SWAP の存在部が K3187 で proved 化（1330z、PHI-EQV + ρ のペアレベル定義 + census 事実 F1/F2）。C2b は KAP-PROD/S-CHI により行不変量の χ-恒等式 χ(det^a·det^{ρa}) に簡約され、K3189 C2b-ALL により全ペアタイプで proved 閉鎖。S2-LAW も K3188 S2-MASTER で proved。κ₁ の値公式（§10-4）は K3192 により UW の critical path から外れた（正確値版の転送のみが依存）"
  - type: related
    target: K3192
    note: "RHO-PATH: 転送式の χ(κ₁(a)) 因子は P に依存しない行分離符号であり、T3 レベルの積（T3-UW・長方形条件）でキャンセルする。よって UW (K3179) へのルートは κ₁ 値公式（K3187 §10-4）を必要とせず、残る未証明要素は単一行チャート rank-1 恒等式（1100z §8-4）のみ。正確値版の転送（ρ 行の値再構成）に限り §10-4 が依存になる。本項目の (i)〜(iii) 分解が最初から正しかったことを確認"
  - type: related
    target: K3179
    note: "T3(a,P)·T3(a,sP) = w_a(P)w_{ρa}(P) = χ(−1)（検証）。T3-RANK1 + μ(sP) = χ(−1)μ(P) ⟹ UW が初等帰結なので、本バンドルは UW の証明ルートを「単一行チャートの組合せ論」に帰着させる。残る証明負担: ANCHOR-SWAP・T1c・チャート rank-1 恒等式"
  - type: related
    target: K3180
    note: "UW-X は E[j][P]E[ρj][P] の s-同変性。T3 は E[a][sP]E[ρa][P] の rank-1 というより強い（行可分な）構造で、C8 により UW と整合"
  - type: related
    target: K3177
    note: "ρ/s 対合の構造（NEG バンドル）の上に K レベルの錨スワップが乗る。χ(κ₁κ₂) = −1 は行の平方根 s の符号選択に依存しない不変量"
artifacts:
  - path: research/experiments/oddq-anchor-transfer-1100z-20261224/scripts/verify_anchor_transfer.py
    role: verifier
    note: "C1..C8 一括検証（統一半ビット・アンカースワップ crossed/parallel 検出・T1c・ρ-transfer 導出式・T3 rank-1・eps-xor・T3-UW・ディスク法則）、7素数全 0 失敗"
  - path: research/experiments/oddq-anchor-transfer-1100z-20261224/outputs/anchor_transfer.json
    role: data
    note: "7素数の失敗数（全 0）・κ/σ/ξ/γ_q 表・435 transfer エントリ"
  - path: research/experiments/oddq-anchor-transfer-1100z-20261224/scripts/check_xi_closed_form.py
    role: verifier
    note: "ξ(P) 閉形式 [(P+h) mod ncls < (d-P-h) mod ncls] と outputs の ξ 表の照合（51ペア 0 不一致）"
  - path: research/experiments/oddq-anchor-transfer-1100z-20261224/notes/notes-1100z.md
    role: proof
    note: "UNIF-HALFBIT tangent 証明（VIETA 退化極限 y₀ = ∓s/α）、TRANSFER 導出（随伴恒等式+extフリップ+χ(κ₂) = −χ(κ₁)）、γ_q = −χ(−2)、残課題"
  - path: research/experiments/oddq-t1c-proof-1130z-20261224/notes/notes-1130z.md
    role: proof
    note: "1130z: T1c 全称証明（§3、K3183 として分冊）、ディスク法則 status 訂正（§2/§5）、行不変量 T0、模型規約での値レベル全軌道横断検査"
  - path: research/experiments/oddq-t1c-proof-1130z-20261224/scripts/verify_disc_exact.py
    role: verifier
    note: "ディスク法則の値レベル全軌道検査（asym+twin、q=5..23、0 失敗）+ T0 行不変量検査"
  - path: research/experiments/oddq-t1c-proof-1130z-20261224/outputs/at_repro_q23.json
    role: data
    note: "本キット（vendored probe_t3proof.py 含む）の q=23 再現が出版済み anchor_transfer.json と byte-exact であることの証明書"
  - path: research/experiments/oddq-tanc0-1330z-20261224/notes/notes-1330z.md
    role: proof
    note: "1330z: TAN-C0 証明（§8 残課題 3 の解決）——厳密等式 y₀ = A/γ_{c₀} による UNIF-HALFBIT tangent C=0 の proved 昇格、モデル橋の proved 化、K3182 交叉"
  - path: research/experiments/oddq-tanc0-1330z-20261224/scripts/verify_tan_c0.py
    role: verifier
    note: "T0〜T6 検査（C=0 行 13 本、q=5..29、ALL PASS）。1100z の q≤23 を q=29 に拡大"
  - path: research/experiments/oddq-tanc1-1400z-20261224/notes/notes-1400z.md
    role: proof
    note: "1400z: TAN-C1 — 第2接線類 c₁ = cls(Y₂) の組み立て（厳密等式 y₁ = −A/α の直接証明・錨公式・モデル橋 proved 化・K3185 記述訂正）、K3186 として分冊"
  - path: research/experiments/oddq-anchorinv-1330z-20261224/notes/notes-1330z.md
    role: proof
    note: "1330z: ANCHOR-SWAP 存在部の証明（PHI-EQV + C2-EXIST）、D-FORM/KAP-PROD/S-CHI/T-NEG/FIXED-CHAR の証明、S2-LAW（s² = α_q t² + β_q、51 行 + 416 乱数対で verified、普遍）、構造観察（tau=0 行は C=0、parallel は混合ペアのみ）"
  - path: research/experiments/oddq-anchorinv-1330z-20261224/scripts/check_anchor_invariants.py
    role: verifier
    note: "新恒等式群の per-row 検証器（D-FORM, KAP-PROD, S-CHI, PHI クラスシフト, T-NEG, FIXED, F1/F2）。51 行全 0 失敗"
  - path: research/experiments/oddq-anchorinv-1330z-20261224/scripts/probe_s2_law.py
    role: verifier
    note: "S2-LAW の普遍性プローブ（乱数正規化対、seed 固定）。416/416 PASS、0 失敗"
date: 2026-12-24
---

# ANCHOR-TRANSFER バンドル（proved tangent + derived transfer + computed 検証）

## 主張と status

### UNIF-HALFBIT（統一半ビット公式; proved: 全ケース——secant C≠0/C=0・tangent C≠0/C=0）

asym 行 a の半ビットが定義される全類 c（secant・tangent 両方）で
δ_{a,c} = χ(−1)·χ(det(Y_i, g_c))（i は det ≠ 0 の錨）。Y-アンカーは
C≠0: (Z₁, Z₂)、C=0: (A·Nu, A·(λ²Nu−4Nv))。接線類の組は
ちょうど {cls(Y₁), cls(Y₂)}。

- secant C≠0 = K3176 SEC-CHAR（proved）。
- tangent C≠0 は **proved**: VIETA 退化極限で y₀^{alg} = −(Cβ+2Aα)/2α²、
  接線では (Cβ+2Aα)² = 4s²α²（TANSEC）より y₀^{alg} = ∓s/α となり、
  非消滅錨の det は ∓4sα で χ が一致（notes §1）。
  モデル正規化 μ² の χ 不変性は secant hb（0800z）と同一の実証的前提
  （tangent 側も q≤13 で直接確認）。
- tangent C=0（c₀ = cls(Nu)）は **proved（K3185 TAN-C0、1330z）**: 厳密等式
  y₀ = Nu/g_{c₀} = A/γ_{c₀}（±なし）から χ レベルが即座に出る。
  検証は q≤29（1100z の q≤23 を拡大、C=0 行 13 本 T0〜T6 ALL PASS）。
  第2接線類 c₁ = cls(Y₂)（接線類は K3171 P5b により2個）は
  **proved（K3186 TAN-C1、1400z）**: 厳密等式 y₁ = −A/α（生存錨 Y₁）。
  両類で tangent C=0 が完全 closed。

### ANCHOR-SWAP（存在部 proved; K3187、C2b は K3189 で全ペアタイプ proved）

各行 a に σ(a) ∈ {id, swap}・κ₁, κ₂ ∈ GF(q)* があり
Y_i^{ρa} = κ_i·τ_K·Y_{σ(i)}^a。crossed（swap）が多数派、
**parallel（id）は q=17（行13↔17）・q=23（行6↔16）で初出現**
（parallel は混合ペア（C=0, C≠0）のみに出現、C≠0–C≠0 ペア 43/43 は crossed）。
**存在部は K3187 で proved**: φ(y) = y^q/y ∈ μ_{q+1} により
GF(q)* 倍の比例はクラスシフト cls(Y_i^{ρa}) = cls(Y_{σ(i)}^a)+h と
同値（PHI-EQV）であり、シフトは ρ のペアレベル定義 + census 全単射
（F1: 行↔接線ペア、F2: 接線類 = ペアの2類）から従う。
**不変量積の明示公式（K3187 KAP-PROD, proved）**:
κ₁κ₂ = −(−1)^{flip}·det^{ρa}/(η·det^a)、det^a = kdet(Y₁,Y₂) =
−4sC²（C≠0）/ 4A³（C=0）。**C2b χ(κ₁κ₂) = −1 ⟺ χ(det^a·det^{ρa}) =
+1（crossed）/ chN（parallel）**（S-CHI、C≠0 行では χ(s_a·s_{ρa})）。
**C2b は K3189 C2b-ALL により全ペアタイプ（Cn–Cn・混合・C0–C0・
不動行）で proved**（混合ペアでは χ(A) が両分枝でキャンセル）。
ρ 不動行は必ず crossed で
κ₁κ₂ = η^{-1}、t_a = 0、2τ_a ≡ d−h (mod ncls)。

### T1c（proved; K3183）

c_P(ρa) ≡ ext_{sP}(a) + h (mod ncls)。1130z に全称証明閉鎖
（K3183: PN/PN-eps + NEG-class/NEG-row + MU + d-odd/h二分法の
初等合成、証明は oddq-t1c-proof-1130z キット notes §3）。
sec 型全 (a,P)、q≤23 で 0 失敗（C3 による検証は出版時のまま）。

### RHO-TRANSFER（derived; 主結果）

E[ρa][P] = χ(−1)·(−1)^{m+isB+flip}·χ(κ₁(a))·v̂_a(ê)·u[P]^{ε₂}
（m = 折り返し [c_P(ρa)+h ≥ ncls]、isB = tangent の部分ケース、
flip = [σ = crossed ∧ sec 型]、ê = ext_{sP}(a) または (c₂+h) mod ncls）。
UNIF-HALFBIT + ANCHOR-SWAP + T1c からの初等帰結（随伴恒等式
det(μx,y) = det(x,μ^q y)、ext フリップ χ(det Y₁) = −χ(det Y₂)、
χ(κ₂) = −χ(κ₁)）。**E の ρ 行は行 a のチャート関数だけで再構成できる**
（ρ の除去）。全 (a,P) 435 エントリ q≤23 で 0 失敗。
**K3192 RHO-PATH（1308z 追補）**: χ(κ₁(a)) は P に依存しない行分離符号
であり、T3 レベルの積でキャンセルする。よって UW へのルートは
κ₁ 値公式（K3187 §10-4）を必要とせず、正確値版の転送（値再構成）に
限り §10-4 が依存になる。C2b proved (K3189) 以降、記号的転移恒等式の
導出に未証明原料は残っていない見込み（残作業は書き下ろしの完了）。

### T3-RANK1 / T3-UW（computed）

T3(a,P) := E[a][sP]·E[ρa][P] は rank-1（q≤23 長方形条件 0 失敗）。
T3(a,P)·T3(a,sP) = w_a(P)·w_{ρa}(P) = χ(−1)（0 失敗）。
T3-RANK1 + μ∘s = χ(−1)μ ⟹ UW (K3179) は初等帰結。
TRANSFER により証明負担は (i) ANCHOR-SWAP【存在部 proved: K3187、
C2b も proved: K3189】、(ii) T1c【proved: K3183】、
(iii) 単一行チャート対積+u 因子の rank-1 分解、に分解。
**K3192 により (iii) が UW に向けた唯一の残存未証明要素と確定**
（κ₁ 値公式は (i)〜(iii) のいずれにも不要）。

### ディスク法則 γ_q（proved; K3174 PN/PN-eps、1130z 訂正）

Δ_c(a) = 0 ⟺ t_a + t(c) = 0、χ(Δ_c(a)) = γ_q·(−1)^c·χ(t_a+t(c))、
**γ_q = −χ(−2)**（5,7,13,23 で +1、11,17,19 で −1）。
**1130z 訂正**: 1100z では「verified のみ」と残課題#2 に置いていたが、
これは K3174 Theorem PN（0540z 出版、1100z より前）の見落としで、
定数込みの厳密恒等式（模型規約では Δ_c = −2η^c(t_a+t(c))/Dg2²、
κ_q = −2/Dg2² = γ_q は τ_K = g2^h から厳密）として既に proved。
1130z キットが値レベル・全軌道（asym+twin）の横断検査を追加
（q=5..23、3276 検査 0 失敗）と、行不変量 T0
（n²−4NuNv = m2、Lemma Z+正規化で proved）を記録。

### EPS-XOR（proved; T1c (K3183) からの初等導出 + computed 検証）

ε₁(a,sP) ⊕ ε₂(ρa,P) = ξ(P)（P のみの関数、q≤23 で 0 失敗）。
**閉形式（addendum）**: ξ(P) = [(P+h) mod ncls < (d−P−h) mod ncls]
（ξ(P) = 1 ⟺ ペア P の代表類の s-像がペア sP の代表類）。
T1c を2回適用するだけで導出できる（notes §6.1、QED）:
c_{sP}(a) = ext_P(ρa)+h と ε₂ の場合分けで、両ケースの XOR が
同じ比較式に帰着する。check_xi_closed_form.py が ξ 表と閉形式を
照合（7素数51ペア、0 不一致）。

## 検証

verify_anchor_transfer.py: 7素数 q ∈ {5,7,11,13,17,19,23}、全主張
0 失敗（内訳は notes §7 の表、C4 transfer 435 エントリ）。
検証は証明の一部ではない。UNIF-HALFBIT の chN 因子は
q ≡ 1/3 mod 4 で分離確認（q=7,11 で chN 抜き 100% 失敗）。

## 位置づけ

- 0800z SEC-CHAR（secant）を全類（tangent 含む）に拡張し、
  C=0 行も A スケーリングで統一。半ビットの全体が「行の錨 2 本の
  行列式」で読める。
- E 行列の理論（K3179 UW・K3180 UW-X）に対し、**行チャートとの明示的
  橋**を与える: ρ 行の除去により、UW の証明は交差行積ではなく
  単一行のチャート量の組合せ論に帰着する（K3180 §位置づけの
  「証明の本質」の別ルート）。
- parallel 変種の初出現（q=17）は、σ を考慮しない旧定式化では
  q=17 で必ず失敗するという予言を意味する（q≤13 だけの検証では
  検出不可能だった分岐）。
- **K3192 RHO-PATH（1308z 追補）**: UW への critical path は
  (i) C2b【proved: K3189】+ (ii) T1c【proved: K3183】+
  (iii) 単一行チャート rank-1 恒等式【open】に確定。
  κ₁ 値公式（K3187 §10-4）は正確値版の転送にのみ必要。
