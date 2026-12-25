# oddq-crt-kfactor-product-lemmas (0100z fastlane, 2026-12-25)

対象: K3227 (2 因子・任意 cyclic 因子) と K3223 (k≥3 因子・E_n 限定) の
統合。**k≥2 個の互いに素な奇数長 cyclic 因子**の grid 積・テンソル積が
CRT relabel で cyclic になることの一般補題 (補題 A_k・B_k) の定式化・
証明・全生成多項式組合せによる有限検証。0050z セッション (K3227) の
log 次回候補 (a)「k≥3 因子×一般 cyclic 因子の統合」の K item 化。

## 補題 A_k (grid 積 / outer-sum 積) — proved

**n_1, ..., n_k を奇数・互いに素・N = ∏ n_r とする。C_r =
cyclic_{n_r}(g_r) (g_r | x^{n_r}+1・モニック) に対し、grid 符号**

  G = { x(i_1..i_k) = a_1(i_1) ⊕ ... ⊕ a_k(i_k) : a_r ∈ C_r }

**は CRT relabel (i_1..i_k) ↦ t (t ≡ i_r mod n_r) で長さ N の cyclic
符号になり、生成多項式は閉形式**

  g_G = gcd( g_1·h_1, ..., g_k·h_k, x^N+1 ),  h_r = (x^N+1)/(x^{n_r}+1)

**で与えられる。特に**

  dim G = Σ_r dim C_r − (k−1) + Σ_r e_r − ∏_r e_r,  e_r = [(x+1)|g_r]

**であり、零点指数集合 (α_N = 1 の原始 N 乗根・β_r = α_N^{N/n_r}・
s_r(t) = t·(N/n_r)^{-1} mod n_r・Z_r = g_r の β_r に関する零点指数集合)
は**

  Z(G) = { t : ∀r, (N/n_r) | t ⟹ s_r(t) ∈ Z_r }

**計数形: |Z(G)| = N − 1 − Σ(n_r−1) + Σ(deg g_r − e_r) + ∏ e_r。**

証明 (K3227 の k=2 証明の逐語一般化):
1. 座標 r 方向の lift は多項式として厳密に lift_r(a)(x) = a(x)·h_r(x)
   (指数 i + m·n_r (m ∈ [0, N/n_r)) は剰余類 {t ≡ i mod n_r} をちょうど
   1 回ずつ走る)。
2. relabel 後の grid = イデアル (g_1h_1) + ... + (g_kh_k) = (gcd) の
   剰余環 F_2[x]/(x^N+1) での像。cyclic 性は対角シフト (i_1..i_k) ↦
   (i_1+1..i_k+1) で a_r ↦ σa_r ∈ C_r となることから従う。
3. 零点: CRT 座標 (t mod n_1, ..., t mod n_k) で t を分類する。
   (N/n_r)|t ⟺ 座標 s≠r がすべて 0。よって制約「(N/n_r)|t ⟹
   s_r(t) ∈ Z_r」は「t の非零座標が 2 個以上 → 無条件」「ちょうど
   1 個 (座標 r) → s_r(t) ∈ Z_r」「t = 0 → すべての r で 0 ∈ Z_r
   (⟺ e_r = 1)」の場合分け。計数すると上の |Z(G)| 公式になり、
   dim 公式を得る。∎

k=2 特殊化で K3227 補題 A (dim_1+dim_2−1+e_1+e_2−e_1e_2・3 節+単位元節
の零点公式) に正確に帰着。

## 補題 B_k (テンソル積) — proved

**同設定で T = C_1 ⊗ ... ⊗ C_k = span{a_1 ⊗ ... ⊗ a_k}
((a_1⊗...⊗a_k)(i_1..i_k) = ∏_r a_r(i_r)) は CRT relabel で cyclic に
なり、**

  dim T = ∏_r dim C_r,  Z(T) = { t : ∃r, s_r(t) ∈ Z_r }

