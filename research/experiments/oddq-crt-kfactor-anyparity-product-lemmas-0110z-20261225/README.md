# oddq-crt-kfactor-anyparity-product-lemmas (0110z fastlane, 2026-12-25)

対象: CRT 積フレームワークの (因子数) × (パリティ) 行列の残る角
「**k≥2 因子・任意パリティ**」の完成。K3227 (2 因子・奇数)・
K3225 (2 因子・E 因子・任意パリティ)・K3229 (k 因子・奇数) に続き、
互いに素な長さ (偶数含む) の k 個の cyclic 符号の grid 積・
テンソル積について、**任意パリティで成立する部分** (cyclic 性・
gcd 閉形式・テンソル次元) の定理化と、**奇数限定の K3229 dim 公式が
混合パリティで偽になる境界**の確定、E_2 コラプス閉形式
(K3225 の E_2×E_n 公式の一般化) の 3 本。

## 補題 A' (grid 積・任意パリティ) — proved

**n_1, ..., n_k を互いに素 (偶数可)・N = ∏ n_r とする。C_r =
cyclic_{n_r}(g_r) (g_r | x^{n_r}+1・モニック) に対し、grid 符号**

  G = { x(i_1..i_k) = ⊕_r a_r(i_r) : a_r ∈ C_r }

**は CRT relabel で長さ N の cyclic 符号であり、生成多項式は**

  g_G = gcd( g_1·h_1, ..., g_k·h_k, x^N+1 ),  h_r = (x^N+1)/(x^{n_r}+1)

**で与えられる (dim G = N − deg g_G・パリティ不問)。**

証明 (K3229 の証明から奇数性だけを除去):
1. GF(2) では (y+1)·Σ_{m<q} y^m = y^q+1 が **q の偶奇によらず**
   成立するので、lift_r(a)(x) = a(x)·h_r(x) が任意パリティで厳密に
   成立する (指数 i + m·n_r が剰余類 {t ≡ i mod n_r} を 1 回ずつ
   被覆するのは n_r | N から従う)。
2. relabel 後の grid = イデアル (g_1h_1) + ... + (g_kh_k) = (gcd) の
   剰余環 F_2[x]/(x^N+1) での像。d | x^N+1 のとき (d) の像は
   F_2 次元 N − deg d (repeated root でも可)。
3. cyclic 性は対角シフト (奇数性不要)。

## 補題 B' (テンソル積・任意パリティ) — proved

T = ⊗_r C_r は同じ CRT relabel で cyclic で **dim T = ∏_r dim C_r**
(平坦性の単射・対角シフトの rank-1 保存・いずれも奇数性不要)。

## 境界: K3229 dim 公式は奇数限定 (反例つき)

K3229 の dim 公式 dim G = Σdim_r − (k−1) + Σe_r − ∏e_r の証明は
零点計数 (x^N+1 の squarefree 性 = N 奇) を使う。混合パリティでは
**公式は偽になる**。明示反例 (本キットで直接 rank 計算により検証):

  grid( cyclic_3(x²+x+1), cyclic_4((x+1)²) ):
  公式値 1+2−1+0+1−0 = 3・実測 dim = 2・
  g_G = 0x555 = (x+1)²(x²+x+1)⁴ (deg 10・N=12)。

(機構: x^12+1 = (x³+1)⁴ の repeated root で h 因子の零点計数が
ずれる。cyclic_3(x²+x+1) = {000, 111} が定数語を含み、collift 側の
定数語 1111 と lift が衝突して次元が 1 落ちる。)
逆に「偶然一致」も多い (後述 512/720)。公式の有効範囲は N 奇
(K3229) に確定し、偶因子を含む場合は gcd 閉形式から次元を計算する。

## 系: E_2 コラプス閉形式 (K3225 の E_2×E_n を一般化) — proved

