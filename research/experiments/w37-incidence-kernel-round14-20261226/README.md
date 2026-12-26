# w37-incidence-kernel-round14-20261226

Round14: W(3,7) point-line incidence matrix A（400点×400直線）の右kernelと、
明示1621個の有効2-cover差分tradeが張る部分空間を比較したroot独立計算。
Muse round14「isotypic complement outside known span」の検証。

## 計算

- A[p,l]=1 iff point p lies on line l、整数400×400。
- 明示pool1621 masksはtracked
  `w37-m2-hybrids-round13-20261226/among186/pools.json.gz`（A186+B1428+E7）。
- base mask m0に対し161? 実際は残り1620 masksの差ベクトル
  D_i[l] = 1_{m0(l)=1,m_i(l)=0} − 1_{m0(l)=0,m_i(l)=1} ∈{−1,0,1}。
  各有効2-cover差分は整数tradeなので A D^T=0。
- 各素数 p∈{2,3,5,7,11,13,1000003} でmod p Gaussian eliminationにより
  rank(A), rank(D), rank([A;D])を計算し、`kernel_span.json`に保存。

## 結果（全7素数で同一）

| p | rank A | nullity A | rank D | rank stacked | A D^T=0 | nullity−rankD |
|---:|---:|---:|---:|---:|---|---:|
|2|225|175|175|351|true|0|
|3|225|175|175|400|true|0|
|5|225|175|175|400|true|0|
|7|225|175|175|260|true|0|
|11|225|175|175|400|true|0|
|13|225|175|175|400|true|0|
|1000003|225|175|175|400|true|0|

**全ての素数で rank A=225、右kernel次元175、rank D=175、Dはkernel全体を張る。**

## Q上の厳密帰結

- mod p rank A=225 ⇒ ある225×225 minorの行列式がpで割れない ⇒ 整数行列式≠0
  ⇒ rank_Q A≥225。一方 Dは175本の整数ベクトルでmod p rank175 ⇒ Q上独立、
  かつ A D^T=0 ⇒ 右kernel_Q次元≥175 ⇒ rank_Q A≤400−175=225。
  よって **rank_Q A=225、dim_Q ker A=175**。
- Dの175独立rowはker_Q Aの基底。**明示1621個の差分tradeは点–直線incidence
  行列の有理右kernel全体を張る**。Muse提案のisotypic complementはK/S=0で、
  既知orbit差分のspanの外にある線形trade方向は存在しない。
- F2,F3,F5,F7,F11,F13,F1,000,003でも同じkernel span。F7のstacked rank260は
  特異幾何によるものだが、D rank175=右kernel次元でspanはfull。
- 注意: これは線形spanの事実。整数ラティス指数、すべての{0,1}2coversが既知
  orbit内であること、新しい非線形構成の非存在は意味しない。しかし任意の
  balanced trade tは有理係数で既知差分の線形結合として書ける。

## ファイル

- `kernel_span.json`: 素数別rank結果。
- `kernel_span.log`: 実行ログ・elapsed。
