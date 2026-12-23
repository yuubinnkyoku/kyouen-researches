# Claim: C'(z-kill) 奇数サイズ全称証明・単一行 kill 完全特徴付け — 2210z 2026-12-23

Status: CLOSED (K3108 を追加して出版。キット:
research/experiments/oddq-zkill-oddcase-2210z-20261223/、
log: research/log/2026-12-23-oddq-zkill-oddcase-2210z.md)

高速レーン 2210z セッション。C'(z-kill) の最後の未解決ピースのうち
**奇数サイズの場合を全称的に閉じた**。

## 主張

1. **[PROVED] Theorem SK（単一行 kill の完全特徴付け）**:
   非対称行 j が混合集合 S を単独で kill する ⟺ |S| 奇数かつ
   τ_j ∉ S。行方程式のゼロ可能性は「割線ペアの寄与 {±2} と
   接線ペアの寄与 {−2,0,2} の和集合論」で完全に決まる。
2. **[PROVED] Theorem OK（奇数サイズ全称 kill）**:
   |S| 奇数・S ≠ 全ペアの任意の S は、任意の P* ∉ S に対して
   行 j* = τ^{−1}(P*) が単独で kill（kill 行は h − |S| 本）。
   **C' は |S| 奇数のすべての真の S で全称的に成立**。
   既存の有限 DFS 検証（K3078、q ≤ 31）の奇数部分の全称化。
3. **[PROVED] d 奇数の一行証明**:
   χ_{GF(q²)}(τ²) = τ^{q²−1} = −1（τ ∈ K⁻、τ^{q²} = −τ）と
   μ^{(q+1)/2} = (−1)^d より d は常に奇数。類対 {i, d−i} は
   Z_{q+1} を分割（ペア構造の整合性の証明）。
4. **[CORRECTION] K3078 の single/multi 帰属の訂正**:
   2015z/2115z の「単一行 kill 2^h − 2・multi は全ペアのみ」は
   vset 基準（τ_j ∉ S なる行の存在）の誤解釈で、偶数 |S| では
   kill を意味しない（偶数個の ±2 の和はゼロになり得る）。
   正しくは single = 2^{h−1} − [h 奇数]、multi = 偶数サイズ S +
   全ペア。killed_all = True の判定自体には影響しない（DFS 本体は
   正確で K3067 census 交差検証と一致）。
5. **[VERIFIED] C' の残課題の正確化（C'_even）**:
   C' は偶数サイズの S（真の S と全ペア）に帰着。偶数 S の kill は
   必然的に 2 行以上の組合せ。|S| = 2 の 2 行 kill は SS/ST/TS/TT
   の全ケースが出現（q = 7,11,13 全列挙、even_kill_analysis.py）。
   δ_{P,j} の行間相関が本質（GF(q) 文字では決まらない）。

## 証明の構成（既証明成分のみ）

- K3071 Lem 2.1（t_P 相異なる性）・Lem 2.2（接線 ⟺ t = t_P）・
  Cor 2.4（t 全単射）・Thm 2.3（profile 文字公式）
- K3077 Theorem S（分割均一性）・Theorem SZ（σ 二分法）
- K3052 Thm B（非対称 M-対 ↔ 接線ペア）
- 新規: d 奇数の一行証明、Lemma R（行形式）、Theorem SK/OK
  （§3-5 の組合せ論的議論）

## 検証

verify_odd_kill.py: K1-K6 を q ∈ {3,5,7,11,13,17,19,23,29,31} で
ALL PASS（約 2.5 分）。K4 は奇数機構の全組合せ検査（q=31 で
262144）、K5 は Theorem SK の総当たり照合（|S| ≤ 4 全 q・
q ≤ 13 全 S・シード付きサンプル）、K6 は single/multi 訂正
カウント（q ≤ 23 全列挙・29/31 導出+サンプル）。
