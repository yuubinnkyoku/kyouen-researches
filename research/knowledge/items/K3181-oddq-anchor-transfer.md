---
id: K3181
title: "ANCHOR-TRANSFER バンドル (奇数qノルム模型・asym行): Y-アンカー統一半ビット公式（secant+tangent、tangent C≠0 は proved）・ρ-アンカースワップ Y_i^{ρa} = κ_i·τ_K·Y_{σ(i)}^a（σ ∈ {id,swap}、不変積 χ(κ₁κ₂) = −1、parallel 変種は q=17 で初出現）・RHO-TRANSFER E[ρa][P] = χ(−1)(−1)^{m+isB+flip}χ(κ₁(a))v̂_a(ê)u[P]^{ε₂}（E の ρ 行を行 a のチャート関数から再構成、導出+全件検証）・T3-RANK1（T3 = E[a][sP]·E[ρa][P] が rank-1、q≤23）と UW (K3179) への含意ルート・ディスク法則 γ_q = −χ(−2)・EPS-XOR。検証は7素数 q=5..23 全主張 0 失敗"
kind: proposition
status: proved (UNIF-HALFBIT tangent C≠0 = VIETA退化極限+TANSEC、secant = K3176) + derived (RHO-TRANSFER = UNIF-HALFBIT+ANCHOR-SWAP+T1c からの初等帰結、T1c = ディスク法則+t恒等式から導出、EPS-XOR閉形式 ξ(P) = [(P+h) mod ncls < (d−P−h) mod ncls] も T1c から初等導出) + computed (ANCHOR-SWAP・T3-RANK1・ディスク法則χレベル・γ_q閉形式の検証 q=5..23)
topics: oddq, cprime, quadratic-character, involution, half-bit, anchor, chart, rank-one
aliases: [UNIF-HALFBIT, ANCHOR-SWAP, RHO-TRANSFER, T3-RANK1, T3-UW, EPS-XOR, DISC-LAW-GAMMA, parallel-variant]
relations:
  - type: derived_from
    target: K3176
    note: "secant 半ビット = SEC-CHAR（proved）。Y-アンカーは C≠0 行では Z₁,Z₂ と同一、C=0 行では kit の退化錨に A スケーリング（Y₁ = A·Nu, Y₂ = A·(λ²Nu−4Nv)）——C=0 secant で χ(A) のズレを吸収し全行統一"
  - type: derived_from
    target: K3174
    note: "T1c（c_P(ρa) = ext_{sP}(a)+h mod ncls）は PN/t-恒等式+ディスク法則から導出済み。TRANSFER の ê 整列は T1c そのもの"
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
    role: verifier-addendum
    note: "ξ(P) 閉形式 [(P+h) mod ncls < (d-P-h) mod ncls] と outputs の ξ 表の照合（51ペア 0 不一致）"
  - path: research/experiments/oddq-anchor-transfer-1100z-20261224/notes/notes-1100z.md
    role: proof-notes
    note: "UNIF-HALFBIT tangent 証明（VIETA 退化極限 y₀ = ∓s/α）、TRANSFER 導出（随伴恒等式+extフリップ+χ(κ₂) = −χ(κ₁)）、γ_q = −χ(−2)、残課題"
date: 2026-12-24
---

# ANCHOR-TRANSFER バンドル（proved tangent + derived transfer + computed 検証）

## 主張と status

### UNIF-HALFBIT（統一半ビット公式; proved: secant/tangent C≠0, verified: tangent C=0）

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
- tangent C=0（c₀ = cls(Nu)）は verified only（q≤23 bad=0）。

### ANCHOR-SWAP（computed; 証明は未解決）

各行 a に σ(a) ∈ {id, swap}・κ₁, κ₂ ∈ GF(q)* があり
Y_i^{ρa} = κ_i·τ_K·Y_{σ(i)}^a。crossed（swap）が多数派、
**parallel（id）は q=17（行13↔17）・q=23（行6↔16）で初出現**。
不変積 κ₁κ₂ = (Y₁^{ρa}Y₂^{ρa})/(η·Y₁^aY₂^a) はラベリングに依存せず
**χ(κ₁κ₂) = −1 が全行で成立**（両変種）。ρ 不動行は必ず crossed。

### T1c（derived + verified）

c_P(ρa) ≡ ext_{sP}(a) + h (mod ncls)（sec 型全 (a,P)、q≤23 で 0 失敗）。

### RHO-TRANSFER（derived; 主結果）

E[ρa][P] = χ(−1)·(−1)^{m+isB+flip}·χ(κ₁(a))·v̂_a(ê)·u[P]^{ε₂}
（m = 折り返し [c_P(ρa)+h ≥ ncls]、isB = tangent の部分ケース、
flip = [σ = crossed ∧ sec 型]、ê = ext_{sP}(a) または (c₂+h) mod ncls）。
UNIF-HALFBIT + ANCHOR-SWAP + T1c からの初等帰結（随伴恒等式
det(μx,y) = det(x,μ^q y)、ext フリップ χ(det Y₁) = −χ(det Y₂)、
χ(κ₂) = −χ(κ₁)）。**E の ρ 行は行 a のチャート関数だけで再構成できる**
（ρ の除去）。全 (a,P) 435 エントリ q≤23 で 0 失敗。

### T3-RANK1 / T3-UW（computed）

T3(a,P) := E[a][sP]·E[ρa][P] は rank-1（q≤23 長方形条件 0 失敗）。
T3(a,P)·T3(a,sP) = w_a(P)·w_{ρa}(P) = χ(−1)（0 失敗）。
T3-RANK1 + μ∘s = χ(−1)μ ⟹ UW (K3179) は初等帰結。
TRANSFER により証明負担は (i) ANCHOR-SWAP、(ii) T1c、
(iii) 単一行チャート対積+u 因子の rank-1 分解、に分解。

### ディスク法則 γ_q（computed + 部分導出）

Δ_c(a) = 0 ⟺ t_a + t(c) = 0、χ(Δ_c(a)) = γ_q·(−1)^c·χ(t_a+t(c))、
**γ_q = −χ(−2)**（7素数全一致: 5,7,13,23 で +1、11,17,19 で −1）。

### EPS-XOR（derived from T1c + computed 検証）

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
