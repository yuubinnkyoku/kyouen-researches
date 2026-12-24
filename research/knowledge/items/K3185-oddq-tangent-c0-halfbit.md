---
id: K3185
title: "TAN-C0 (proved): C=0行のtangent半ビット — 接線類はc₀=cls(Nu)・接線点u0・F_{c₀}=γ_{c₀}b²、厳密等式 y₀ = Nu/g_{c₀} = A/γ_{c₀}（±なし）から δ_{a,c₀} = χ(y₀) = χ(−1)χ(det(Y₂,g_{c₀}))。UNIF-HALFBIT (K3181) の最後の verified-onlyケースを閉じ、全4ケースproved化。モデル橋も本ケースはproved（p = a·u0、z_stored = a²y₀）"
kind: proposition
status: proved
topics: oddq, cprime, quadratic-character, half-bit, tangent, anchor, chart
aliases: [TAN-C0, tangent C=0 half-bit, C=0行接線半ビット]
relations:
  - type: closes_task
    target: K3181
    note: "1100zノート§8残課題3「C=0行のtangent半ビット(c₀=cls(Nu))の代数証明」を解決。UNIF-HALFBITの4ケース（secant C≠0/C=0・tangent C≠0/C=0）が全てprovedになった。ANCHOR-SWAPは影響を受けず未証明のまま"
  - type: derived_from
    target: K3176
    note: "secant C=0のδ = χ(−A/α_c)（系C0）と対称のtangent版。行の平方根sすら不要で、デッキ係数の有理計算でhalf-bitが出る"
  - type: related
    target: K3182
    note: "ZPCI-UNIFのtangent case 1（κ = C_{c₀}）がC=0行の接線類で値レベルで成立（y₀²γ_{c₀}² = A² = A²+BC、T6交叉検証）。K3182 §6(b)のリードの実行。K3182のA = det(Nu,Nv)と本項目のA = −det(Nu,Nv)（1100z規約）は符号が逆"
  - type: related
    target: K3183
    note: "RHO-TRANSFERの原料のうちUNIF-HALFBIT脚は本項目でprovedが揃った。残る未証明原料はANCHOR-SWAP（K3181 §2）とチャートrank-1恒等式（§8の4）"
  - type: related
    target: K3184
    note: "T3-INV（1200z）と合わせると、T3-RANK1証明に必要なUNIF-HALFBIT側の原料は本項目で全てprovedになった。残るはANCHOR-SWAP（K3181 §2）と単一行チャートrank-1恒等式（K3181 §8の4）"
  - type: completed_by
    target: K3186
    note: "C=0行の接線類は2個（K3171 P5b: {cls(Nu), cls(λ²Nu−4Nv)}）で、本項目が証明したのは c₀ = cls(Nu) 側のみ。第2接線類 c₁ = cls(Y₂)（接線点 −(λ/2)u0+v2、厳密等式 y₁ = −A/α）は K3186 TAN-C1 で proved 化され、UNIF-HALFBIT は全類で（記録上も）完全 proved になった。本項目の定理記述「接線類は c₀」は部分特徴づけ（c₀ 側の証明・検証はそのまま有効）"
artifacts:
  - path: research/experiments/oddq-tanc0-1330z-20261224/notes/notes-1330z.md
    role: proof
    note: "証明ノート: §0規約（1100z踏襲・A = −det(Nu,Nv)）・§1定理と1行証明（(i) F_{c₀}=γ_{c₀}b²二重根[1:0]・(ii) 厳密等式y₀ = A/γ_{c₀}・(iii) χ(−1)χ(det(Y₂,g_{c₀})) = χ(y₀)）・モデル橋のproved化・§2 UNIF-HALFBIT status・§3検証表"
  - path: research/experiments/oddq-tanc0-1330z-20261224/scripts/verify_tan_c0.py
    role: verifier
    note: "T0〜T6検査（C=0検出・c₀一意接線・厳密等式T2・UNIF式T3・錨構造T4・モデル橋T5・K3182交叉T6）、q=5..29全C=0行13本"
  - path: research/experiments/oddq-tanc0-1330z-20261224/outputs/verify_tan_c0.json
    role: data
    note: "q ∈ {5,7,11,13,17,19,23,29}の全検査結果（ALL PASS・失敗0・exact 13/13）"
