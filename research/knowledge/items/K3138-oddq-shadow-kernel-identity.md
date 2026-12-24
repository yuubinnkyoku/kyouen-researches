---
id: K3138
title: "Theorem SR(shadow-kernel identity、全称): C'_even の mod-4 影系(K3114 Theorem M4-L)の可解性は、偶数 |S| に対し 1_S ∈ ker₂ B(E) と正確に同値。ここで B(E) は E(偶数ケースの ±1 係数行列、K3133)の augmented difference GF(2) 行列 B = [全 1 行; 行 j の −1 インジケータ a_j と a_1 の差分行]。証明: 影系の同側方程式はロック u_{i2_P} = u_{i_P} ⊕ [u_P = −1] そのものなので未知数を ũ_P = u_{i_P} に簡約でき、SS 行も接線主方程式も E[j][P] = δ·w の分解([E=−1] = [δ=−1]⊕[w=−1])で全て同一の方程式 Σ_{P∈S} ũ_P = m ⊕ (a_j·1_S) に帰着、ゆえに可解 ⟺ a_j·1_S が行 j に依らず一定 ⟺ B·1_S = 0。併せて初等補題(SNF 経由、全称): 任意の h×h ±1 行列 M で v₂(det M) ≥ (h−1) + dim ker₂ B(M)"
kind: theorem
status: proved
topics: [geometry, algebra, proof]
aliases:
- Theorem SR (shadow-kernel identity, universal): for even |S| = 2m >= 2, the M4-L mod-4 shadow system of K3114 (GF(2), h+|S| equations, 2|S| unknowns u_i on classes of S) is solvable if and only if 1_S lies in the right kernel of B(E) = [ones-row; a_j + a_1 for j = 2..h], where a_j[P] = [E[j][P] = -1]. Proof: the same-side equations of tangent rows are exactly the locks u_{i2_P} = u_{i_P} XOR [u_P = -1] (u_P := Delta_a Delta_b), so unknowns reduce to utilde_P = u_{i_P}; both SS rows and tangent main equations reduce to the single equation sum_{P in S} utilde_P = m XOR (a_j . 1_S); solvable iff a_j . 1_S is constant over rows iff B . 1_S = 0 (|S| even makes the ones-row automatic). Corollary: shadow-solvable even S are exactly the supports of nonzero vectors of ker B (kernel vectors are automatically even-weight), so their count is 2^(dim ker B) - 1
- Lemma SNF (elementary, universal): for any h x h +-1 matrix M, v2(det M) >= (h-1) + dim ker2 B(M), where B(M) = [ones; rows (m_i - m_1)/2 mod 2]. Proof: det M = 2^(h-1) det M' with M' = [m_1; (m_i - m_1)/2] integer, M' mod 2 = B; Smith normal form diag(s_i) of M' has rank2(B) = #{i : s_i odd}, so v2(det M') = sum v2(s_i) >= #{i : s_i even} = dim ker2 B
- computed (q <= 37): dim ker2 B(E_q) = 0 for all q in {3,...,37} except q = 11 and q = 17 where it is 2; the nonzero kernel supports are exactly the 6 K3114 exception subsets (q=11: [0,1,6,7], [0,2,6,8], [1,2,7,8]; q=17: [0,1,2,5,6,14], [0,1,3,4,6,15], [2,3,4,5,14,15]; the third is the XOR of the two basis supports); v2(det E) = h-1+dim ker B holds with EQUALITY at every q <= 37 (the SNF bound is saturated by E), so shadow exceptions exist only at primes where v2(det E_q) > h-1
- K1 exhaustive verification: for every even S (52,068 subsets, the same census as K3114) at q in {3,...,31}, the shadow system was built directly from the model data and solved over GF(2); solvability agreed with 1_S in ker B with ZERO violations; q=37 kernel computed (dim 0), exhaustive K1 skipped (2^19)
- practical corollary: for a new prime q, one GF(2) rank computation on B(E_q) closes the entire mod-4 shadow analysis: dim ker B(E_q) = 0 implies every even S is killed by the shadow (no enumeration needed); for q <= 37 this applies to all q except 11, 17
evidence: 証明はキット notes/cprime-rank-proof.md §8(SR は K3114 M4-L の方程式と K3133 の E 構造のみから導出、SNF 補題は初等)。数値検証は cprime_shadow_kernel.py(K1 全数・違反 0、K2 カーネル、K3 v₂ 等号)、outputs/shadow_kernel_small.json(q=3..19)+ shadow_kernel_23.json(q=23,29,31)+ shadow_kernel_q37.json(K2/K3)。E のデータは cprime_data.py 抽出(q ≤ 37)。
relations:
- type: explains
  target: K3114
  note: "K3114 の影例外 6 個(q=11,17 で各 3)は ker B の非零ベクトルのサポートと正確に一致。個数 3 = 2²−1(2 次元カーネル)で説明される。影は「E の mod-2 像」(K3133)ではなく「E の augmented difference 行列のカーネル」で決まる"
- type: supports
  target: K3134
  note: "v₂(det E) = h−1+dim ker B が q ≤ 37 全てで等号。影例外の発生は v₂(det E_q) > h−1 と同値に読める"
- type: related
  target: K3133
  note: "SR の証明は Theorem ER の E 構造(E[j][P] = δ·w、w = 1/u_P)をそのまま使う"
---

## 主張

1. **Theorem SR(status: proved、全称)**: 偶数 |S| = 2m ≥ 2 に対し、
   K3114 の M4-L 影系は可解 ⟺ 1_S ∈ ker₂ B(E)。
2. **Lemma SNF(status: proved、全称・初等)**: 任意の h×h ±1 行列 M で
   v₂(det M) ≥ (h−1) + dim ker₂ B(M)。
3. **計算事実(status: computed、q ≤ 37)**: dim ker₂ B(E_q) は
   q=11,17 でのみ 2、他は 0。影可解 S は例外 6 個と完全一致。
   v₂(det E) = h−1+dim ker B は全 q ≤ 37 で等号。

## 意義

- K3114 の例外 6 個が E の mod-2 カーネル構造で**完全に説明**された。
  「なぜ q=11,17 で各 3 個か」= 2 次元カーネルの非零ベクトルは
  2²−1 = 3 本。
- 影解析が新しい q で GF(2) ランク計算 1 回で終わる。
  dim ker B(E_q) = 0 ⟹ その q の全偶数 S が影で一括 kill。
- 影(K3114)とランク法(K3133/K3134)の正確な関係:
  両者は B のカーネル(= v₂ の超過)でのみ振る舞いが分かれ、
  ランク法が例外なく上回る。

## 根拠

- 証明: キット notes/cprime-rank-proof.md §8。SR は K3114 M4-L
  (proved)と K3133 ER(proved)からのみ導出。SNF 補題は
  Smith 標準形による初等証明。
- 数値検証: cprime_shadow_kernel.py。K1: q ≤ 31 の全偶数 S
  52,068 個で影系を直接構築し GF(2) で解いて ⟺ を確認、違反 0。
  K2/K3: q ≤ 37。

## 限界・今後

- 「なぜ q=11,17 でのみ dim ker B = 2 か」は open(次元公式や
  模型の幾何による説明が望ましい)。
- q=41 以降は E_q の構築(数分)後に K2 のランク計算のみで
  影解析が閉じる。
