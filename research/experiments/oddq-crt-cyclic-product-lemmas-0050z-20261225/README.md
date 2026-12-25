# oddq-crt-cyclic-product-lemmas (0050z fastlane, 2026-12-25)

対象: K3222/K3223/K3225 (E_n 因子限定の積符号 CRT 補題) を**任意の
cyclic 因子**に一般化する 2 つの補題 (grid 積・テンソル積) の定式化・
証明・全生成多項式対による有限検証。0030z セッション (K3226) の
log 次回候補 (a)「互いに素な長さの cyclic 符号の積は CRT relabel で
cyclic」の K item 化に相当し、さらに生成多項式の閉形式・次元公式・
零点集合公式を含む。

## 補題 A (grid 積 / outer-sum 積) — proved

**n_1, n_2 を奇数・gcd(n_1,n_2)=1・N=n_1n_2 とする。C_i =
cyclic_{n_i}(g_i) (g_i | x^{n_i}+1・モニック) に対し、grid 符号**

  G = { x(i,j) = a_i ⊕ b_j : a ∈ C_1, b ∈ C_2 } ⊂ GF(2)^{Z_{n_1}×Z_{n_2}}

**は CRT relabel (i,j) ↦ t (t ≡ i mod n_1, t ≡ j mod n_2) で長さ N の
cyclic 符号になり、生成多項式は閉形式**

  g_G = gcd( g_1·h_1, g_2·h_2, x^N+1 ),  h_i = (x^N+1)/(x^{n_i}+1)

**で与えられる。特に dim G = dim C_1 + dim C_2 − 1 + e_1 + e_2 − e_1e_2
(e_i = [(x+1) | g_i])。零点指数集合 (α_N = 1 の原始 N 乗根・
β_i = α_N^{n_j}・s_1(t) = t·n_2^{-1} mod n_1・s_2(t) = t·n_1^{-1} mod n_2・
Z_i = g_i の β_i に関する零点指数集合) は**

  Z(G) = {t : n_1∤t かつ n_2∤t}
       ∪ {t : n_2|t, n_1∤t, s_1(t) ∈ Z_1}
       ∪ {t : n_1|t, n_2∤t, s_2(t) ∈ Z_2}
       ∪ ({0} iff e_1 = e_2 = 1)

**証明**:
1. rowlift(a)(x) = a(x)·h_1(x) が多項式として厳密に成り立つ
   (指数 i + k·n_1 (k ∈ [0,n_2)) は剰余類 {t ≡ i mod n_1} をちょうど
   1 回ずつ走り、CRT で row i はこの類)。collift(b) = b(x)·h_2(x) 同様。
2. relabel 後の grid = rowlift(C_1) + collift(C_2)
   = span{x^k g_1 h_1 mod x^N+1} + span{x^k g_2 h_2 mod x^N+1}
   = F_2[x] のイデアル (g_1h_1)+(g_2h_2) = (gcd) の剰余環での像。
   gcd は x^N+1 を割るので像 = その生成多項式の cyclic 符号。
   (cyclic 性の直接確認: t ↦ t+1 は対角シフト (i,j) ↦ (i+1,j+1) で
   a⊕b ↦ σa ⊕ σb ∈ G。)
3. 次元: x^N+1 = x^N−1 (N 奇) は squarefree なので
   deg g_G = |Z(g_1h_1) ∩ Z(g_2h_2)|。Z(h_1) = {t : n_2 ∤ t}
   (幾何級数 Σ_k β_2^{s_2 k})。計数すると
   |Z(G)| = (N−n_1−n_2+1) + (deg g_1 − e_1) + (deg g_2 − e_2) + e_1e_2
   → dim G = n_1+n_2−1−deg g_1−deg g_2+e_1+e_2−e_1e_2
   = dim_1+dim_2−1+e_1+e_2−e_1e_2。∎

E 因子特殊化 (g_1 = x+1, g_2 = x+1): Z_i = {0}・e_i = 1 で
s∈Z 節が消え、Z(G) = {t: 両軸外} ∪ {0} = **K3222 の定義集合そのもの**。
K3222/K3223 は本補題の特殊ケース。

## 補題 B (テンソル積) — proved

**同設定で T = C_1 ⊗ C_2 = span{ a ⊗ b } ((a⊗b)(i,j) = a_i·b_j) は
CRT relabel で cyclic になり、dim T = dim C_1 · dim C_2・**

  Z(T) = { t : s_1(t) ∈ Z_1 または s_2(t) ∈ Z_2 }

**証明**:
1. 単射: 関数空間 GF(2)^{Z_{n_1}×Z_{n_2}} ≅ GF(2)^{n_1} ⊗ GF(2)^{n_2}
   (標準同型) のもとで C_1⊗C_2 → ambient テンソルは体上の平坦性で
   単射 → dim T = dim_1·dim_2。
