# Claim: Theorem SR(shadow-kernel identity)+ SNF 補題 + V5 明示的 GF(q) 元 — 0330z 2026-12-24

Status: CLOSED(K3138・K3139 追加して出版。キット:
research/experiments/oddq-cprime-rank-0300z-20261224/ に
scripts 2 本・outputs 5 件・notes §8-§10 追記)。

## 主張

1. **[PROVED] Theorem SR(全称)**: 偶数 |S| に対し、K3114 の
   mod-4 影系(M4-L)は可解 ⟺ 1_S ∈ ker₂ B(E)。ここで
   B(E) = [全 1 行; a_j + a_1](a_j = E 行 j の −1 インジケータ)。
   証明: 同側方程式 = ロックで未知数を ũ_P に簡約すると、
   SS 行も接線主方程式も全て Σ_{P∈S} ũ_P = m ⊕ (a_j·1_S) に
   帰着し、可解性は a_j·1_S の行独立性、すなわち B·1_S = 0。
2. **[PROVED] Lemma SNF(初等・全称)**: 任意 h×h ±1 行列 M で
   v₂(det M) ≥ (h−1) + dim ker₂ B(M)(Smith 標準形)。
3. **[COMPUTED]** dim ker₂ B(E_q) は q ∈ {3,...,37} で
   q=11,17 のみ 2、他は全て 0。影可解 S は K3114 の例外 6 個と
   **完全一致**(2 次元カーネルの非零 3 ベクトルのサポート、
   3 番目は基底 2 本の XOR)。v₂(det E) = h−1+dim ker B は
   全 q ≤ 37 で**等号**。
4. **[VERIFIED] K1 全数検証**: q ≤ 31 の全偶数 S 52,068 個
   (K3114 と同一の全数)で影系を直接構築して GF(2) 解き、
   可解 ⟺ 1_S ∈ ker B を確認。**違反 0**。q=37 は K2 のみ
   (dim 0 ⟹ SR により影可解 S なし)。
5. **[PROVED] V5(HB の系、全称)**: E の全成分は明示的な
   GF(q)* 元の平方剰余記号 E[j][P] = χ_q(X[j][P])
   (X は割線・接線ノルムと g2 冪の明示的商、u_P は根なし
   Vieta)。**[COMPUTED]** 抽出・照合は q ∈ {5,...,19} 全点
   ALL PASS。G = E^T E の成分は行にわたる平方剰余特徴和になる。
6. **[COMPUTED] 構造観察**: 行不変量 t_j とペア不変量 t_P は
   同一集合 T を動き、τ は t を保存。正規化後の R に
   Toeplitz/Hankel/乗法構造なし(全 q で否定)。

## 帰結

- K3114 の例外 6 個が E の mod-2 カーネルで完全説明される
  (個数 3 = 2²−1)。影とランク法の関係が正確になった:
  例外は v₂(det E_q) > h−1 の q にしか起きない。
- 新しい q では GF(2) ランク計算 1 回で影解析が閉じる
  (dim ker B(E_q) = 0 ⟹ 全偶数 S が影で一括 kill)。
- U1 の Jacobi 和路線への入力データ(X 行列、q ≤ 19 全文)が
  公開された。

## 検証

キット scripts/(cprime_shadow_kernel.py・cprime_chars.py)。
全出力は outputs/shadow_kernel_*.json・chars_*.json。
再現手順は notes/cprime-rank-proof.md §10。

## 残課題(次のレーン)

1. なぜ dim ker B(E_q) = 2 になるのが q=11,17 のみか(次元公式
   または模型幾何による説明)。
2. G[Q][P] = Σ_j χ_q(X[j][Q]X[j][P]) の特徴和としての同定
   (Jacobi 和・有理関数の χ_q 和)。X データは出版済み。
3. q=41 以降: E_q 構築後に K2 ランク計算で影解析を即閉じ、
   det 計算で (U1) の有限証明書を延長。
