---
id: K3222
title: "CRT 積符号補題 (proved): E_m × E_n (m,n 奇数・gcd(m,n)=1) は長さ mn の cyclic 符号で定義集合 S = {0} ∪ {t ∈ Z_mn : t mod m ≠ 0 かつ t mod n ≠ 0} (dim = m+n−2・生成多項式次数 1+(m−1)(n−1))。双対は {v : 全 row 和等しい かつ 全 column 和等しい} (dim (m−1)(n−1)+1)。q=89 の K_atom = E_5×E_3 = Melas 偶重量符号 {0}∪C1∪C7 (K3219+K3220) の一致は (m,n)=(5,3) の特殊ケースとして再証明: S = {0,1,2,4,7,8,11,13,14}。「なぜ q=89 は Melas 偶重量符号か」への構造的回答 (グリッド積 ⟹ CRT ⟹ 軸の補集合 ⟹ (5,3) では Melas-even が強制)"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, crt, melas-code, dual-code, isomorphism, q89
aliases: [CRT product lemma, E_m x E_n cyclic, defining set complement of axes, why Melas at q89, product code dual characterization]
relations:
  - type: extends
    target: K3220
    note: "q=89 の CRT 統一 (グリッド積符号 = Melas 偶重量符号) を任意の奇数 coprime (m,n) に一般化。(5,3) で S = {0}∪C1∪C7 となり K3220 の同型を抽象的に再証明"
  - type: related
    target: K3221
    note: "cyclic 同値の 2 つの機構の一般補題どうし: 直和 (E_n)^k → gen x^k+1 (K3221) と 積 E_m×E_n → 定義集合 = 軸の補集合 ∪ {0} (本項)。31 例外の cyclic 統一のうち非自明な 2 機構の理論化"
  - type: related
    target: K3219
    note: "2330z グリッド積符号 E_5×E_3 の cyclic 側の一般理論。グリッド構造が判明すれば cyclic 符号としての正体 (定義集合) は機械的に決まる"
artifacts:
  - path: research/experiments/oddq-product-cyclic-lemma-2245z-20261224/scripts/product_cyclic_lemma.py
    role: verifier
    note: "積符号の第一原理構成 → CRT relabel → shift 不変性 → S の計数・cyclotomic 閉性 → 双対の独立 RREF 実装と特徴づけ検査 → (5,3) の零点集合を GF(16) 全語評価で {0}∪C1∪C7 と確認"
  - path: research/experiments/oddq-product-cyclic-lemma-2245z-20261224/outputs/product_cyclic_lemma.json
    role: data
    note: "(5,3), (7,3), (7,5) の検証結果"
  - path: research/experiments/oddq-product-cyclic-lemma-2245z-20261224/README.md
    role: log
    note: "証明骨子・検証表・q=89 への適用"
date: 2026-12-24
---

# CRT 積符号補題

## 主張 (proved・全称)

**m, n を奇数・gcd(m,n)=1・N=mn とする。グリッド積符号
C = {x_{(i,j)} = a_i ⊕ b_j : a ∈ E_m, b ∈ E_n} ⊂ GF(2)^{Z_m×Z_n}
(E_k = 長さ k の偶重量符号) は、CRT relabel t = n·n̄·i + m·m̄·j
(n̄ = n⁻¹ mod m・m̄ = m⁻¹ mod n) で長さ N の cyclic 符号になり、
その定義集合は
S = {0} ∪ {t ∈ Z_N : t mod m ≠ 0 かつ t mod n ≠ 0}
である (dim C = m+n−2・|S| = 1+(m−1)(n−1)・生成多項式次数 |S|)。**

双対は C^⊥ = {v : 全 row 和が等しい かつ 全 column 和が等しい}
(row = CRT 剰余類 mod m・column = 剰余類 n)、dim = (m−1)(n−1)+1 = |S|。

## 証明

1. **単射性・次元**: (a,b) と (a',b') が同じ語を出す ⟺ a+a' = c·1_m
   かつ b+b' = c·1_n。c=1 なら a+a' は重量 m (奇) で E_m に非所属 —
   矛盾。よって c=0・写像は単射・dim C = (m−1)+(n−1) = m+n−2。
2. **cyclic 性**: CRT でシフト t ↦ t+1 は対角 (i,j) ↦ (i+1, j+1)。
   x_{(i,j)} = a_i⊕b_j の対角シフト像は a_{i−1}⊕b_{j−1} ∈ C。
3. **S での消滅**: α を 1 の原始 N 乗根 (GF(2^L)・L = ord_N(2))・
   ζ̃ = α^{n·n̄} (位数 m)・η̃ = α^{m·m̄} (位数 n)。語 x の t-文字
   評価は
   Σ_{i,j} (a_i+b_j) ζ̃^{ti} η̃^{tj}
   = A(t)·(Σ_{j∈Z_n} η̃^{tj}) + B(t)·(Σ_{i∈Z_m} ζ̃^{ti})。
   t ∈ S\{0} では t mod m ≠ 0 → ζ̃^t ≠ 1 → 幾何級数 Σ_i ζ̃^{ti} = 0
   (同様に Σ_j η̃^{tj} = 0)。t = 0 では総重量
   = n·Σa_i + m·Σb_j = Σa + Σb = 0 (m,n 奇・a,b 偶重量)。
   よって C ⊆ C(S)。
4. **締め**: S は 2-cyclotomic 閉 (2t mod m ≠ 0 ⟺ t mod m ≠ 0・
   m,n 奇)。C(S) は定義集合 S の cyclic 符号・dim C(S) = N−|S| =
   mn − 1 − (m−1)(n−1) = m+n−2 = dim C。C ⊆ C(S) と次元一致で
   C = C(S)。∎
5. **双対**: v ∈ C^⊥ ⟺ Σ_{i,j} v_{ij}(a_i+b_j) = 0 ∀(a,b) ∈ E_m×E_n
   ⟺ row 和ベクトル r ∈ (E_m)^⊥ = rep_m (定数) かつ column 和
   ベクトル c ∈ rep_n。(E_m)^⊥ = rep_m は e_i+e_j との直交性から。
   次元: 制約 (m−1)+(n−1) 個は独立 (係数比較) → dim = mn−m−n+2
   …は C の次元と一致する双対側は N−(m+n−2) = (m−1)(n−1)+1 ✓。

## q=89 への適用 (K3219・K3220 の抽象的再証明)

(m,n) = (5,3): S = {0} ∪ {t ∈ Z_15 : t mod 5 ≠ 0, t mod 3 ≠ 0}
= {0,1,2,4,7,8,11,13,14} = {0}∪C1∪C7 — K3220 の Melas 偶重量符号
Y の定義集合そのもの。よって **q=89 の K_atom がグリッド積符号
E_5×E_3 ならば、cyclic 符号としての正体が Melas 偶重量符号である
ことは一般補題から強制される** (2330z のグリッド発見と 2215z の
cyclic 同定を理論的に接続)。

## 検証 (computed・有限)

(5,3)・(7,3)・(7,5) で: 積符号の第一原理構成 → CRT 全単射 →
shift 不変 ✓ → |S| 計数・cyclotomic 閉性 ✓ → 双対の独立 RREF
実装が特徴づけを満たす (基底包含 + 次元一致) ✓ → (5,3) の零点集合
を GF(16) 全語評価で {0,1,2,4,7,8,11,13,14} と直接確認 ✓。

## エピステミック状態

補題と双対特徴づけは全称証明 (上の構成的 argument・文字和計算は
有限次元の厳密計算)。検証は構成側の有限確認。全称主張は補題の
量化範囲 (m,n 奇数・gcd=1) に限る。
