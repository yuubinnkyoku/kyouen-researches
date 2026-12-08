---
id: K1881
title: 交差サイズによる分割は coherent でない — fibre 数による細分の定量化と、H(3,4) ovoid の 40/160 の座標も群も使わない再導出
kind: proposition
status: computed
topics: [geometry, reconfiguration]
aliases: [intersection incoherence, fibre refinement, profile partition, 40/160 group-free, 交差サイズは完全でない]
relations:
- type: depends_on
  target: K1867
  note: H(3,4) 点側の 216/4320/200 と GQ(2,4) 線側の 216/72 を層として使う
- type: depends_on
  target: K1863
  note: W(3,4) の 272 と 120 を層として使う
- type: related
  target: K1879
  note: K1879 は PΓU(4,2) の軌道として 40 と 160 を分けた。本項目は群も座標も使わず、交差プロファイルだけで同じ 40/160 が出ることを示す。両者は独立な経路
- type: related
  target: K1820
  note: W(3,4) 120 ovoid 層の交差クラスが {1,5} で 2 クラスとも fibre 1、すなわち交差サイズについて regular である。これは K1820 の「1 本または q+1 本」の双対の q=4 の場合で、新規ではない
- type: related
  target: K1889
  note: "K1889 が orbital 数 r を厳密に与えた。fibre 数は r の下界である（同じ orbital の 2 元は G 同値なので p-vector が一致する）。5 層で両者は一致し、H(3,4) 7-cap 層は 194 ≤ 446、W(3,3) 7-cap 層は 64 ≤ 392 で狭義。本項の fibre 数は交差サイズが見える情報の不足を測る量としては正しいが、orbital 数そのものではない"
- type: related
  target: K1461
  note: doily のサイズ 3 極大 cap 20 個を K6 の star/triangle として持つ。本項目の 20 は同じ対象で、追加は不交差対の 90/100 の内訳と 180/20 の fibre 分裂
artifacts:
- path: research/experiments/cap-exchange-rigidity-20261209/run.py
  role: solver
  note: profile 一様性の判定と refine()（各交差クラスの pair 上の distinct p-vector 数 = fibre 数）。p^l_ij が well-defined な層では B_i と特性多項式も出す
- path: research/experiments/cap-exchange-rigidity-20261209/output/exchange.json
  role: data
  note: 9 層の profile、fibre 数、40/160 のプロファイル、内部最大交差
- path: research/experiments/cap-exchange-rigidity-20261209/test_exchange.py
  role: verifier
  note: 40/160 の分裂と内部最大交差 3/4/6 の検査、doily の 180/20、6 ovoid の pairwise 1 交差
- path: research/experiments/cap-exchange-rigidity-20261209/exchange.py
  role: solver
  note: 交差表・profile・特性多項式（Faddeev–LeVerrier、整数のみ）
- path: research/experiments/cap-exchange-rigidity-20261209/README.md
  role: source
  note: 定義・結果表・限界
---

# 交差サイズによる分割は coherent でない

## 定義

層 `C_k`（サイズ `k` の極大 cap 全体）について、`C` の交差プロファイルを
`n_j(C) = #{C' ≠ C : |C ∩ C'| = j}` とする。交差サイズ `j` の関係を `R_j` と書き、その
intersection number を

```
p^l_ij = #{C'' : |C ∩ C''| = i, |C' ∩ C''| = j}     （|C ∩ C'| = l を固定した C' に対して）
```

とする。`p^l_ij` が `R_l` の pair の取り方によらず定まるとき、層は交差サイズについて
**coherent**（交差正則）であると呼ぶ。

本項目の中心的な量は **fibre 数**である。クラス `l` の各 pair `(C, C')` に対して、上の `p` の
全成分を並べたベクトルを記録し、その distinct 数を数える。1 なら `p^l_ij` が well-defined、
2 以上なら交差サイズは pair を区別できていない。fibre 数は「交差サイズで見える情報」の不足を
直接測る。

## 結果 1（プロファイル一様性と 40/160 の再導出）

10 層のうち 9 層はプロファイルが全 cap で同一（一様）。唯一の例外が `H(3,4)` の 200 ovoid で、
プロファイルが 2 種類に分かれ **160 + 40** になる。

| 部 | cap 数 | プロファイル `n_j` |
|---|---:|---|
| 平面切断 | 40 | `{0:40, 1:27, 2:108, 3:12, 6:12}` |
| 残り | 160 | `{0:31, 1:81, 2:27, 3:30, 4:27, 6:3}` |

