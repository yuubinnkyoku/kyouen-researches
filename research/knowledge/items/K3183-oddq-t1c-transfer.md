---
id: K3183
title: "T1c 転移定理(奇数qノルム模型・asym行・全奇素数qでproved): 任意の asym 行 a とペア P ≠ τ_{ρa} に対しペア P は行 ρa で sec 型で、その割線(E-)類は c_P(ρa) ≡ ext_{sP}(a) + h (mod ncls)。行 a のペア sP の外隙類に半周期シフトを施すだけで ρ 行の割線類が決まる。証明は出版済み proved 原料のみから初等: (−1)^h = −χ(−1)(K3177 h二分法+Euler)、NEG-class t_P(c+h)=−t_P(c)(K3177)、NEG-row t_{ρa}=−t_a(K3177)、PN/PN-eps(K3174: Δ_c=γ_qη^c(t−t_P)、零=接線類、χ(γ_q)=−χ(−2))、NEG-pair pair(c+h)=s(pair(c))(K3177)、MU t_P(d−c)=t_P(c)(K3099)、d奇(K3177)。系: (1) sec型閉包 (a,sP) sec型 ⟹ (ρa,P) sec型、(2) EPS-XOR 閉形式 ξ(P)=[(P+h) mod ncls < (d−P−h) mod ncls] が proved に昇格(1100z §6.1 導出の唯一の未証明仮説が T1c だった)、(3) RHO-TRANSFER の未証明原料が ANCHOR-SWAP と UNIF-HALFBIT tangent C=0 と導出本体の書き下ろしに縮小"
kind: proposition
status: proved
topics: [geometry, algebra, number-theory, involution, transfer]
aliases: [T1c, transfer-theorem, sec-type closure, EPS-XOR closed form (corollary)]
relations:
  - type: derived_from
    target: K3174
    note: "PN-eps の χ 形式を外隙類 e と類 e+h の両方に適用するのが証明の核。γ_q = κ_q = −2/Dg2² の定数一致は τ_K = g2^h ⟹ τ_K² = η、δ = Dg2/τ_K から厳密（模型規約と出版規約の橋は 0830z 確立・出版記録と byte-exact）"
  - type: derived_from
    target: K3177
    note: "NEG-class・NEG-row・NEG-pair（well-defined 性は 2h≡0 mod ncls）・系 d-odd・h 二分法を全て使用。T1c は NEG バンドルと PN の合成としての性格が強い"
  - type: derived_from
    target: K3099
    note: "MU 軌道定数トレース t_P(d−c) = t_P(c) を相手類の外隙性の証明（ステップ viii）で使用"
  - type: refines
    target: K3181
    note: "K3181 の T1c（derived + verified）を proved に昇格。EPS-XOR 閉形式も proved 昇格。RHO-TRANSFER の残る証明負担を (i) ANCHOR-SWAP（χ(κ₁κ₂)=−1 含む）(ii) UNIF-HALFBIT tangent C=0 半ビット（K3182 経由の昇格ルートあり）(iii) 導出本体の書き下ろし、に縮小"
  - type: related
    target: K3182
    note: "UNIF-HALFBIT tangent C=0 の proved 昇格ルート（z̃(u0)=±A/γ_{c₀}）は ZPCI-UNIF の終結式恒等式から。T1c 側とは独立な RHO-TRANSFER のもう一方の原料"
artifacts:
  - path: research/experiments/oddq-t1c-proof-1130z-20261224/notes/notes-1130z.md
    role: proof
    note: "§3 に完全な証明（8ステップ・全原料 proved 引用付き）。§1 Lemma Z + 行不変量 T0、§2 模型規約の厳密ディスク恒等式（K3174 PN の横断検査）、§4 系、§5 1100z 残課題訂正表"
  - path: research/experiments/oddq-t1c-proof-1130z-20261224/scripts/verify_disc_exact.py
    role: verifier
    note: "模型規約での値レベル全軌道検査（asym+twin、スプレッド2軌道のみスキップ）: exact恒等式・T0・zero-set・χレベル・κ_q=−2/Dg2²閉形式・χ(Dg2²)=−1、q=5..23 全 0 失敗（3276 (軌道,類) 検査）"
  - path: research/experiments/oddq-t1c-proof-1130z-20261224/outputs/disc_exact.json
    role: data
    note: "7素数の検証カウンタ全結果（ALL PASS）"
  - path: research/experiments/oddq-t1c-proof-1130z-20261224/outputs/at_repro_q23.json
    role: data
    note: "1100z キット（vendored probe_t3proof.py）の q=23 単独再実行。出版済み anchor_transfer.json q=23 エントリと byte-exact・C1..C8 全 0 失敗。1100z キットの新規 checkout からの再現性証明書"
  - path: research/experiments/oddq-anchor-transfer-1100z-20261224/scripts/verify_anchor_transfer.py
    role: verifier
    note: "C3 が T1c を sec 型全 (a,P) で検証（q=5..23、0 失敗）。証明は本項目、検証はこちら"
