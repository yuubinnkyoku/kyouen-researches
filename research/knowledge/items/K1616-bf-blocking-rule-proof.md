---
id: K1616
title: "定理 B_f: 円筒ブロック規則の全称証明 (補題 FIL/FIL0/FIL2 — f 乗像の単数濾過構造)。blocked(c,p) は 6 場合の閉形式 (λ_p = 1+v_p(f)・λ₂ = 2+v₂(f)): p=2/e=1 は真・p=2/e≥2 は f 偶: σ=ε₂ ∧ e≤min(a,max(j₂,λ₂)) / f 奇: j₂≥1 ∧ σ=ε₂ ∧ e≤j₂・奇 p/j≥1: σ=ε_p ∧ e≤min(a,max(j_p,λ_p))・奇 p/j=0 は (p−1)|f なら σ=+1 ∧ e≤min(a,λ_p)、(p−1)∤f なら偽。Teichmuller 分解 + p進 log/exp により pin 両立 f 乗像は**ちょうど** 1+p^{min(a,max(j,λ_p))}Z/p^a (奇 p・j≥1) と完全決定され、w102–w117 の block/slack/other/2-slack 規則はすべてこの系。**ブロック深さ D_p (補題 BD・K1614)・奇 slack 深さ v_p(f)+1・2-slack 深さ v₂(f)+2 の 3 深さ現象が単一原理 (f 乗写像が単数濾過 1+p^sZ を 1+p^{s+v_p(f)}Z へ、p=2 は s≥2 で 1+2^{s+v₂(f)}Z へ写す) のインスタンスであることが証明レベルで確定**。K1614/K1615 のスコープギャップ「B_f 拡張規則の独立筆算証明は未実施」を解消 (w117 §8 が再記録した直後に完了)"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, number-theory, verification, combinatorial-patterns]
aliases: [w118, bf-blocking-rule, lemma-fil, unified-depth-principle]
relations:
  - type: proves
    target: K1587
    note: "K1587 の (iv) 2-primary・(v) 奇 slack 深さ v_p(f)+1、および K1614 補題 BD のブロック深さ D_p = v_p(f/(p−1))+1 が、補題 FIL0/FIL2/FIL から系として導かれる (D_p = λ_p: (p−1)|f なら v_p(f/(p−1)) = v_p(f))。K1587 の分類自体は不変 (本項はその機構の証明)。"
  - type: generalizes
    target: K1614
    note: "K1614 補題 BD (D_p = v_p(f/(p−1))+1) は λ_p = 1+v_p(f) として補題 FIL0 から系として導かれる ((p−1)|f なら v_p(f/(p−1)) = v_p(f))。K1614 scope の「B_f 拡張規則の独立筆算証明は未実施 (機械全列挙 111,418 照合・7 回目の回帰一致に基づく)」を解消。w116 エンジンの strictlyBlocked (block 枝 pinned: σ=ε_p ∧ e≤max(j_p,D_p)・unpinned: σ=+1 ∧ e≤D_p・slack 枝・p=2 枝) が定理 B_f の場合 (2)-(6) の系であることを筆算で確認 (§6)。"
  - type: related
    target: K1615
    note: "w117 §8 が「B_f 拡張規則の独立筆算証明は未実施 (機械全列挙一致のみ)」と再記録した直後に本証明が完了し、w117 の 8 回目の機械回帰 (111,418 ペア) に証明レベルの裏付けを与える。本項の corpus 検証は 9 回目の独立回帰 (f=2..40 の各 f)。"
  - type: extends
    target: K1581
    note: "K1581 の LDC (killer ∨ collision ⟺ dead) が参照するブロック述語 B_f の閉形式が全称証明された (LDC 自体は K1581 のまま・本項は再証明しない)。"
artifacts:
  - path: research/experiments/w118-bf-blocking-rule-proof-20261203/proof.md
    role: proof
    note: "§0 主定理 (6 場合表)・§1 骨架 (blocked ⟺ S ⊆ {τ}・S の完全描写に帰着)・§2 補題 FIL (奇 p・pin あり: Teichmuller + log/exp で S = 1+p^{min(a,max(j,λ_p))}Z/p^a)・§3 補題 FIL0 (pin なし: (p−1)|f で S = 1+p^{min(a,λ_p)}Z/p^a = 補題 BD の強化形・(p−1)∤f で S は 1 と mod p で異なる元を含む)・§4 補題 FIL2 (p=2: {±1}×(1+4Z) 分解)・§5 導出・§6 エンジン規則との一致 (block/slack/other/2-slack の翻訳)・§7 機械検証・§8 意義と限界。"
  - path: research/experiments/w118-bf-blocking-rule-proof-20261203/bf.js
    role: verifier
    note: "独立検証器。corpus 機械 (splitD/nsDK/pattern/pinState/cylinders) は w116.js (sha 254574bf) から verbatim・ruleBlocked は定理から直接の新規実装・brute は全単位元直接列挙 (エンジンの subgroup 計算と独立)。4 部構成: fil/grid/deep/corpus。"
  - path: research/experiments/w118-bf-blocking-rule-proof-20261203/outputs/bf-fil.txt
    role: output
  - path: research/experiments/w118-bf-blocking-rule-proof-20261203/outputs/bf-grid.txt
    role: output
  - path: research/experiments/w118-bf-blocking-rule-proof-20261203/outputs/bf-deep.txt
    role: output
  - path: research/experiments/w118-bf-blocking-rule-proof-20261203/outputs/bf-corpus.txt
    role: output
  - path: research/log/2026-12-03-w118-bf-blocking-rule-proof.md
    role: log
