---
id: K2510
title: "整数行列 A が Q 上対角化可能で固有値が相異なる整数 lambda_i（重複度 n_i）のとき、f(A) の Smith 不変量は判別式 D = prod_{i<j}(lambda_i - lambda_j) の外側では Z[x]/(m_A) 上の加群の分解で完全に決まる: p ∤ D なら coker f(A) (x) Z_(p) = (+)_i (Z/p^{v_p(f(lambda_i))} Z)^{n_i}。正則グラフの Laplacian では k - lambda_i が必ず D を割るので、臨界群のすべての素数は判別式素数であり、この定理は sandpile の Smith 計算を近道できない"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "the Smith form of f(A) is arithmetic in the order Z[x]/(m_A)"
- "away from the discriminant, the p-primary part of coker f(A) is a direct sum of copies of Z/p^{v_p(f(lambda_i))}"
- "the critical-prime bound of the incidence matrix is the discriminant of Z[x]/(m_A), not a three-eigenvalue accident"
- "every torsion prime of the critical group of a regular graph is a discriminant prime, so the splitting theorem never applies to it"
- "判別式の外では Smith 不変量は固有値と重複度で決まる"
- "判別式素数"
- "臨界群は近道できない"
relations:
- type: generalizes
  target: K2488
  note: "K2488 は臨界群で p が割る不変因子の本数 #{i : p | d_i} = nullity_{F_p}(L) - 1 を示した。本項は任意の f と任意の固有値個数で、p ∤ D なら本数だけでなく p べきの多重度まで与える。さらに生の mod p 退化次数ではなく rank - rank_p を使う（M が kernel を持つと nullity_{F_p} は自由部分を含むので K2488 の形は reduced Laplacian 用である）"
- type: extends
  target: K2498
  note: "K2498 は接続行列の Smith 不変量に現れうる素因子が (s+1)(t+1)(s+t)(st+1) に限ると示した。本項はその 4 因子がちょうど点グラフの順序 Z[x]/(m_A) の判別式 (k-r)(k-f)(r-f) であることを示す。つまり 3 固有値であることも Gram 行列であることも本質でなく、判定法は判別式の言い換えだった"
- type: related
  target: K2489
  note: "同じ 4 盤の点グラフの臨界群。本項はその群を判別式つきで再計算し、D の外側に素数が無いこと（p ∤ D では torsion が無いこと）を確かめる。K2489 の群の値はそのまま使い、書き換えない"
- type: related
  target: K2501
  note: "同じ round 120。K2501 は線型複体のホモロジー、本項は同じ盤の Laplacian の Smith 標準形で、対象も手法も別。共通するのは「盤の不変量が (s,t) と判別式でどこまで決まるか」という問い"
artifacts:
- path: research/experiments/w3q-order-splitting-20261217/splitting.py
  role: solver
  note: "定理の判定器。eigenstructure_certificate が「相異なる整数固有値」の仮定を証明書化し（最小多項式が消えることと幾何的重複度）、p_valuations が Z_(p) 上の鎖環消去で Smith 対角の p 付値を返し、invariant_factors が付値から不変因子を再構成する（Z/p^12 で打ち切り）"
- path: research/experiments/w3q-order-splitting-20261217/run.py
  role: verifier
  note: "900 ゲート、0 失敗。288 セル（12 隣接行列 × 3 多項式 + 8 Laplacian）、うち定理の適用範囲 237、非自明 26、範囲外 51、範囲外での不一致 18。4 盤の臨界群、K_n・C_4・K_5・Q_3 の較正、K_2 と doily の鋭さの証人。出力は canonical JSON で 2 回 byte 一致（sha256 99aec99fd507e266bb3c7815cf3767aa941d2ff41c6115675ca1bdc8a0873acc）"
- path: research/experiments/w3q-order-splitting-20261217/output/splitting.json
  role: data
  note: "全セル・盤表・較正・鋭さの証人・ゲート内訳"
- path: research/experiments/w3q-order-splitting-20261217/test_splitting.py
  role: verifier
  note: "21 テスト。付値の上限、rank の Q と mod p の食い違い（det=2 の 2x2）、certificate が偽の重複度と偽の固有値を落とすこと、C_4 の x^2+1 と K_5 の x^2+1 が定理の範囲で一致すること、K_2 が範囲外で外れること、doily の臨界群、不変因子が corpus の独立な Smith と 25 個の乱数行列で一致すること"
- path: research/experiments/w3q-order-splitting-20261217/mutate.py
  role: verifier
  note: "6 変異、6 捕捉、生存 0。判別式の因子落とし、重複度の無視、付値の打ち切り不足、0 付値の混入、certificate の常時 true、rank の常時全階数"
---
## 主張

`A` を整数 `n x n` 行列で `Q` 上対角化可能、相異なる整数固有値 `lambda_1..lambda_r`、重複度 `n_i`
（よって最小多項式 `m_A = prod (x - lambda_i)` は平方自由で固有多項式は `prod (x - lambda_i)^{n_i}`）
とする。`O = Z[x]/(m_A)` とおき

    D = prod_{i<j} (lambda_i - lambda_j)        （順序 O の判別式）