2. cyclic: 対角シフトは a⊗b ↦ (σa)⊗(σb)。
3. 零点: relabel 後の a⊗b は rowlift(a) と collift(b) の各点積で、
   CRT 文字 χ_t(i,j) = β_1^{s_1 i}·β_2^{s_2 j} に対してフーリエ変換が
   因子分解する: ŵ(t) = â(β_1^{s_1(t)})·b̂(β_2^{s_2(t)})。
   線形性より Z(T) = {t : s_1 ∈ Z_1 ∨ s_2 ∈ Z_2}。∎

## 検証 (computed・有限・全生成多項式対で網羅)

18 個の互いに素奇数対 (3,5)…(11,13) (N ≤ 143・ord_N(2) ≤ 20 の対は
GF(2^M) による零点予測も) について、**x^{n_i}+1 の全モニック約数対**
(零符号 g = x^{n_i}+1・全符号 g = 1 を含む) の 2928 組すべてで:

| 検査 | 内容 |結果 |
|---|---|---|
| A1 | grid 基底語の shift が span 内 (直接 membership) | 2928/2928 |
| A2 | g_G 閉形式: 全基底語が gcd の倍数・deg gcd = N−rank | 2928/2928 |
| A3 | dim 公式 dim_1+dim_2−1+e_1+e_2−e_1e_2 | 2928/2928 |
| A4 | 零点集合公式から独立 GF(2^M) 経路で生成多項式再構成・一致 | 2848/2848 |
| B1 | tensor 基底語の shift が span 内 | 2928/2928 |
| B2 | dim T = dim_1·dim_2・g_T = gcd(x^N+1, 基底語) | 2928/2928 |
| B3 | テンソル零点公式の GF(2^M) 経路再構成・一致 | 2848/2848 |

A4/B3 は 3 ペア (7,11)/(9,11)/(11,13) で ord_N(2) > 20 のため GF 構築
不能 (A1-A3/B1-B2 のみ)。零符号・全符号の退化ケースも公式どおり。

## 応用 (出版済み K_atom 4 例が一般補題のインスタンス)

| q | atom (K3226) | 一般補題 | 予測 g | W 一致 |
|---|---|---|---|---|
| 809 | grid(E_5, E_3) | 補題 A | 0x2cd = (x+1)(x⁴+x+1)(x⁴+x³+1) → cyclic [15,6,6] {C0,C1,C7} (Melas-even) | ✓ |
| 881 | grid(E_3, E_7) | 補題 A | 0x2ded (deg 13) → cyclic [21,8] | ✓ |
| 929 | grid(E_3, C[31,10,10]) | 補題 A | 0x3f5… (deg 81) → cyclic [93,12] | ✓ |
| 269 | (E_5)³ = E_5 ⊗ F_2³ | 補題 B | 0x9 = (x+1)(x²+x+1) → cyclic [15,12] | ✓ |

- 809/881/929 の W_grid は出版済み atom W (0030z kit) と完全一致。
- **269 の機構が新しい**: (E_5)³ (3 ブロック直和) は Z_5×Z_3 上の
  符号として E_5 ⊗ F_2³ と一致する (テンソル ⊆ 直和・dim 12 で一致)。
  K3215/K3221 の「直和 → cyclic」に対し、補題 B は**テンソル積**
  機構として同じ cyclic [15,12] (g = (x+1)(x²+x+1)) を独立に説明・
  生成多項式を予測。W は K3215 出版値と完全一致。
- 593 (K3226) は grid 積でもテンソル積でもない「直接 cyclic」型
  (零点集合が unit 剰余類を含まない) — 2 機構の使い分けが確定。

## ファイル

- `scripts/crt_lemmas_verify.py` — 本体。上記 7 検査 + 応用 4 例。
  GF(2^M) (M = ord_N(2) ≤ 20) の原始多項式探索・log/antilog 表・
  minpoly・x^n+1 の cyclotomic 分解はすべてスクリプト内実装。
- `inputs/newfam_809_881.json`, `inputs/newfam_929.json` —
  0030z kit (`oddq-newfam-isomorphism-0030z-20261225`) outputs から
  verbatim (W 比較の参照データ)。
- `outputs/crt_lemmas_verify.json` — 要約 + ペア別集計 + 応用 4 例。
- `outputs/crt_lemmas_verify.log` — 実行ログ (ALL PASS・exit 0)。

## 再現

```
cd scripts
python3 crt_lemmas_verify.py        # ~6 秒・ALL PASS
python3 crt_lemmas_verify.py --full # ペア別全 2928 行の詳細表も出力
```

標準ライブラリのみ。外部データは inputs/ の 2 JSON (依存参照) のみ。
269 の W 参照値は K3215 出版値をスクリプト内定数として使用
(コメント明示)。

## エピステミック状態

補題 A・B は全称証明 (上記の構成的証明・有限次元の厳密計算)。
2928 組の検証は構成側の有限確認 (補題の量化範囲全体の有限部分への
網羅的サンポート。全称主張の根拠は証明本文)。応用 4 例の W 一致は
置換不変量による照合 (同型そのものは K3226 の明示同型で確定済み)。
偶数因子 (K3225)・k≥3 因子 (K3223)・gcd≠1 境界は本項の範囲外。
