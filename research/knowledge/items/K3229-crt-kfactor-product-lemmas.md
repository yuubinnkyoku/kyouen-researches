---
id: K3229
title: "CRT 積補題の k≥3 因子への一般化 (proved): 互いに素な奇数長 n_1..n_k の cyclic 符号 C_r = cyclic(g_r) の grid 積 G = {⊕_r a_r} は CRT relabel で cyclic で生成多項式は閉形式 gcd(g_1h_1,…,g_kh_k, x^N+1) (h_r = (x^N+1)/(x^{n_r}+1))・dim G = Σdim_r − (k−1) + Σe_r − ∏e_r・零点集合 Z(G) = {t : ∀r, (N/n_r)|t ⟹ s_r(t)∈Z_r} (s_r(t) = t·(N/n_r)^{-1} mod n_r)・計数形 |Z(G)| = N−1−Σ(n_r−1)+Σ(deg g_r−e_r)+∏e_r。テンソル積 T = ⊗_r C_r も cyclic で dim T = ∏dim_r・Z(T) = {t : ∃r, s_r(t)∈Z_r}。全因子 x+1 で K3223 の定義集合 S = {0}∪{t≠0 : zero-residue ≤ k−2} と dim Σ(n_r−1) に正確に帰着 (k 因子×一般因子の統合完了)"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, tensor-product, grid, crt, generator-polynomial, defining-set, multi-factor
aliases: [k-factor CRT product lemma, k-factor grid product, k-factor tensor product, K3223 unification, zero-residue counting]
relations:
  - type: generalizes
    target: K3227
    note: "2 因子・任意 cyclic 因子の補題 A/B を k≥2 因子へ逐語一般化。k=2 で dim 公式・零点 3 節公式・テンソル公式が正確に帰着"
  - type: generalizes
    target: K3223
    note: "k≥3 因子・E_n 限定の grid 積補題を任意 cyclic 因子に一般化。全 g_r = x+1 の特殊化で定義集合 S = {0}∪{t≠0 : zero-residue ≤ k−2}・dim Σ(n_r−1) に正確に帰着し、K3223 を特殊ケースとして統一"
  - type: related
    target: K3225
    note: "偶数因子 (repeated-root) 側は本項の範囲外。N 偶数では x^N+1 が squarefree でなく零点記述が使えないため本項の公式は適用外"
  - type: related
    target: K3221
    note: "直和機構 (K3221/K3224) に加え、grid 積 (K3222 系)・テンソル積 (K3227 補題 B) の 3 積構造が任意因子数で cyclic を保存"
artifacts:
  - path: research/experiments/oddq-crt-kfactor-product-lemmas-0100z-20261225/scripts/kfactor_crt_verify.py
    role: verifier
    note: "9 タプル (k=2 回帰 2・k=3 が 5・k=4 が 2)・全生成多項式組合せ 1712 組で Ak1-Ak4・Bk1-Bk3 + E 帰着 8 組。ALL PASS (exit 0・~17 秒)"
  - path: research/experiments/oddq-crt-kfactor-product-lemmas-0100z-20261225/outputs/kfactor_crt_verify.json
    role: data
    note: "要約 (1712/1712・1200/1200・8/8) + タプル別集計"
  - path: research/experiments/oddq-crt-kfactor-product-lemmas-0100z-20261225/README.md
    role: log
    note: "補題 A_k/B_k の証明本文・E 帰着・検査表・依存 (外部依存なし)"
date: 2026-12-25
---

# CRT 積補題の k≥3 因子への一般化 (grid 積・テンソル積)

## 主張 (proved・全称)

**n_1, ..., n_k を奇数・互いに素・N = ∏ n_r・k ≥ 2 とする。
C_r = cyclic_{n_r}(g_r) (g_r | x^{n_r}+1・モニック・e_r = [(x+1)|g_r])
とする。**

### 補題 A_k (grid 積)

grid 符号 G = { x(i_1..i_k) = ⊕_r a_r(i_r) : a_r ∈ C_r } は CRT
relabel (i_1..i_k) ↦ t (t ≡ i_r mod n_r) で長さ N の cyclic 符号であり、
生成多項式は

  **g_G = gcd( g_1·h_1, ..., g_k·h_k, x^N+1 ),  h_r = (x^N+1)/(x^{n_r}+1)**

で与えられる。特に

  **dim G = Σ_r dim C_r − (k−1) + Σ_r e_r − ∏_r e_r**

であり、零点指数集合 (α_N = 1 の原始 N 乗根・β_r = α_N^{N/n_r}・
s_r(t) = t·(N/n_r)^{-1} mod n_r・Z_r = {s : g_r(β_r^s) = 0}) は

  **Z(G) = { t : ∀r, (N/n_r) | t ⟹ s_r(t) ∈ Z_r }**