さらに 2 部は内部最大交差で内在的に区別できる。40 の内部最大交差は 3、160 の内部最大交差は 4、
間の pair は 6 まで届く。

これにより **Brouwer–Wilbrink の 40/160 分割が、座標も群も使わずに incidence の数え上げだけから
出る**。`K1867` は 40 を「Hermitian 平面による切断」として同定したが、その分割自体は
平面を持ち出さなくても交差プロファイルに現れている。`K1879` が `PΓU(4,2)` の軌道として出した
40/160 とは独立な経路であり、両者が一致する。

## 結果 2（coherence の失敗と fibre 数）

各層の fibre 数（クラス → distinct p-vector 数）。

| 盤 | `k` | cap 数 | fibre 数 | 交差正則か |
|---|---:|---:|---|---|
| doily 点 | 3 | 20 | `{0:2, 1:1}` | 否 |
| doily 点 | 5 | 6 | `{1:1}` | 是 |
| `H(3,4)` 点 | 5 | 216 | `{0:2, 1:3, 2:1}` | 否 |
| `H(3,4)` 点 | 7 | 4320 | `{0:34, 1:71, 2:51, 3:25, 4:8, 5:3, 6:1}` | 否（50 cap 標本の下界） |
| `H(3,4)` 点 | 9 | 200 | `{0:7, 1:2, 2:2, 3:3, 4:1, 6:2}` | 否 |
| `GQ(2,4)` 線 | 5 | 216 | `{0:4, 1:3, 2:1, 3:1}` | 否 |
| `GQ(2,4)` 線 | 6 | 72 | `{0:2, 1:1, 3:1}` | 否 |
| `W(3,4)` 点 | 5 | 272 | `{0:3, 1:1}` | 否 |
| `W(3,4)` 点 | 17 | 120 | `{1:1, 5:1}` | 是 |
| `W(3,3)` 点 | 7 | 2880 | `{0:12, 1:21, 2:13, 3:7, 4:5, 5:3, 6:2}` | 否 |

交差正則なのは 2 層だけである。`W(3,4)` の 120 ovoid は交差が 1 か 5 の 2 クラスで両方 fibre 1、
すなわち `p^l_ij` が well-defined で、その整数行列と特性多項式は `output/exchange.json` に
入っている（例 `[1, -45, -282]`、`[1, -72, 308]`。固有値は整数とは限らない）。
ただし 120 ovoid の交差が 1 か 5 という事実自体は `K1820` の双対の `q = 4` の言い換えであり、
新規ではない。doily の 6 ovoid は 1 クラス（全 pair がちょうど 1 点交差）で自明に正則。

## 結果 3（doily の 20 と 6）

* サイズ 3 の極大 cap 20 個は tricentric triad として既知（Saniga–Planat–Pracna–Havlíček,
  arXiv:0704.0495）。その 100 個の不交差無順序対のうち 10 個が例外で、20 個全体の完全マッチングを
  なす。これは同論文の「tricentric triad は complementary pair を作る」に対応する。本計算の追加は
  内訳 **90 対が 1 点交差、100 対が不交差、その 100 のうち 10 が例外**（ordered pair で 180 と 20）
  を明示した点だけである。
* サイズ 5 の極大 cap 6 個は **どの 2 つもちょうど 1 点で交わる**（15 対すべて検査）。doily が
  6 個の ovoid を持つことは Saniga–Szabó, arXiv:1905.08863 §3 で既知だが、pairwise 1 交差の
  明示は見つけられなかった。

## 結論

「交差サイズで cap を分類する」という自然な方針は、10 層中 8 層で well-defined でない。
fibre 数はその不足の大きさを与え、`H(3,4)` の 7-cap 層では最大 71 種に達する。
すなわち交差サイズは層の構造をほとんど見ておらず、分類には軌道（`K1879`）やより細かい不変量が
必要である。一方、200 ovoid の 40/160 のように、必要な細分がプロファイルに現れる場合もある。

## 限界

* 有限計算である。一般 `q` の主張ではない。
* `H(3,4)` の 7-cap 層の fibre 数は 50 cap 標本（両端とも標本内）の下界で、全数ではない。
* p^l_ij の well-defined 性のみを検査し、可換性 `p^l_ij = p^l_ji` は検査していない。
  したがって「交差正則」は可換アソシエーションスキームであることまでは主張しない。
* fibre が 2 種類以上あることは pair が複数軌道に分かれることを意味するが、fibre が 1 種類でも
  単一軌道とは限らない。
