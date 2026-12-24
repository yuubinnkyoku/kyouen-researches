---
id: K3186
title: "TAN-C1 (proved): C=0行の第2接線類 c₁ = cls(Y₂) における UNIF-HALFBIT 組み立て — 接線類は2個 (K3171 P5b)、c₁ 接線点 x₁ = −(λ/2)u0+v2、厳密等式 y₁ = −A/α（直接証明: Q(t̂,1) = −(λ²Nu−4Nv)/4 と双線形性のみ、P3 退化極限不要）、δ_{a,c₁} = χ(−1)χ(kdet(Y₁,g_{c₁}))（生存錨 Y₁・消滅錨 Y₂、後者の消滅は cls(Y₂)=c₁ の別証明）、モデル橋も proved（保存代表 = GF(q) 倍、z_stored = a²y₁）、K3182 正規形 z̃ = −A/C_{c₁}。K3185 の「接線類は c₀」記述を訂正し UNIF-HALFBIT を全類で完全 proved 化。検証 q=5..29 全 C=0 行 13 本 U0〜U9 ALL PASS"
kind: proposition
status: proved
topics: oddq, cprime, quadratic-character, half-bit, tangent, anchor, chart
aliases: [TAN-C1, tangent C=0 second class, C=0行第2接線類]
relations:
  - type: completes
    target: K3185
    note: "K3185 TAN-C0 は c₀ = cls(Nu) 側のみを証明。K3171 P5b により C=0 行の接線類は2個 {cls(Y₁), cls(Y₂)} で、第2類 c₁ 側の錨公式への組み立てとモデル橋は本項目で初めて閉じた。K3185 定理の「接線類は c₀」は部分特徴づけ（訂正記録: 実験ノート §3。c₀ 側の証明・検証はそのまま有効）"
  - type: derived_from
    target: K3171
    note: "P5b（接線類対 {cls(Nu), cls(λ²Nu−4Nv)}、proved）と P2（α_c = 0 ⟺ c = cls(Nu)）。c₁ の代数値は P6 の退化公式（α_i ≠ 0 側、W = 2A·Nu で −A/α に特殊化）と値一致するが、本項目の直接証明は Vieta/Pluecker/pencil を経由しない"
  - type: closes_task
    target: K3181
    note: "UNIF-HALFBIT の tangent C=0 ケースは両接線類で proved 化（c₀ = K3185、c₁ = 本項目）。全類（secant/tangent × C≠0/C=0 × 両接線類）で記録上も完全 proved。RHO-TRANSFER の未証明原料は ANCHOR-SWAP とチャート rank-1 恒等式のみのまま"
  - type: related
    target: K3182
    note: "c₁ での K3182 正規形 z̃ = y₁/t̂² = −A/C_{c₁}（κ = C_{c₁}、case 1 tangent）を値レベルで確認（U6）。c₀ 側（z̃(u0) = A/γ_{c₀}、κ = C_{c₀}）と対称で、両接線類とも case 1"
  - type: related
    target: K3176
    note: "secant C=0 の δ = χ(−A/α_c)（系C0）と対称の tangent 第2類版が y₁ = −A/α。C=0 行の半ビットは両接線類ともデッキ係数だけの有理計算で出る"
artifacts:
  - path: research/experiments/oddq-tanc1-1400z-20261224/notes/notes-1400z.md
    role: proof
    note: "§0 背景（ギャップ特定）・§1 定理・§2 証明（直接証明・モデル橋 proved 化）・§3 K3185 訂正・§4 検証表・§5 接続"
  - path: research/experiments/oddq-tanc1-1400z-20261224/scripts/verify_tan_c1.py
    role: verifier
    note: "U0〜U9 検査（行データ・接線類2個と接線ペア構造・c₁ チャート・接線点・厳密等式・P6 交叉・K3182 正規形・錨構造・UNIF 両類・モデル橋）、q=5..29 全 C=0 行 13 本"
  - path: research/experiments/oddq-tanc1-1400z-20261224/outputs/verify_tan_c1.json
    role: data
    note: "q ∈ {5,7,11,13,17,19,23,29} の全検査結果（ALL PASS・U4 exact 13/13）"
