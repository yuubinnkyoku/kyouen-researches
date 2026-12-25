---
id: K3230
title: "CRT 積補題の任意パリティ k 因子版 (proved): 互いに素な長さ (偶数可) n_1..n_k の cyclic 符号 C_r = cyclic(g_r) の grid 積 G = {⊕_r a_r} は CRT relabel で cyclic で生成多項式は閉形式 gcd(g_1h_1,…,g_kh_k, x^N+1) (h_r = (x^N+1)/(x^{n_r}+1)・dim G = N−deg g_G・パリティ不問・GF(2) では (y+1)Σy^m = y^q+1 が q の偶奇によらず成立) + テンソル積も cyclic で dim T = ∏dim_r。K3229 の dim 公式 Σdim_r−(k−1)+Σe_r−∏e_r は混合パリティでは偽 (明示反例: grid(cyclic_3(x²+x+1), cyclic_4((x+1)²)) は公式 3 に対し実測 dim 2・g=0x555)。E_2 コラプス閉形式 grid(E_2, rest) = cyclic_{2N_r}((x^{N_r}+1)·gcd(g_rest, (x^{N_r}+1)/(x+1))) が K3225 の E_2×E_n 公式 (n奇→x^n+1 [2n,n]・n偶→(x^n+1)(x+1) [2n,n−1]) を系として含む"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, tensor-product, grid, crt, generator-polynomial, repeated-root, even-length, boundary, e2-collapse
aliases: [k-factor any-parity product lemma, mixed parity grid product, dim formula boundary, E2 collapse closed form, doubling map]
relations:
  - type: generalizes
    target: K3229
    note: "k 因子・奇数限定の補題 A_k/B_k のうち cyclic 性・gcd 閉形式・テンソル次元積を任意パリティに拡張。K3229 の dim 公式・零点集合公式は奇数限定のまま (本項が明示反例で境界を確定)"
  - type: generalizes
    target: K3225
    note: "2 因子・E 因子・任意パリティの結果を k 因子・一般 cyclic 因子に拡張。E_2 コラプス閉形式が K3225 の E_2×E_n 生成多項式 (x^n+1)^[n偶]·(x+1) を系として機構的に導出"
  - type: related
    target: K3227
    note: "k=2・奇数の全公式 (dim・零点集合) は K3229 経由で本項の任意パリティ閉形式と整合"
  - type: related
    target: K3224
    note: "直和側の cyclic 分類 (iff 定理) と合わせ、積側の cyclic 性は gcd=1 (互いに素) なら因子数・パリティ不問で確定。gcd≠1 は E_3×E_3 非cyclic (K3223) が境界"
artifacts:
  - path: research/experiments/oddq-crt-kfactor-anyparity-product-lemmas-0110z-20261225/scripts/kfactor_anyparity_verify.py
    role: verifier
    note: "10 混合パリティタプル・全生成多項式組合せ 720 組で Ap1-Ap2・Bp1-Bp2 + E_2/zero_2 コラプス閉形式 200/200 + K3229 dim 公式の一致/不一致記録 (512/720 一致・境界反例 assert)。ALL PASS (exit 0・<1 秒)"
  - path: research/experiments/oddq-crt-kfactor-anyparity-product-lemmas-0110z-20261225/outputs/kfactor_anyparity_verify.json
    role: data
    note: "要約 + タプル別集計 (dim 不一致数含む) + 境界反例 (ns=[3,4]・dim 2 vs 公式 3・gA=0x555)"
  - path: research/experiments/oddq-crt-kfactor-anyparity-product-lemmas-0110z-20261225/README.md
    role: log
    note: "補題 A'/B'・境界・E_2 コラプスの証明本文・検査表・依存 (外部依存なし)"
date: 2026-12-25
---

# CRT 積補題の任意パリティ k 因子版

## 主張 (proved・全称)

**n_1, ..., n_k を互いに素 (偶数可)・N = ∏ n_r・k ≥ 2 とする。
C_r = cyclic_{n_r}(g_r) (g_r | x^{n_r}+1・モニック) とする。**

### 補題 A' (grid 積・任意パリティ)

grid 符号 G = { x(i_1..i_k) = ⊕_r a_r(i_r) : a_r ∈ C_r } は CRT
relabel で長さ N の cyclic 符号であり、生成多項式は

  **g_G = gcd( g_1·h_1, ..., g_k·h_k, x^N+1 ),  h_r = (x^N+1)/(x^{n_r}+1)**

で与えられる (dim G = N − deg g_G・パリティ不問)。

### 補題 B' (テンソル積・任意パリティ)

T = ⊗_r C_r は同じ CRT relabel で cyclic で **dim T = ∏_r dim C_r**。

### 境界 (K3229 dim 公式は奇数限定)