date: 2026-12-24
---

# TAN-C0: C=0 行の tangent 半ビット（proved）

## 定理

C = 0（= det(Nu,n) = 0、1100z 規約 A = −det(Nu,Nv)）の asym rep 行 a に対し:

1. 接線類は c₀ = cls(Nu)、接線点は u0。
   F_{c₀}(a,b) = γ_{c₀}b²（二重根 [1:0]）、γ_{c₀} = det(Nv,g_{c₀}) ≠ 0。
2. **厳密等式**（± なし）: y₀ = Nu/g_{c₀} = A/γ_{c₀}。
3. δ_{a,c₀} = χ(y₀) = χ(−1)·χ(det(Y₂,g_{c₀}))、Y₂ = A(λ²Nu−4Nv)
   （非消滅錨。消滅錨は Y₁ = A·Nu）。

## 証明（1 行）

Nu = ν·g_{c₀}（ν ∈ GF(q)*）と置くと y₀ = ν で、
A = −det(Nu,Nv) = −ν·det(g_{c₀},Nv) = ν·γ_{c₀}。ゆえに y₀ = A/γ_{c₀}。
また det(Y₂,g_{c₀}) = −4Aγ_{c₀} なので
χ(−1)·χ(det(Y₂,g_{c₀})) = χ(4Aγ_{c₀}) = χ(Aγ_{c₀}) = χ(A/γ_{c₀}) = χ(y₀)
（χ(γ²) = 1）。∎

(i) の場合分け: A_{c₀} = det(Nu,g_{c₀}) = 0、B_{c₀} = λ·A_{c₀} = 0
（n = λNu、λ ∈ GF(q)* は class(n) = class(Nu) から）、
C_{c₀} = γ_{c₀} ≠ 0（class(Nv) ≠ c₀、さもないと A = 0 で退化）。

## モデル橋（本ケースは proved）

接線点の保存代表は p = a·u0（a ∈ GF(q)*）と書け、
z_stored(p) = a²·y₀。ゆえに χ(モデル half-bit) = χ(a²)χ(y₀) = χ(y₀)。
K3182 §3 の z_stored = a²·z̃ 同一視と同じ平方倍議論で、他の proved
ケース（secant hb・tangent C≠0）が共有していた μ² 不変性の実証的前提を
本ケースでは必要としない。

## 検証

q ∈ {5,7,11,13,17,19,23,29}、C=0 行 13 本（q=13 が 3 本最多）。
T0（C=0検出・λ∈GF(q)*）・T1（c₀ 一意・類 c₀ の行上の点はちょうど1個）・
T2（厳密等式、値レベル 13/13）・T3（UNIF 式）・T4（錨構造）・
T5（モデル橋）・T6（K3182 交叉 y₀²γ² = A²）ALL PASS、失敗 0。
検証は独立実装による照合であり証明の一部ではない。
1100z キットの q ≤ 23 検証を q = 29 に拡大。

## 意義

- UNIF-HALFBIT（K3181）の全ケースが proved: secant C≠0（K3176）・
  secant C=0（K3176 系C0）・tangent C≠0（1100z §1 VIETA 退化極限）・
  **tangent C=0（本項目）**。1100z §8 残課題 3 閉鎖。
- half-bit の全体（secant・tangent・C≠0・C=0）が「行の錨 2 本の
  行列式」δ = χ(−1)χ(det(Y_i,g_c)) で読めることが全ケース proved になった。
- RHO-TRANSFER（K3181 主結果）の未証明原料は ANCHOR-SWAP と
  チャート rank-1 恒等式のみに減った。
- **訂正 (1400z)**: C=0 行の接線類は2個（K3171 P5b:
  {cls(Nu), cls(λ²Nu−4Nv)} = {cls(Y₁), cls(Y₂)}）で、本項目の定理は
  c₀ 側の部分特徴づけだった。第2接線類 c₁ の半ビットは
  K3186 TAN-C1（厳密等式 y₁ = −A/α、生存錨 Y₁）で proved 化され、
  UNIF-HALFBIT の tangent C=0 は両接線類で完全 closed になった。