date: 2026-12-24
---

# TAN-C1: C=0 行の第2接線類における UNIF-HALFBIT（proved）

## 定理

C = 0（kdet(Nu,n) = 0、1100z 規約 A = −kdet(Nu,Nv)）の asym rep 行 a
（n = λNu、λ ∈ GF(q)*）に対し:

1. 接線類はちょうど2個: c₀ = cls(Nu) = cls(Y₁)（接線点 u0、K3185）と
   c₁ = cls(λ²Nu−4Nv) = cls(Y₂)（K3171 P5b）。c₁ の接線点は
   x₁ = t̂u0+v2、t̂ = −λ/2。
2. c₁ チャート: α := kdet(Nu,g_{c₁}) ≠ 0、B_{c₁} = λα、
   C_{c₁} = λ²α/4、F_{c₁} = α(a−t̂b)²（判別式 0）。
3. **厳密等式**（± なし）: y₁ := N(x₁)/g_{c₁} = −A/α。
4. δ_{a,c₁} = χ(y₁) = χ(−1)·χ(kdet(Y₁,g_{c₁}))
   （生存錨 Y₁ = A·Nu、消滅錨 Y₂ = A(λ²Nu−4Nv)）。
5. K3182 正規形: z̃ = y₁/t̂² = −A/C_{c₁}（κ = C_{c₁}）。

## 証明の骨子

- (2) 接線性 ⟺ F_{c₁} の判別式 0。B_{c₁} = λα（GF(q) 双線形性）、
  α ≠ 0（α = 0 ⟺ c₁ = cls(Nu) = c₀、K3171 P2）。
- (3) Q(t̂,1) = −(λ²Nu−4Nv)/4（t̂ = −λ/2 を代入）と
  N(x₁) = y₁g_{c₁} から λ²Nu−4Nv = −4y₁g_{c₁}。Nv をデッキ係数の
  定義に代入し kdet(x,x) = 0 を使うと
  A = −kdet(Nu,(λ²Nu+4y₁g_{c₁})/4) = −y₁α。
  Vieta/Pluecker/pencil 不要（K3171 P6 の退化公式と値一致）。
- (4) kdet(Y₂,g_{c₁}) = A(λ²α−4·λ²α/4) = 0（cls(Y₂) = c₁ の別証明）、
  kdet(Y₁,g_{c₁}) = Aα ≠ 0。χ(y₁) = χ(−A/α) = χ(−1)χ(A)χ(α)。
- モデル橋（c₁、proved）: 線の張り空間内の類 c₁ 軌跡は重根により
  一意の 1 次元部分空間 span(x₁)。保存代表は p = a·x₁
  （a ∈ GF(q)*）で z_stored = a²y₁、χ 不変。μ² 実証的前提不要
  （K3185 の c₀ 橋と同型）。

## 意義

- UNIF-HALFBIT が全類で（記録上も）完全 proved: K3185 は c₀ のみで、
  c₁ 側は K3185 にも 1100z §1 VIETA 鎖（C≠0 錨 Z₁,Z₂ を使用）にも
  含まれていないギャップだった。
- K3185 の定理記述「接線類は c₀」を訂正（接線類は2個、K3171 P5b）。
- C=0 行の半ビットは両接線類ともデッキ係数の有理計算
  （c₀: y₀ = A/γ_{c₀}、c₁: y₁ = −A/α）で出る。
- RHO-TRANSFER の未証明原料は ANCHOR-SWAP とチャート rank-1 恒等式
  のみ（K3185 §4 と同一の結論、影響なし）。

## 検証

verify_tan_c1.py: q ∈ {5,7,11,13,17,19,23,29}、C=0 行 13 本
（K3185 と同じ行セット）、U0〜U9 ALL PASS、厳密等式 U4 は値レベル
13/13。検証は独立実装による照合であり証明の一部ではない。
