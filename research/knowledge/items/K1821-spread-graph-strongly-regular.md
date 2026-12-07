---
id: K1821
title: "W(3,q) の spread は「ちょうど 1 本共有する」関係で強正則グラフを作る: q=3,5,7 の完全検証で SRG(36,20,10,12)・SRG(300,104,28,40)・SRG(1176,300,54,84) となり、パラメータは v=q²(q²−1)/2, k=(q−1)(q²+1), λ=(q−1)(q+2), μ=2q(q−1) の閉形式に一致する。固有値は k, q−1, −(q−1)² で、これはパラメータ式から恒等的に従う（多重度は q=7 で 1/1000/175）。パラメータ式自体は 3 点での観測で、一般 q の証明はない"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the spreads of W(3,q) form a strongly regular graph under sharing exactly one line"
- "SRG(36,20,10,12), SRG(300,104,28,40), SRG(1176,300,54,84) are realised by spreads of W(3,3), W(3,5), W(3,7)"
- "spread graph parameters v=q^2(q^2-1)/2, k=(q-1)(q^2+1), lambda=(q-1)(q+2), mu=2q(q-1)"
- "the spread graph has eigenvalues (q-1)(q^2+1), q-1 and -(q-1)^2"
- "the complement of the spread graph is also strongly regular"
relations:
- type: depends_on
  target: K1820
  note: "K1820 が spread の完全 census と「交差数は 1 か q+1 の 2 値だけ」を与える。本項はその 1 の側を隣接とするグラフが強正則であることを示す。census の数値（6/36/300/1176、交差数のヒストグラム）は K1820 のもので、本項はその上の構造だけを主張する。"
- type: related
  target: K1513
  note: "q=7 の spread の個数 1176 を独立に記録している。本項の 1176 頂点はこの数と一致する。"
- type: related
  target: K1716
  note: "q=3,5 で「互いに素な 2 本の spread は無い」を全数で記録している。本項は互いに素でないことを前提に、共有本数で 2 つの類に分けたときの両側がともに強正則グラフになることを述べる。"
artifacts:
- path: research/experiments/w37-2covers-20261209/output/srg_q7.json
  role: data
  note: "q=7: vertices 1176、degrees [300]、lambda_values [54]、mu_values [84]、strongly_regular true、parameters_match true。予測値 v=1176, k=300, λ=54, μ=84 と一致。"
- path: research/experiments/w37-2covers-20261209/output/srg_q5.json
  role: data
  note: "q=5: vertices 300、degrees [104]、lambda_values [28]、mu_values [40]、一致。"
- path: research/experiments/w37-2covers-20261209/output/srg_q3.json
  role: data
  note: "q=3: vertices 36、degrees [20]、lambda_values [10]、mu_values [12]、一致。"
- path: research/experiments/w37-2covers-20261209/run_all.py
  role: solver
  note: "srg_params(q, masks) が隣接（ちょうど 1 本共有）を 1176 ビットのビットマスクで作り、全頂点の次数と、隣接対・非隣接対それぞれの共通隣接数を数える。閉形式との一致を parameters_match として出力する。"
- path: research/experiments/w37-2covers-20261209/spread_census.py
  role: verifier
  note: "spread の完全列挙。本項の頂点集合の出所で、全数を尽くしていることを exhaustive フラグで報告する。"
scope: "q=3,5,7 の素数 q での完全検証。q=2 は 6 spread・全ペアがちょうど 1 本共有なので K6 になり、非隣接対が存在しないため μ は定義されない（退化）。パラメータの閉形式は 3 点での観測であり、一般 q の証明は与えない。SRG であること自体は全数を尽くした計算による。Q9.1（W(3,7) の点側 m=3）には触れない。"
---

## 主張

`W(3,q)` の spread 全体を頂点集合とし、2 つの spread が**ちょうど 1 本の直線を共有する**ときに隣接とする
グラフ `G_1` を考える。K1820 により交差数は `1` か `q+1` の 2 値しかないので、`G_1` の非隣接対は
「`q+1` 本共有する」対である。

**`G_1` は強正則グラフである（q=3,5,7 で全数検証）。**

| q | 頂点 `v` | 次数 `k` | `λ` | `μ` | パラメータ |
|---|---|---|---|---|---|
| 3 | 36 | 20 | 10 | 12 | SRG(36,20,10,12) |
| 5 | 300 | 104 | 28 | 40 | SRG(300,104,28,40) |
| 7 | **1176** | **300** | **54** | **84** | SRG(1176,300,54,84) |

3 点はすべて次の閉形式に一致する。

```
v = q²(q²−1)/2,   k = (q−1)(q²+1),   λ = (q−1)(q+2),   μ = 2q(q−1)
```

`q=7` は 1176 頂点・690900 対の全数検査。`q=2` は 6 頂点で全 15 対がちょうど 1 本共有なので `K_6` になり、
非隣接対が無いため `μ` は定義されない（退化。上の `k=5`, `μ=0` と整合する）。

## 固有値

SRG のパラメータ式から、`r+s = −(λ−μ)`, `rs = −(k−μ)` を確かめると

```
(λ−μ) = −(q−1)(q−2),  k−μ = (q−1)³
r = q−1,  s = −(q−1)²
```

が**恒等的に**成り立つ（`r+s = (q−1)−(q−1)² = −(q−1)(q−2)`、`rs = −(q−1)³`）。
つまり固有値は `k = (q−1)(q²+1)`, `q−1`, `−(q−1)²` である。多重度は
`m_r + m_s = v−1` と `k + r·m_r + s·m_s = 0` から

| q | 固有値 | 多重度 |
|---|---|---|
| 3 | 20, 2, −4 | 1, 20, 15 |
| 5 | 104, 4, −16 | 1, 234, 65 |
| 7 | 300, 6, −36 | 1, **1000**, **175** |

補グラフ（`q+1` 本共有）も強正則で、パラメータは
`(v, v−k−1, v−2−2k+μ, v−2k+λ)` = q=7 で `(1176, 875, 658, 630)`、q=5 で `(300, 195, 130, 120)`、
q=3 で `(36, 15, 6, 6)`。

## 方法

- 頂点集合は spread の**完全列挙**（K1820 と同じ列挙器、`exhaustive` を出力）。
- 各頂点の隣接集合を 1176 ビットの整数ビットマスクで持ち、共通隣接数は `popcount(nb[i] & nb[j])`。
  これで 1176² 対を現実的な時間で全数処理できる。
- 出力 `srg_qN.json` は `degrees`（全頂点の次数の集合）、`lambda_values`・`mu_values`
  （隣接対・非隣接対の共通隣接数の集合）、`strongly_regular`、`parameters_match` を含む。
  すべての値が単元集合になっていることが強正則性の証拠であり、`parameters_match` が閉形式との一致。

## 限界と注意

- **閉形式の証明はない。** `v, k, λ, μ` の式は q=3,5,7 の 3 点での観測である。SRG であること自体は
  各 q で全数を尽くした計算であり、パラメータの値も計算値である。
- 模型は素体限定なので `q=4, 8, 9` は未計算。
- `q=2` は `μ` が定義されない退化点なので、表から外して別扱いにしている。
- 固有値の閉形式 `q−1`, `−(q−1)²` はパラメータ式からの恒等式であり、パラメータ式が正しい q では
  自動的に成り立つ。したがって固有値の式は「パラメータ式と同じ強さ」しかない。
- Q9.1（`W(3,7)` の点側 m=3）には何も影響しない。本項は spread（= 直線側 m=1）の交差構造だけを扱う。
