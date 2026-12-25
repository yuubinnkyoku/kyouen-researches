---
id: K3227
title: "CRT 積補題の任意 cyclic 因子への一般化 (proved): 互いに素な奇数長 n_1,n_2 の cyclic 符号 C_i = cyclic(g_i) の grid 積 G = {a⊕b} は CRT relabel で cyclic で生成多項式は閉形式 gcd(g_1h_1, g_2h_2, x^N+1) (h_i = (x^N+1)/(x^{n_i}+1))・dim G = dim_1+dim_2−1+e_1+e_2−e_1e_2・零点集合は 3 節+単位元節の明示公式。テンソル積 T = C_1⊗C_2 も同様に cyclic で dim T = dim_1·dim_2・Z(T) = {t : s_1(t) ∈ Z_1 ∨ s_2(t) ∈ Z_2}。K3222/K3223 の E_n 因子補題は grid 側の特殊ケース (Z_i={0} で K3222 の定義集合に帰着)。q=809/881/929 (grid) と q=269 ((E_5)³ = E_5⊗F_2³ のテンソル機構) が一般補題のインスタンス (W 一致で確認)"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, tensor-product, grid, crt, generator-polynomial, defining-set, dual-code, isomorphism
aliases: [CRT cyclic product lemma, general factor grid product, tensor product cyclic, gcd generator closed form, grid dim formula, 269 tensor mechanism, E5 tensor F2 cubed]
relations:
  - type: generalizes
    target: K3222
    note: "E_m×E_n (偶重量因子) の grid 積補題を任意の cyclic 因子に一般化し、生成多項式閉形式・dim 公式・零点集合公式を追加。g_i = x+1 の特殊化で K3222 の定義集合 S = 軸の補集合 ∪ {0} に正確に帰着"
  - type: extends
    target: K3226
    note: "K3226 の観察「対角シフト機構は E_n 因子を一般 cyclic 因子に置き換えられる」(929 で実例化) を全称定理として確定。809/881/929/269 の 4 インスタンスの生成多項式が閉形式から機械的に決まることを W 一致で確認"
  - type: related
    target: K3223
    note: "K3223 は k≥3 因子・E_n 限定、本項は 2 因子・任意 cyclic。軸は直交 (因子の個数 vs 因子の一般性)。k 因子×一般因子の統合は未解決"
  - type: related
    target: K3225
    note: "K3225 は偶数因子 (repeated-root) 側の拡張。本項は奇数 (squarefree) 限定で零点集合が使える。N 偶数では x^N+1 = f^{2^v} で零点記述不可能なため本項の公式は適用外"
  - type: related
    target: K3221
    note: "269 の (E_5)³ は K3221 の直和機構に加えてテンソル機構 (E_5⊗F_2³) でも説明され、同じ cyclic [15,12] g=(x+1)(x²+x+1) を独立に導く"
artifacts:
  - path: research/experiments/oddq-crt-cyclic-product-lemmas-0050z-20261225/scripts/crt_lemmas_verify.py
    role: verifier
    note: "18 互いに素奇数対・全生成多項式対 2928 組で A1 shift 不変・A2 gcd 閉形式・A3 dim 公式・A4 零点予測 (GF(2^M) 独立経路)・B1-B3 テンソル同様 + 応用 4 例の W 照合。ALL PASS"
  - path: research/experiments/oddq-crt-cyclic-product-lemmas-0050z-20261225/outputs/crt_lemmas_verify.json
    role: data
    note: "要約 + ペア別集計 (2928 組・2848 GF 検査) + 応用 4 例の生成多項式・W・一致フラグ"
  - path: research/experiments/oddq-crt-cyclic-product-lemmas-0050z-20261225/README.md
    role: log
    note: "補題 A/B の証明本文・検査表・応用表・依存"
date: 2026-12-25
---

# CRT 積補題の任意 cyclic 因子への一般化 (grid 積・テンソル積)

## 主張 (proved・全称)

**n_1, n_2 を奇数・gcd(n_1,n_2)=1・N=n_1n_2 とする。C_i =
cyclic_{n_i}(g_i) (g_i | x^{n_i}+1・モニック・e_i = [(x+1)|g_i]) とする。**

### 補題 A (grid 積)

