---
id: K2513
title: "cap を (span 次元, Gram 階数) で層別した国勢: 4 盤の全 cap が 1x0・2x2・3x2・4x4 に落ち、エルミート盤 H(3,4) だけが 3x3 層（span 3・階数 3、18,160 個）を持つ。各盤で層の和は公表 f-vector の総面数に一致し（191・2,763・40,054・102,125）、最大 cap 層はすべて 4x4 に入る"
kind: computation
status: computed
topics: [geometry]
aliases:
- the (span dimension, Gram rank) census of the cap complexes
- H(3,4) has a rank-3 stratum and no symplectic board can
- every maximum cap spans the whole space
- cap の span 別国勢
- エルミート盤だけが階数 3 の層を持つ
relations:
- type: depends_on
  target: K2512
  note: "層の意味は Rank Lemma（rank G_S = dim U − dim rad U）。本項はその層の個数を 4 盤で全数えする"
- type: verifies
  target: K2502
  note: "極大 cap 26/288/2970/4736、最大共通点 2/4/6/6、2 点以上を共有する対 60/11520/1438560/3247440 を、盤を形式から作り直す独立実装で再現する。数値は K2502 のもので、本項は結果として主張しない"
- type: related
  target: K1867
  note: "K1867 は H(3,4) の ovoid 200 個の span 次元を {3: 40, 4: 160} と記録する。本項の 3x3 層の k=9 行 40 と 4x4 層の k=9 行 160 がその 2 値であり、本項は ovoid に限らず全 cap を層別する"
- type: related
  target: K2175
  note: "span 署名を W(5,q) で使った先行。本項は同じ署名を 4 盤の全サイズに広げ、退化層（根基が 0 でない層）を含める"
- type: related
  target: K2111
  note: "cap 複体そのものは torsion-free（H_4 = Z^387 等）。本項の国勢は torsion の説明ではない"
artifacts:
- path: research/experiments/w3q-cap-span-20261216/output/capspan.json
  role: data
  note: "census キーに各盤の (span 次元)x(Gram 階数) ごとのサイズ別個数。README.md の表はこのファイルから生成する"
- path: research/experiments/w3q-cap-span-20261216/run.py
  role: solver
  note: "44 ゲート。層の和が公表総面数に一致することを含む"
- path: research/experiments/w3q-cap-span-20261216/capspan.py
  role: solver
  note: "span 次元・根基次元・Gram 階数の算出と cap 全数え"
- path: research/experiments/w3q-cap-span-20261216/test_capspan.py
  role: verifier
  note: "17 tests。斜交盤の階数が常に偶数であること、エルミート盤に階数 3 の層が存在すること、非等方 2-空間の個数を独立に検査する"
scope: doily・GQ(2,4)・W(3,3)・H(3,4) の 4 盤の全 cap。GQ(2,4) は H(3,4) の双対なので形式を持たず、層別の対象外（スペクトルと面の交わりだけ測る）。
---

## 国勢

`output/capspan.json` の `census` をそのまま読む。各行は「span 次元 x Gram 階数」で、
「サイズ: 個数」を並べる。

| 盤 | span x 階数 | 個数 | サイズ別 |
|---|---|---|---|
| doily | 1x0 | 15 | 1:15 |
| doily | 2x2 | 80 | 2:60, 3:20 |
| doily | 3x2 | 60 | 3:60 |
| doily | 4x4 | 36 | 4:30, 5:6 |
| W(3,3) | 1x0 | 40 | 1:40 |
| W(3,3) | 2x2 | 990 | 2:540, 3:360, 4:90 |
| W(3,3) | 3x2 | 5,760 | 3:2,880, 4:2,880 |
| W(3,3) | 4x4 | 33,264 | 4:6,480, 5:13,824, 6:10,080, 7:2,880 |
| H(3,4) | 1x0 | 45 | 1:45 |
| H(3,4) | 2x2 | 960 | 2:720, 3:240 |
| H(3,4) | 3x2 | 2,160 | 3:2,160 |
| H(3,4) | 3x3 | 18,160 | 3:2,880, 4:5,040, 5:5,040, 6:3,360, 7:1,440, 8:360, 9:40 |
| H(3,4) | 4x4 | 80,800 | 4:14,040, 5:29,160, 6:25,920, 7:10,080, 8:1,440, 9:160 |

層の和は公表総面数に一致する（doily 191、W(3,3) 40,054、H(3,4) 102,125）。これは
ゲートであって結果ではない。

## 読み方

- **`2x2` 層は「非等方 2-空間の中の任意の部分集合」。** 非等方 2-空間では相異なる 2 点が
  必ず非直交なので、サイズ 2 以上の任意の部分集合が cap になる。したがって個数は
  `(非等方 2-空間の数) x C(q+1,k)` で、`W(3,3)` では `90 x 6 = 540`（k=2）、
  `90 x 4 = 360`（k=3）、`90 x 1 = 90`（k=4）と一致する。90 はガウス二項
  `[4 choose 2]_3 = 130` から直線 40 を引いた数。
- **`3x2` 層は接平面 `p^perp`（根基 1 次元）。** `K1643` 定理 A(1) の層。ここが
  `K2512` の「素朴なファイバー公式」が破れる場所である。
- **`3x3` 層はエルミート盤だけ。** 交代形式の階数は偶数なので斜交盤には出ない。
  `H(3,4)` では非退化な 3 次元部分空間が存在し、そこに 9-cap まで入る。ovoid 200 個の
  span は `K1867` の {3: 40, 4: 160} と一致する（3x3 層の k=9 が 40、4x4 層の k=9 が
  160）。
- **最大 cap は必ず `4x4`。** `K1865` の系（`|S| >= q+2` なら全体に張る）の帰結で、
  国勢でもその通りになる。
- **極大 cap は最大 cap よりずっと多い。** doily 26 対 6、`H(3,4)` 4,736 対 200。
  面（= 極大 cap）の大半は最大でない。数値自体は `K2502` のもの。

## 検証

`run.py` の 44 ゲートが 0 失敗、`test_capspan.py` は 17 tests。`mutate.py` は 6 変異体を
すべて kill する。層の和の一致はゲートに入れてある。

## 限界

- `GQ(2,4)` 盤は `H(3,4)` の双対で形式を持たないので層別していない。双対盤の cap は
  primal の partial spread であり、span という量が定義されない。
- `Q(4,3)`・`W(3,4)`・`W(3,5)` は未計算。`Q(4,3)` は `W(3,3)` と点集合を共有するが
  直交による隣接が一致しないので、別の形式構成が必要。
- 国勢は torsion を説明しない（`K2111`）。