K3229 の dim 公式 dim G = Σdim_r − (k−1) + Σe_r − ∏e_r は混合
パリティでは**成り立たない**。明示反例:

  grid( cyclic_3(x²+x+1), cyclic_4((x+1)²) ): 公式値 3・実測 dim 2・
  g_G = 0x555 = (x+1)²(x²+x+1)⁴ (N = 12)。

機構: N 偶では x^N+1 = f^{2^v} の repeated root で K3229 の零点
計数が壊れる。この例では cyclic_3(x²+x+1) = {000, 111} が定数語を
含み、他因子の collift が張る定数語と衝突して次元が落ちる。
偶然一致も多い (検証 720 組中 512 組一致) が、反例の存在で公式の
有効範囲は N 奇に確定する。偶因子を含む場合の次元は gcd 閉形式
から計算する。

### 系 (E_2 コラプス閉形式)

長さ 2 の因子が E_2 = cyclic_2(x+1) で残り因子の積が N_r = N/2
のとき:

  **grid(E_2, rest) = cyclic_{2N_r}( (x^{N_r}+1) ·
     gcd(g_rest, (x^{N_r}+1)/(x+1)) )**

(g_rest は残り因子の grid の生成多項式・補題 A' の閉形式で計算)。
単一奇因子 E_n で K3225 の E_2×E_n 公式に帰着 (n 奇 → x^n+1
[2n,n]・n 偶 → (x^n+1)(x+1) [2n,n−1])。零符号因子 cyclic_2(x²+1)
では grid(zero_2, rest) = cyclic_{2N_r}(g_rest·(x^{N_r}+1))。

## 証明

### 補題 A'

1. **lift の多項式表示 (パリティ不問)**: GF(2) では
   (y+1)·Σ_{m<q} y^m = y^q + 1 が q の偶奇によらず成立する
   (中間項が 2 倍で消える)。y = x^{n_r}・q = N/n_r とすると
   h_r = (x^N+1)/(x^{n_r}+1) = Σ_{m<q} x^{m·n_r} で、
   lift_r(a)(x) = a(x)·h_r(x) が厳密に成立 (指数 i + m·n_r が
   剰余類 {t ≡ i mod n_r} を 1 回ずつ被覆)。
2. **イデアル表示**: relabel 後の grid = イデアル
   (g_1h_1) + ... + (g_kh_k) = (gcd) の剰余環像。d | x^N+1 の
   とき (d) の像の F_2 次元は N − deg d (repeated root でも可:
   F_2[x]/((x^N+1)/d) と同型)。cyclic 性は対角シフト
   (i_1..i_k) ↦ (i_1+1..i_k+1)。∎

### 補題 B'

関数空間のテンソル標準同型と平坦性で単射 → dim T = ∏ dim_r
(奇数性は入力しない)。対角シフトは rank-1 テンソルを rank-1 に
保つ → cyclic。∎

### E_2 コラプス

E_2 = {00, 11} なので x(i_1, ·) = c ⊕ r(·) は i_1 に依らず、
grid(E_2, rest) = D(grid(rest) + span{1}) (D(u)(t) = u(t mod N_r)・
D(u)(x) = u(x)(x^{N_r}+1))。grid(rest) = cyclic_{N_r}(g_rest)
(補題 A'・k=1 では因子自身)・span{1} = cyclic_{N_r}((x^{N_r}+1)/(x+1))
なので和は cyclic_{N_r}(gcd(g_rest, (x^{N_r}+1)/(x+1)))。
D はイデアル (g_s) を (g_s·(x^{N_r}+1)) に写す
(u = p·g_s mod x^{N_r}+1 → D(u) = p·g_s(x)(x^{N_r}+1) mod
x^{2N_r}+1)。∎

## 検証 (computed・有限)

10 混合パリティタプル (各タプル偶因子 1 個・互いに素:
(3,2),(5,2),(7,2),(9,2),(5,4),(3,4),(3,2,5),(3,2,7),(5,4,3),
(3,2,5,7)) の全生成多項式組合せ 720 組 (零符号・全符号を含む) で
Ap1 (grid shift)・Ap2 (gcd 閉形式・N−deg=rank)・Bp1/Bp2 (テンソル)
720/720、E_2 コラプス閉形式 200/200・zero-2 コラプス 200/200、
K3229 dim 公式の一致/不一致記録 512/720 一致 (208 不一致・境界
反例は assert で検証)。ALL PASS (exit 0・<1 秒・外部データ依存なし)。

## エピステミック状態

補題 A'・B'・E_2 コラプスは全称証明 (構成的・本文)。K3229 dim 公式
の混合パリティでの不成立は明示反例で確定 (全称否定)。208/720 という
不一致率の分布は有限観察。gcd≠1 境界 (E_3×E_3 非cyclic) は範囲外。