計数形: **|Z(G)| = N − 1 − Σ(n_r−1) + Σ(deg g_r − e_r) + ∏ e_r**。

### 補題 B_k (テンソル積)

T = C_1 ⊗ ... ⊗ C_k は同じ CRT relabel で cyclic であり、

  **dim T = ∏_r dim C_r,  Z(T) = { t : ∃r, s_r(t) ∈ Z_r }**

### E 因子帰着 (K3223)

全 g_r = x+1 では Z_r = {0}・e_r = 1 となり、CRT 座標分類により

  **Z(G) = {0} ∪ {t≠0 : 非零座標 ≥ 2} = {0} ∪ {t≠0 : zero-residue ≤ k−2}
  = K3223 の S・dim G = Σ(n_r−1)**

で K3223 に正確に帰着する。テンソル側は Z(T) = {t : ∃r, n_r|t}。

## 証明

### 補題 A_k

1. **lift の多項式表示**: 座標 r 方向の lift (a_r を「他座標にわたって
   複製」した語) の指標は {t : t ≡ i mod n_r} = {i + m·n_r :
   m ∈ [0, N/n_r)} (CRT) で、a_r(x)·h_r(x) = Σ_i a_r(i) Σ_m x^{i+m·n_r}
   が次数 < N で一致する。よって **lift_r(a_r)(x) = a_r(x)·h_r(x)** が
   多項式として厳密に成立。
2. **イデアル表示**: relabel 後の grid は
   Σ_r lift_r(C_r) = Σ_r span{x^j g_r h_r mod x^N+1}
   = F_2[x] のイデアル (g_1h_1) + ... + (g_kh_k) = (gcd(g_1h_1,...,
   g_kh_k)) の剰余環での像。各 g_rh_r | x^N+1 なので gcd も x^N+1 を
   割り、像 = その生成多項式の cyclic 符号。cyclic 性: t ↦ t+1 は
   対角シフトで a_r ↦ σa_r ∈ C_r。
3. **零点と計数**: Z(h_r) = {t : (N/n_r) ∤ t} (幾何級数の評価)。
   x^N+1 = x^N−1 (N 奇) は squarefree なので
   |Z(G)| = |∩_r Z(g_r h_r)|。CRT 座標で t を分類: 非零座標 ≥ 2 →
   すべての r で (N/n_r)∤t → 無条件で Z(G) に入る (N−1−Σ(n_r−1) 個)。
   ちょうど 1 個 (座標 r) → (N/n_r)|t かつ s_r(t)≠0 なので
   s_r(t) ∈ Z_r が必要 (|Z_r|−e_r = deg g_r−e_r 個)。t=0 → すべての
   r で制約が掛かり、0 ∈ Z_r ⟺ e_r=1、よって {0} ∈ Z(G) ⟺ ∏e_r=1。
   合計して計数形を得る → dim 公式。∎

### 補題 B_k

1. 関数空間 GF(2)^{∏Z_{n_r}} ≅ ⊗_r GF(2)^{n_r} (標準同型) のもとで
   ⊗_r C_r → ambient は体上の平坦性で単射 → **dim T = ∏ dim_r**。
2. 対角シフトは a_1⊗...⊗a_k ↦ (σa_1)⊗...⊗(σa_k) で rank-1 を保つ。
3. CRT 文字 χ_t(i_1..i_k) = ∏_r β_r^{s_r(t)·i_r} が因子分解するので、
   rank-1 語のフーリエ変換は ŵ(t) = ∏_r â_r(β_r^{s_r(t)})。
   線形性より **Z(T) = {t : ∃r, s_r(t) ∈ Z_r}**。∎

## 検証 (computed・有限)

9 タプル (k=2: (5,3),(3,7) / k=3: (3,5,7),(3,5,11),(3,5,13),(3,7,13),
(5,7,9) / k=4: (3,5,7,13),(3,5,7,11)) の全生成多項式組合せ 1712 組
(零符号・全符号を含む) で Ak1 (grid shift)・Ak2 (gcd 閉形式)・Ak3
(dim 公式)・Bk1/Bk2 (テンソル) 1712/1712、Ak4/Bk3 (GF(2^M) 独立経路に
よる零点集合からの生成多項式再構成) 1200/1200 ((3,5,7,11) は
ord_1155(2)=60 > 20 で GF 構築外)、E 帰着 (K3223 の S・テンソル集合・
dim) 8/8。ALL PASS (exit 0・~17 秒)。外部データ依存なし。

## エピステミック状態

補題 A_k・B_k は全称証明 (構成的・本文)。1712 組の検証は量化範囲への
網羅的有限サンポートで、全称主張の根拠は証明。E 帰着により K3223 は
本項の特殊ケースとなった (k 因子×一般因子の統合完了)。偶数長因子
(K3225 側)・gcd≠1 境界は範囲外・未解決のまま。