scope: "円筒ブロック述語 B_f (blocked(c,p): pin 両立 f 乗剰余がすべて τ = ε_pσ (mod p^e) に一致すること) の全称証明 (全 f ≥ 1・全素数 p・全 a, j, e・全 σ, ε)。標準的事実 (Teichmuller 分解・p進 log/exp 同型) を引用し、そこから像の完全描写 (補題 FIL/FIL0/FIL2) と 6 場合の閉形式を導く。機械検証は f ≤ 48 (grid)・f ≤ 40 × k ≤ 57 実現 corpus (corpus)・p^a ≤ 20000 完全列挙 (FIL)・3^10/2^14 級の的形検査 (deep)。LDC_f・flag・構成的生存・witness 帰属・k ≥ 58・f > 48 は範囲外。"
evidence: "(1) **証明** (proof.md): blocked(c,p) ⟺ S(p,a,f,j) ⊆ {τ} に帰着し、S を Teichmuller 分解 (x = ω⟨x⟩) + p進 log (log x^f = f·log x) で完全決定。奇 p・j ≥ 1: x^f ≡ 1 (mod p^j) ⟹ ω^f = 1 (Teichmuller 根の mod p 分離) ⟹ S = 1+p^{min(a,max(1+v_p(f),j))}Z/p^a。j = 0: S = μ_{(p−1)/gcd(f,p−1)}·(1+p^{min(a,1+v_p(f))}Z)。(p−1)|f で S = 1+p^{min(a,λ_p)}Z (補題 BD の強化: image_f(p^e) = {1} ⟺ (p−1)|f ∧ e ≤ λ_p)。(p−1)∤f で S は 1 と ω^f ≢ 1 (mod p) を含み blocked 偽。p=2: {±1}×(1+4Z) 分解で f 偶は S = 1+2^{min(a,max(j,2+v₂(f)))}Z、f 奇は j ≤ 1 で全単数元 (f 乗全単射)・j ≥ 2 で S = 1+2^{min(a,j)}Z。鋭健性: 境界 e = max(j,λ)+1 で 1 と 1+p^s が mod p^{s+1} で分離。(2) **FIL 完全列挙** (6,516 照合・不一致 0): 集合等式を f=1..36・15 素数・a ≤ min(6, log_p 20000)・j=0..a で**集合として**直接比較 (blocked 述語より強い)。(3) **grid** (97,728 照合・不一致 0): f=1..48・p ≤ 47・a ≤ 6・全 (j,ε,σ,e) を rule vs 全単位元直接列挙 brute で照合。系列未着手の f = 21..40 を含む全 f を事前検証。(4) **deep** (8,448 照合・不一致 0): (9,3,9)・(18,3,9)・(27,3,10)・(36,3,9)・(25,5,7)・(20,5,7)・(16,2,12)・(24,2,12)・(32,2,14)・(49,7,5)・(22,11,4)・(26,13,4) 等 26 地点・全 (j,ε,σ,e)。(5) **corpus** (4,345,302 照合・不一致 0): k=4..57・両側・実現パターン 6,917 (公表値と一致)・pin-state-null 0・全円筒 × 全 p | m を f=2..40 の各 f で照合・ペア数 111,418 は全 f で不変 (w102–w117 公表 B_f ペア数と一致)。"
---

## 定理

f ≥ 1・素数 p・p^a ∥ M・円筒 (m, σ) (e = v_p(m) ≥ 1)・pin 状態 (j_p, ε_p)
(ε_p := +1 if j_p = 0) に対し、λ_p := 1 + v_p(f) (奇 p)・λ₂ := 2 + v₂(f) とおくと:

**blocked(c, p) ⟺**

| 場合 | 条件 |
|---|---|
| p = 2, e = 1 | 真 |
| p = 2, e ≥ 2, f 偶 | σ = ε₂ ∧ e ≤ min(a, max(j₂, λ₂)) |
| p = 2, e ≥ 2, f 奇 | j₂ ≥ 1 ∧ σ = ε₂ ∧ e ≤ j₂ |
| 奇 p, j_p ≥ 1 | σ = ε_p ∧ e ≤ min(a, max(j_p, λ_p)) |
| 奇 p, j_p = 0, (p−1) \| f | σ = +1 ∧ e ≤ min(a, λ_p) |
| 奇 p, j_p = 0, (p−1) ∤ f | 偽 |

- **補題 FIL** (証明の中核): pin 両立 f 乗像は
  S = {x^f : x^f ≡ 1 (mod p^{j})} = **1 + p^{min(a, max(j, λ_p))}Z/p^a**
  (奇 p・j ≥ 1) と**ちょうど**等しい (Teichmuller 分解 + p進 log/exp)。
- **統一**: D_p (ブロック深さ) = v_p(f)+1 (slack 深さ) = λ_p (奇 p)、
  2-slack 深さ v₂(f)+2 = λ₂。3 つの深さ現象は単一原理
  (f 乗写像の単数濾過上の像) のインスタンス。
- **系**: w102–w117 の全エンジン規則 (strictlyBlocked) は本定理の系。
  f ≤ 40 の全 f について corpus 検証済み (f-series の次回以降の実行は
  B_f に関して再検証不要)。

**回帰**: corpus ペア数 111,418 (全 f で不変・公表値と一致)・
実現パターン 6,917・pin-state-null 0。