grid 符号 G = { x(i,j) = a_i ⊕ b_j : a ∈ C_1, b ∈ C_2 } は
CRT relabel (i,j) ↦ t (t ≡ i mod n_1, t ≡ j mod n_2) で長さ N の
cyclic 符号であり、生成多項式は

  **g_G = gcd( g_1·h_1, g_2·h_2, x^N+1 ),  h_i = (x^N+1)/(x^{n_i}+1)**

で与えられる。特に

  **dim G = dim C_1 + dim C_2 − 1 + e_1 + e_2 − e_1·e_2**

であり、零点指数集合 (α_N = 1 の原始 N 乗根・β_i = α_N^{n_j}・
s_1(t) = t·n_2^{-1} mod n_1・s_2(t) = t·n_1^{-1} mod n_2・
Z_i = {s : g_i(β_i^s) = 0}) は

  **Z(G) = {t : n_1∤t ∧ n_2∤t} ∪ {t : n_2|t, n_1∤t, s_1(t) ∈ Z_1}
     ∪ {t : n_1|t, n_2∤t, s_2(t) ∈ Z_2} ∪ ({0} iff e_1 = e_2 = 1)**

### 補題 B (テンソル積)

T = C_1 ⊗ C_2 = span{ a ⊗ b } ((a⊗b)(i,j) = a_i·b_j) は同じ
CRT relabel で cyclic であり、

  **dim T = dim C_1 · dim C_2,  Z(T) = { t : s_1(t) ∈ Z_1 ∨ s_2(t) ∈ Z_2 }**

## 証明

### 補題 A

1. **lift の多項式表示**: rowlift(a) = Σ_i a_i·(row i の mask) の
   指標は {t : t ≡ i mod n_1} = {i + k·n_1 : k ∈ [0,n_2)} (CRT) で、
   a(x)·h_1(x) = Σ_i a_i Σ_k x^{i+k·n_1} が次数 < N で一致する。
   よって **rowlift(a)(x) = a(x)h_1(x)** が多項式として厳密に成立
   (collift(b) = b(x)h_2(x) も同様)。
2. **イデアル表示**: relabel 後の grid は
   rowlift(C_1) + collift(C_2) = span{x^k g_1 h_1 mod x^N+1} +
   span{x^k g_2 h_2 mod x^N+1} = F_2[x] のイデアル
   (g_1h_1) + (g_2h_2) = (gcd(g_1h_1, g_2h_2)) の F_2[x]/(x^N+1)
   での像。g_1h_1, g_2h_2 | x^N+1 (n_i | N) なので gcd も x^N+1 を
   割り、像は生成多項式 gcd の cyclic 符号そのもの。
   (cyclic 性の別証: t ↦ t+1 は CRT で対角シフト (i,j) ↦ (i+1,j+1)
   で a⊕b ↦ σa ⊕ σb ∈ G。)
3. **次元公式**: N 奇なので x^N+1 = x^N−1 は squarefree・
   deg g_G = |Z(g_1h_1) ∩ Z(g_2h_2)|。Z(h_1) = {t : n_2 ∤ t}
   (h_1(α_N^t) = Σ_k β_2^{s_2 k} は s_2 ≠ 0 で 0・s_2 = 0 で 1)。
   Z(g_1) は指数 t (n_2|t) で s_1 インデックスされる。3 つの
   disjoint な節の計数:
   {両軸外} = N−n_1−n_2+1・{n_2|t, n_1∤t, s_1 ∈ Z_1} = |Z_1|−e_1
   (t = n_2 s で n_1|t ⟺ s=0)・{n_1|t, n_2∤t, s_2 ∈ Z_2} = |Z_2|−e_2
   ・{0} は e_1e_2。合計 |Z(G)| = N−n_1−n_2+1+(deg g_1−e_1)+
   (deg g_2−e_2)+e_1e_2 → dim G = N−|Z(G)| =
   dim_1+dim_2−1+e_1+e_2−e_1e_2。∎

### 補題 B

1. **単射・次元**: 関数空間の標準同定
   GF(2)^{Z_{n_1}×Z_{n_2}} ≅ GF(2)^{n_1} ⊗ GF(2)^{n_2} のもとで
   C_1 ⊗ C_2 → GF(2)^{n_1} ⊗ GF(2)^{n_2} は体上の平坦性で単射。
   よって dim T = dim_1·dim_2。