証明: 関数空間 = テンソル積の標準同型のもと ambient への写像は体上の
平坦性で単射 → dim T = ∏ dim_r。対角シフトは rank-1 テンソルを rank-1
に保つ。CRT 文字 χ_t(i_1..i_k) = ∏_r β_r^{s_r(t)·i_r} が因子分解する
ので、rank-1 語のフーリエ変換は ŵ(t) = ∏_r â_r(β_r^{s_r(t)}) となり、
線形性より Z(T) = {t : ∃r, s_r(t) ∈ Z_r}。∎

## E 因子帰着 (K3223 統一) — proved

全因子 g_r = x+1 (Z_r = {0}・e_r = 1) では:
- Z(G) = {0} ∪ {t≠0 : 非零座標 ≥ 2} = **{0} ∪ {t≠0 : zero-residue
  個数 ≤ k−2} = K3223 の定義集合 S そのもの**、dim G = Σ(n_r−1)
  (K3223 の次元公式に一致)。
- Z(T) = {t : ∃r, n_r | t}。

K3223 は本補題の特殊ケースであり、k 因子×一般因子の統合が完了。

## 検証 (computed・有限・全生成多項式組合せで網羅)

9 タプル (k=2 回帰 2・k=3 が 5・k=4 が 2) について、**各 x^{n_r}+1 の
全モニック約数の組合せ** (零符号・全符号を含む) 1712 組すべてで:

| 検査 | 内容 | 結果 |
|---|---|---|
| Ak1 | grid 基底語の shift が span 内 (直接 membership) | 1712/1712 |
| Ak2 | g_G 閉形式: 全基底語が gcd の倍数・deg gcd = N−rank | 1712/1712 |
| Ak3 | dim 公式 Σdim_r−(k−1)+Σe_r−∏e_r | 1712/1712 |
| Ak4 | 零点集合公式から GF(2^M) 独立経路で生成多項式再構成・一致 | 1200/1200 |
| Bk1 | tensor 基底語の shift が span 内 | 1712/1712 |
| Bk2 | dim T = ∏dim_r・g_T = gcd(x^N+1, 基底語) | 1712/1712 |
| Bk3 | テンソル零点公式の GF(2^M) 経路再構成・一致 | 1200/1200 |
| Ered | 全 (x+1) 組合せで K3223 の S・テンソル集合・dim 一致 | 8/8 (各) |

タプル: (5,3) M4・(3,7) M6・(3,5,7) M12・(3,5,11) M20・(3,5,13) M12・
(3,7,13) M12・(5,7,9) M12・(3,5,7,13) M12・(3,5,7,11) は
ord_1155(2)=60 > 20 のため GF 構築外 (Ak1-Ak3/Bk1-Bk2 のみ・
trial_divisors で約数列挙)。Ered は field を持つ 8 タプルの全-(x+1)
組合せで実施。k=2 タプルは K3227 の 2 因子補題の回帰になっている。

## ファイル

- `scripts/kfactor_crt_verify.py` — 本体。GF(2)[x] 演算・GF(2^M)
  (M = ord_N(2) ≤ 20) 原始多項式探索と log/antilog 表・minpoly・
  x^n+1 の cyclotomic 分解・CRT relabel・grid/tensor 構成・
  rank/membership はすべてスクリプト内実装。
- `outputs/kfactor_crt_verify.json` — 要約 + タプル別集計。
- `outputs/kfactor_crt_verify.log` — 実行ログ (ALL PASS・exit 0)。

## 再現

```
cd scripts
python3 kfactor_crt_verify.py   # ~17 秒・ALL PASS
```

標準ライブラリのみ (json, os, sys, time)。外部データ依存なし。

## エピステミック状態

補題 A_k・B_k は全称証明 (構成的・上記)。1712 組の検証は量化範囲
(互いに素奇数長 k タプル × 全生成多項式) への網羅的有限サンポートで、
全称主張の根拠は証明本文。E 帰着は K3223 の定義集合・次元への正確な
一致を有限側で確認。偶数因子 (K3225 側)・gcd≠1 境界は本項の範囲外。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
(repo checkout なし・慣例開示)。K 番号は仮番号扱い (AGENTS.md)。