長さ 2 の因子が E_2 = cyclic_2(x+1) のとき、E_2 座標はスライス上
定数なので grid(E_2, rest) = D(grid(rest) + span{1}) (D は倍化写像
D(u)(t) = u(t mod N_r)・D(u)(x) = u(x)(x^{N_r}+1)・N_r = N/2)。
grid(rest) = cyclic_{N_r}(g_rest) (補題 A' の閉形式・k=1 は因子自身)
なので、grid(rest)+span{1} = cyclic_{N_r}(gcd(g_rest, (x^{N_r}+1)/(x+1)))
であり、

  **grid(E_2, rest) = cyclic_{2N_r}( (x^{N_r}+1) ·
     gcd(g_rest, (x^{N_r}+1)/(x+1)) )**

単一奇因子 E_n では K3225 の E_2×E_n 公式に正確に帰着:
n 奇 → スライス = E_n + span{1} = 全体 → g = x^n+1 [2n,n]・
n 偶 → 1_n ∈ E_n → スライス = E_n → g = (x^n+1)(x+1) [2n,n−1]。
零符号因子 cyclic_2(x²+1) でも同様に
grid(zero_2, rest) = cyclic_{2N_r}(g_rest·(x^{N_r}+1))。

## 検証 (computed・有限・全生成多項式組合せで網羅)

10 混合パリティタプル (各タプル偶因子 1 個・互いに素):
(3,2)・(5,2)・(7,2)・(9,2)・(5,4)・(3,4)・(3,2,5)・(3,2,7)・
(5,4,3)・(3,2,5,7) の全生成多項式組合せ 720 組 (零符号・全符号
を含む) で:

| 検査 | 内容 | 結果 |
|---|---|---|
| Ap1 | grid 基底語の shift が span 内 (直接 membership) | 720/720 |
| Ap2 | g_G 閉形式: 全基底語が gcd の倍数・deg gcd = N−rank | 720/720 |
| Bp1 | tensor 基底語の shift が span 内 | 720/720 |
| Bp2 | dim T = ∏dim_r・g_T = gcd(x^N+1, 基底語) | 720/720 |
| E2c | E_2 コラプス閉形式 vs 直接 gA (全 E_2 組合せ) | 200/200 |
| Z2c | zero-2 コラプス閉形式 vs 直接 gA | 200/200 |
| 境界 | K3229 dim 公式の一致/不一致を記録 | 512/720 一致・208 不一致 |

境界反例 (3, x²+x+1)×(4, (x+1)²) は dim 2 ≠ 公式 3 として
assert で検証済み。不一致率はタプルの因子構造に依存
((3,2): 2/12・(5,4,3): 36/80・(3,2,5,7): 112/384)。

## ファイル

- `scripts/kfactor_anyparity_verify.py` — 本体。GF(2)[x] 演算・
  trial 約数列挙・CRT relabel・grid/tensor 構成・rank/membership・
  コラプス閉形式はすべてスクリプト内実装。
- `outputs/kfactor_anyparity_verify.json` — 要約 + タプル別集計
  (不一致数含む) + 境界反例。
- `outputs/kfactor_anyparity_verify.log` — 実行ログ (ALL PASS・exit 0)。

## 再現

```
cd scripts
python3 kfactor_anyparity_verify.py   # <1 秒・ALL PASS
```

標準ライブラリのみ (json, os, sys, time)。外部データ依存なし。

## エピステミック状態

補題 A'・B'・E_2 コラプスは全称証明 (構成的・本文)。720 組の検証は
量化範囲への網羅的有限サンポート。K3229 dim 公式の混合パリティ
での不一致 (208/720) は有限観察だが、明示反例 1 個で「任意パリティ
では成り立たない」ことが確定 (全称否定の根拠は反例)。gcd≠1 境界
(K3223 の E_3×E_3 非cyclic) は本項の範囲外。11×11 空盤は UNKNOWN
不変・verdicts 不消費・check.py/build.py 未実施 (repo checkout なし・
慣例開示)。K 番号は仮番号扱い (AGENTS.md)。