scope: 全奇素数 q、asym 行（非スプレッド線）。証明に使う原料は全て全称 proved。T1c 自体の数値検証は C3 で q=5..23。twin 行への拡張は次回検証候補（原料は非スプレッド線に一様）。
date: 2026-12-24
---

# T1c 転移定理（proved）

## 定理

任意の奇素数 q、asym 行 a、ペア P ≠ τ_{ρa}（同値: sP ≠ τ_a）に対し:

1. ペア P は行 ρa で sec 型（ちょうど1つの割線類を持つ）、
2. **c_P(ρa) ≡ ext_{sP}(a) + h (mod ncls)**（ncls = q+1）。

c_P(ρa) は行 ρa のペア P の割線（E-）類、ext_{sP}(a) は行 a の
ペア sP の外隙類。**行 a のチャートでペア sP が外隙に入る類に
半周期シフト h を施すだけで、ρ 行でのペア P の割線類が決まる。**

## 証明（全原料 published & proved、導出は初等）

記号: ペア sP の2類 {e, d−e}、e := ext_{sP}(a)。pair(e) = sP。

- (i) (−1)^h = −χ(−1)（K3177: h 奇 ⟺ q≡1 mod 4、Euler の判別式）。
- (ii) t_P(c+h) = −t_P(c)（NEG-class、K3177）。
- (iii) t_{ρa} = −t_a（NEG-row、K3177）。
- (iv) PN（K3174）: Δ_c(ℓ) = γ_q·η^c·(t(ℓ)−t_P(c))、両辺の零は
  ちょうど接線類。非接線類で χ(Δ_c) = χ(γ_q)(−1)^c·χ(t(ℓ)−t_P(c))、
  χ(γ_q) = −χ(−2)。割線 ⟺ χ(Δ)=+1、外隙 ⟺ χ(Δ)=−1。
- (v) e の外隙性から t_a−t_P(e) ≠ 0 かつ
  χ(t_a−t_P(e)) = −χ(γ_q)(−1)^e。
- (vi) t_{ρa}−t_P(e+h) = −(t_a−t_P(e)) ≠ 0 ((ii)(iii)) より e+h は
  ρa の非接線類で、(iv)+(v) の代入で
  χ(Δ_{e+h}(ρa)) = −χ(−1)(−1)^h = +1 ((i))。**e+h は割線類**。
- (vii) pair(e+h) = s(pair(e)) = P（NEG-pair、well-defined は
  2h ≡ 0 mod ncls、K3177）。
- (viii) 相手類 d−(e+h): t_P(d−e−h) = t_P(e+h)（MU、K3099）で
  t 値差は (vi) と同一、χ(Δ_{d−e−h}(ρa)) = −χ(−1)(−1)^{d−h}。
  d 奇（K3177）と (i) の場合分けで両 q≡1,3 mod 4 とも χ = −1。
  **相手類は外隙**。

(vi)–(viii) で主張の両辺が確定。∎

## 系

1. **sec 型閉包**: (a, sP) sec 型 ⟹ (ρa, P) sec 型。
2. **EPS-XOR 閉形式（proved 昇格）**:
   ξ(P) = [(P+h) mod ncls < (d−P−h) mod ncls]
   （1100z notes §6.1 の導出の唯一の仮説が T1c だったため）。
3. **RHO-TRANSFER の原料縮小**（K3181 更新）: 残る未証明は
   ANCHOR-SWAP・UNIF-HALFBIT tangent C=0・導出本体の書き下ろし。

## 検証（証明の代替ではない）

- C3（1100z キット verify_anchor_transfer.py）: sec 型全 (a,P)、
  q=5..23 で 0 失敗。
- 本キット verify_disc_exact.py: 証明の原料 (iv) を模型規約で
  値レベル・全軌道（asym+twin）で 0 失敗、q=5..23。

## 限界・次回

- 検証スコープは asym 行（C3 と同じ）。原料は非スプレッド線に
  一様なので、sec 型関係を持つ twin 行にも形式的に適用できる
  （検証が先決）。
- RHO-TRANSFER の完全証明には ANCHOR-SWAP の証明と
  UNIF-HALFBIT tangent C=0 の昇格（K3182 ルート）が残る。
