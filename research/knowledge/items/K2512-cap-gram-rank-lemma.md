---
id: K2512
title: "cap の Gram 行列の階数は span の根基商の次元に等しい（Rank Lemma）: rank G_S = dim U − dim rad U、還元 S → PG(U/rad U) は単射。系として rank は斜交型では必ず偶数・エルミート型では 3 が現れ、|S| >= q+2 なら span は全体で rank はちょうど 4。3 次元退化層（根基 1 次元）を C(q+1,k) q^k で数える素朴な公式は誤りで、doily では 120 対 60、W(3,3) では 4320 対 2880 になる"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- Rank Lemma for caps of a rank-2 polar space
- rank of the Gram matrix of a cap equals the rank of its span modulo the radical
- the reduction of a cap to PG(span / radical) is injective
- the Gram rank is even for symplectic and can be 3 for Hermitian
- the naive C(q+1,k) q^k fibre count over-counts
- cap の Gram 階数と根基商
- 素朴なファイバー数え上げの反例
relations:
- type: related
  target: K1643
  note: "K1643 定理 A(1) は接平面 p^⊥ の根基が 1 次元で p^⊥/⟨p⟩ が非退化 2 次元（点 q+1 個）であることを与える。本項の『3 次元・根基 1 次元』層はその層そのもので、本項は任意の cap に対する一般形（rank G_S = dim U − dim rad U と単射性）と、その層の数え上げが素朴公式からどれだけずれるかを加える"
- type: related
  target: K1865
  note: "系『サイズ q+2 以上の cap は 4 次元全体に張る』は K1865 が既に述べている。本項はそれを結果ではなくゲートとして使い、行列側の形（rank G_S = 4 ちょうど）を加える。K1865 自身が『span 次元や平面との交わりを使う必要がある』と書いた道具立ての一般形が本項"
- type: related
  target: K2175
  note: "span 署名（span 次元と非等方性）を W(5,q) で使ったのが K2175。本項はその一般形と証明、および K2175 が扱わなかった退化層（根基が 0 でない層）の国勢を与える"
- type: related
  target: K2502
  note: "面の交わり欠損 2,4,6,6 と極大 cap 26/288/2970/4736 は K2502 が既に測っている。本項の driver は盤を形式から作り直して同じ数値に独立に到達し、それを外部ゲートとして使う（結果として主張しない）"
- type: related
  target: K2111
  note: "K2111 は Δ(H(3,4)) の H_4 = Z^387・H_5 = Z^24・H_6 = Z を与える。cap 複体そのものは torsion-free であり、torsion は C^G 側（K2115・K2468）の現象。本項の国勢は torsion を説明しない"
artifacts:
- path: research/experiments/w3q-cap-span-20261216/capspan.py
  role: solver
  note: "4 盤を形式から構成（斜交・エルミート・双対）。rref・体上の rank・cap 全数え・span と根基商の次元・Gram 階数・極大 cap・交わりヒストグラム。双対盤の直線は primal の点の star であって極大クリークではない（後者は dual(H(3,4)) で 73 本になる）"
- path: research/experiments/w3q-cap-span-20261216/run.py
  role: solver
  note: "44 ゲート。4 盤の公表スペクトルと直線数、K2502 の欠損数値、K1643 の接平面の構造、Rank Lemma の全数検査、系の全数検査、素朴ファイバー公式との比較を同じ pipeline で回す"
- path: research/experiments/w3q-cap-span-20261216/output/capspan.json
  role: data
  note: "盤ごとの点・直線・スペクトル・span 国勢・ファイバー比較・交わりヒストグラム・全ゲート"
- path: research/experiments/w3q-cap-span-20261216/test_capspan.py
  role: verifier
  note: "17 tests。GF(4) の共役と積、エルミート形式の共役対称性、斜交形式の交代性、4 盤の点数と直線数、公表スペクトル、直線が 1 点で交わること、双対の直線が star である回帰、Rank Lemma の全数一致、5-cap の階数 4、系、斜交で階数が偶数・エルミートで奇数が出ること、素朴公式の 2 倍過大、非等方 2-空間の個数、エルミート 3-空間の非退化性、極大 cap と最大 cap の区別"
- path: research/experiments/w3q-cap-span-20261216/README.md
  role: data
  note: "artifact から生成。表はすべて output/capspan.json から作る"
- path: research/experiments/w3q-cap-span-20261216/brief.md
  role: log
  note: "監査前の主張。opencode の両モデルが free quota 枯渇で起動しなかったため、外部監査は受けていない"
scope: 位数 (2,2)・(2,4)・(3,3)・(4,2) の 4 盤の cap 複体。斜交型 W(3,q) とエルミート型 H(3,q²) とその後者を双対に取った盤。
---