**(1) 局所分解.** `p ∤ D` なら `x - lambda_i` は `Z_(p)[x]` で互いに素、よって CRT で
`O_(p) = prod_i Z_(p)`。`Z^n` は `O` 上加群として torsion-free で各因子上の階数 `n_i` だから、
離散付値環の積上の有限生成 torsion-free 加群は各因子で自由。ゆえに

    coker f(A) (x) Z_(p) = (+)_i ( Z / p^{v_p(f(lambda_i))} Z )^{n_i} .

`f(lambda_i) = 0` の因子は自由部分なので torsion を持たない（個数は `f(A)` の退化次数に一致する）。

**(2) 系（本数）.** `p ∤ D` で `p^j` が割る不変因子の本数は `sum_i n_i [v_p(f(lambda_i)) >= j]`。
`j = 1` が K2488 の本数公式の一般形で、ただし生の mod p 退化次数ではなく `rank - rank_p` を使う
（`M` が kernel を持つと `nullity_{F_p}` は自由部分を含むので、K2488 の形は reduced Laplacian 用）。

**(3) 系（判別式素数）.** 正則グラフの Laplacian `L` は `f(x) = k - x`、`lambda_1 = k` だから
`f(lambda_i) = k - lambda_i = lambda_1 - lambda_i` は `D` の因子そのものである。したがって
**臨界群に現れる素数はすべて判別式素数**で、定理の適用範囲（`p ∤ D`）に入る素数は存在しない。
sandpile の Smith 標準形はこの定理では近道できない。

**(4) 盤の場合.** `GQ(s,t)` の点グラフは固有値 `k = s(t+1)`, `r = s-1`, `f = -(t+1)` で、
Laplacian の固有値は `0, st+1, (s+1)(t+1)`。`D = (st+1)(s+1)(t+1)(s+t)` はこの 2 つの非零固有値を
因子に持つ。よって 4 盤すべてで「判別式の外側に素数は無い」。

## 結果

表は artifact から生成した（重複度は固有多項式の指数）。

| 盤 | (s,t) | Laplacian 固有値 | 重複度 | 判別式 | 臨界群（不変因子 > 1） |
|:--|:--|:--|:--|:--|:--|
| doily | (2,2) | 0, 5, 9 | 1, 9, 5 | −180 = 2²·3²·5 | 5,5,5,15,45,45,45,45 |
| GQ(2,4) | (2,4) | 0, 9, 15 | 1, 20, 6 | −810 = 2·3⁴·5 | 9(×13), 45, 135(×5) |
| W(3,3) | (3,3) | 0, 10, 16 | 1, 24, 15 | −960 = 2⁶·3·5 | 10(×8), 40, 160(×14) |
| H(3,4) | (4,2) | 0, 9, 15 | 1, 20, 24 | −810 = 2·3⁴·5 | 3(×6), 15(×4), 45(×5), 135(×14) |

- doily の群は corpus の独立な Smith 実装（`w3q-coinvariant-integral-20261211/integral.py`）の
  `[5,5,5,15,45,45,45,45]` と一致する。本項の付値経由の再構成はその実装とは別経路。
- 掃引は 288 セル。定理の適用範囲 237、うち非自明（予測が空でない）26。範囲外 51 のうち 18 で
  予測が実際と食い違う。**仮定は空でない**。
- 鋭さの最小証人 `K_2`: `L = [[1,-1],[-1,1]]`、固有値 `0,2`、`D = -2`。`p = 2` で予測は `[1]`、
  実際の臨界群は自明（`[]`）。判別式が仮定を支えていることの最小例。
- 盤での食い違い: doily `p = 3`（`3 | 180`）で予測 `[2,2,2,2,2]`、実際 `[1,2,2,2,2]`
  （`15 = 3·5` の因子が 3 を 1 つだけ寄与する）。予測は 5 個の `3²` を言うが、実際は `3²` が 4 個。

## 限界

- `p | D` では何も言わない。そこに余分な torsion が住む。上の 18 の食い違いはすべてその側で、
  否定的な主張ではなく「定理の外」の記録である。
- 仮定は「相異なる**整数**固有値」。無理数固有値や非対角化可能な場合は対象外。
- 付値は `p^12` で打ち切る。12 以上の付値を持つ不変因子は区別しない（盤と掃引では現れない）。
- 盤の臨界群は付値からの再構成で、`prod d_i = 位数` をゲートにしてあるが、群そのものを
  独立に数えたわけではない。doily だけは corpus の別実装と一致を確認した。
- `GQ(s,t)` の点グラフが 3 固有値であることは K2488/K2498 の前提をそのまま使う。本項で導いていない。
- 定理の代数的中身（DVR 上の CRT と自由性）は標準的であって新規ではない。本項の寄与は
  (i) 判定法が判別式の言い換えであること、(ii) 正則グラフでは適用範囲が空になるという否定的系、
  (iii) 盤 4 つの臨界群を判別式つきで与えたこと、の 3 点である。