2. **cyclic**: 対角シフト (i,j) ↦ (i+1,j+1) は rank-1 テンソルを
   rank-1 テンソル a⊗b ↦ (σa)⊗(σb) に写す。
3. **零点公式**: relabel 後の a⊗b は rowlift(a) と collift(b) の
   各点積。CRT 文字は χ_t(i,j) = β_1^{s_1(t) i}·β_2^{s_2(t) j} で
   積に分解するので、フーリエ変換は
   ŵ(t) = â(β_1^{s_1(t)})·b̂(β_2^{s_2(t)})
   (a⊗b の t-評価 = 二重和の因数分解)。評価写像は線形なので
   Z(T) = {t : ∀a∈C_1,b∈C_2 で â(s_1)b̂(s_2) = 0} =
   {t : s_1 ∈ Z_1} ∪ {t : s_2 ∈ Z_2}。∎

### K3222 への帰着

g_1 = g_2 = x+1 (E 因子) では Z_i = {0}・e_i = 1。節 2・3 の条件
s_i ∈ Z_i = {0} は n_i | t を要求するが、節の前提 (n_i ∤ t) と矛盾
して空となり、Z(G) = {両軸外} ∪ {0} = K3222 の定義集合。
dim 公式も (n_1−1)+(n_2−1)+1+1+1−1 = n_1+n_2−2 で K3222 と一致。

## 検証 (computed・有限)

18 互いに素奇数対 (N ≤ 143) で x^{n_i}+1 の全モニック約数対
2928 組 (零符号・全符号を含む) を網羅: A1 (grid shift 不変・直接
span membership)・A2 (gcd 閉形式: 全基底語の倍数性 + deg gcd =
N−rank)・A3 (dim 公式)・B1/B2 (テンソル同様) すべて 2928/2928、
A4/B3 (零点集合公式から GF(2^M) 経路で生成多項式を独立再構成) は
ord_N(2) ≤ 20 の 2848 組すべてで一致。ALL PASS (exit 0)。

## 応用 (K3226 の 4 インスタンスが閉形式で機械的に決まる)

| q | atom | 補題 | g (閉形式) | 帰結 | W |
|---|---|---|---|---|---|
| 809 | grid(E_5,E_3) | A | 0x2cd = (x+1)(x⁴+x+1)(x⁴+x³+1) | cyclic [15,6,6] {C0,C1,C7} = Melas-even (K3220 型) | 出版値と一致 |
| 881 | grid(E_3,E_7) | A | 0x2ded (deg 13) | cyclic [21,8] | 一致 |
| 929 | grid(E_3,C[31,10,10]) | A | 0x3f5… (deg 81) | cyclic [93,12,30] | 一致 |
| 269 | (E_5)³ = E_5⊗F_2³ | B | 0x9 = (x+1)(x²+x+1) | cyclic [15,12] | K3215 値と一致 |

**269 の機構**: (E_5)³ (3 ブロックの直和) は Z_5×Z_3 上の符号と
して E_5 ⊗ F_2³ と一致する (rank-1 語は各行が E_5 に属するので
テンソル ⊆ 直和・dim 4·3 = 12 = 3·4 で一致)。よって K3221 の
直和機構に加え、補題 B が同じ cyclic 同値をテンソル機構として独立
に説明し、生成多項式 (x+1)(x²+x+1) を予測する
(Z(T) = {t : 5|t} = {0,5,10} から g = (x+1)·minpoly(α⁵))。

**593 は除外**: K_atom(593) の零点集合 (単位元剰余類 20 個を含む)
はどの grid 積・テンソル積の零点公式とも整合しない「直接 cyclic」型
(K3226)。grid/tensor/direct の 3 機構の使い分けが q≤1000 の
52 例外で確定。

## エピステミック状態

補題 A・B は全称証明 (構成的証明・上記)。2928 組の有限検証は
量化範囲への網羅的サンポートであり、全称主張の根拠は証明本文。
応用の W 一致は置換不変量による独立照合 (同型自体は K3226 の
明示同型で確定済み)。k≥3 因子・一般因子の統合・偶数長
(K3225 の repeated-root 側)・gcd≠1 (K3223 の E_3×E_3 非 cyclic) は
本項の範囲外で未解決のまま。