## 主張

`V` を 4 次元ベクトル空間、`<.,.>` を非退化な斜交形式またはエルミート形式とし、点を
1 次元部分空間（エルミート型では等方なものだけ）とする。このとき 2 点 `p, q` が共線で
あることは `<p,q> = 0` と同値である。したがって点集合 `S` が cap であることは、Gram
行列 `G_S = (<s_i,s_j>)` のすべての非対角成分が非零であることと同値である。

`U = span S`、`R = rad(U) = U cap U^perp` とすると

    rank G_S = dim U − dim R = dim(U/R).

**証明.** `G_S` は `U` 上の制限形式を、`U` を張る集合 `S` で書いた行列である。基底に
取り替えても階数は変わらないので `rank G_S = rank G_U`。非退化形式の階数は空間の次元
から根基の次元を引いたものであるから `rank G_U = dim U − dim rad(U)`。□

**単射性.** `s, s' in S` が `U/R` で同じ像を持つなら `s' = lambda s + r`（`r in R`）と
書けて `<s,s'> = lambda <s,s> + <s,r> = 0 + 0 = 0`（斜交型では `<s,s> = 0`、エルミート型
では `S` の点が等方だから `<s,s> = 0`）。これは `s != s'` と cap 性に反する。よって
`S → PG(U/R)` は単射で、`|S|` は `PG(U/R)` の点数の以下。□

## 系

1. `rank G_S` は斜交型では必ず偶数（交代形式の階数は偶数）。エルミート型では奇数に
   なりうる。実測で `H(3,4)` は span 3 次元・階数 3 の層を持ち、斜交 2 盤は持たない。
2. `U/R` が 2 次元なら `|S| <= q+1`。よって `|S| >= q+2` なら `U = V` かつ
   `rank G_S = 4` ちょうど。前半は `K1865` が既に述べている。本項は後半（行列側）を
   加え、両方を全数ゲートにする。

## 素朴なファイバー公式は誤り

`U` が 3 次元で根基が `R = ⟨p⟩` のとき（`K1643` 定理 A(1) の接平面 `p^perp`）、
`PG(U)` を `PG(U/R) = PG(1,q)` 上のファイバーに切ると各ファイバーは `q` 個のアフィン点
を持つ。ここから「`C(q+1,k) q^k` 個の k-cap が `U` を張る」が出そうに見えるが**誤り**で
ある。ファイバーの選び方が `R` を含む保証はなく、そのとき span は `U` ではなく `R` の
2 次元補空間になる。

実測（`output/capspan.json`）:

| 盤 | 3 次元層の個数 | k | 素朴公式/層 | 実測/層 | 素朴合計 | 実測合計 |
|---|---|---|---|---|---|---|
| doily | 15 | 2 | 12 | 0 | 180 | 0 |
| doily | 15 | 3 | 8 | 4 | 120 | 60 |
| W(3,3) | 40 | 2 | 54 | 0 | 2160 | 0 |
| W(3,3) | 40 | 3 | 108 | 72 | 4320 | 2880 |
| W(3,3) | 40 | 4 | 81 | 72 | 3240 | 2880 |

`k = 2` では公式は質的にも誤り（2-cap の span は定義により 2 次元）。`k = 3`・`k = 4`
では過大の率が一定でない（`W(3,3)` で 3/2 と 9/8）ので、単純な補正因子でも救えない。

## 検証

`run.py` の 44 ゲートが 0 失敗。内訳は 4 盤の公表スペクトルと直線数（外部）、`K2502` の
欠損数値（外部）、`K1643` の接平面の構造（外部）、Rank Lemma の全数一致、系の全数一致、
素朴公式との比較。`test_capspan.py` は 17 tests。`mutate.py` は 6 変異体を全て kill し、
無変異の対照が通ることを確認する。artifact の sha256 は README に載る。

## 限界

- 本項は torsion を説明しない。cap 複体そのものは `K2111` により torsion-free で、
  `Z/30`・`Z/9`・`Z/6` は群固定複体 `C^G` 側（`K2115`・`K2468`）に出る。以前の引き継ぎに
  あった「cap 複体の torsion を説明する」という設定は前提が誤りだったので、問いを
  `C^G` に置き直した。本項はそれを解いていない。
- 面の交わり欠損（極大 cap 26/288/2970/4736、最大共通点 2/4/6/6、2 点以上を共有する対
  60/11520/1438560/3247440）は `K2502` が先に公表している。本項は独立実装で同じ数値に
  到達しただけで、結果として主張しない。
- 盤は 4 つ。`Q(4,3)`・`W(3,4)`・`W(3,5)` は扱っていない（`Q(4,3)` は直交点集合が
  双対盤と一致しないので別の構成が要る）。
