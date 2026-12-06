---
id: K1746
title: "Q9.1 は入射行列の転置で決まる: W(3,7) の点側 0/1 系 N^T u = 3·1 は未決だが、直線側 N t = 3·1 は 140 個の厳密な解を持ち、400 点すべてをちょうど 3 被覆する（Q(4,7) の 3-ovoid）。両側の点グラフは同スペクトル 56^1 6^224 (-8)^175・同 SRG(400,56,6,8)・同 8-clique 構造なので、スペクトルとパラメータに依拠する議論では Q9.1 は原理的に決まらない"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the line system of W(3,7) has 140 explicit 3-covers while the point system is open
- no spectral or SRG-parameter argument can decide Q9.1
- Q(4,7) has a 3-ovoid, verified as 150 lines covering each point exactly three times
relations:
- type: depends_on
  target: K1733
  note: "双対四辺形 Q(4,q) の点 = W(3,q) の直線、という Klein 双対と、転置読みで line m-cover が出ることを与える。Q(4,q) と W(3,q) が同スペクトルであることも K1733 が q=3 で記録している。本項はその q=7・m=3 版を witness つきで述べる"
- type: depends_on
  target: K1745
  note: "defect = 2q ||Pi_{q-1} w||^2 の恒等式を使い、見つかった 140 個が defect 0 かつ中心化指示ベクトルが -8 固有空間に入ることを確認する。同スペクトルなので同じ恒等式が両側で成り立つ"
- type: depends_on
  target: K1739
  note: "軌道商の 0/1 系と、側 (points / lines) の切り替えを与える。p5_02（位数 5）の直線側セルを全数探索すると 140 解・30769 ノードになる、という個数は K1739 がすでに表に記録している（capped=false）。本項は同じセルを独立に再実行して同じ 140 と 30769 を得たうえで、その各解が Q(4,7) の 3-ovoid そのものであることの同定と、A_Q の -8 固有空間に入るというスペクトル判定を加える。個数の新規性は主張しない（per-cell の保存 JSON quotient_runs_p5_02_lines.json は limit つきで解 1 個しか持っていないので、明示的な解集合は本項の output が初出）"
- type: related
  target: K1741
  note: "点側は 9 類すべての素数位数元で不変解が存在しない。直線側は位数 5 の元で 140 個存在する。同じ群・同じ入射表で、側を変えると答えが変わることを示す対比になっている"
- type: related
  target: K1610
  note: "自明安定化群の命題（点側）。本項は同じ入射構造の直線側では安定化群が非自明な解が大量にあることを示すので、K1610 の主張が「点側に固有」であることの根拠になる"
artifacts:
- path: research/experiments/w37-cospectral-dual-20261206/lineside_witness.py
  role: verifier
  note: "p5_02 の直線側セルを再実行して解を直線 id に展開し、quotient.py 自身の幾何で各点の被覆数を数え直す（150 本・ヒストグラム {3:400}）。さらに同じ模型で直線交差グラフ A_Q を作り、スペクトル・中心化指示ベクトルが -8 固有ベクトルであること・defect 0 を検査する"
- path: research/experiments/w37-cospectral-dual-20261206/output/lineside_witness.json
  role: data
  note: "n_solutions=140, nodes=30769, capped=false。各解は n_lines=150・load_histogram={3:400}・defect=0・w_is_minus8_eigenvector=true（残差 0.0）・||w_6||^2 < 1.1e-28。A_Q のスペクトルは {56:1, 6:224, -8:175} で W の点グラフと一致"
- path: research/experiments/w37-cospectral-dual-20261206/spectral.py
  role: verifier
  note: "両側の点グラフのスペクトル・SRG パラメータ・近傍の成分数（8K_7）・8-clique 数と disjoint 対数を、仮定なしに数える。8-clique は N(v) の連結成分から列挙するので最大クリーク探索を使わない"
- path: research/experiments/w37-cospectral-dual-20261206/output/spectral.json
  role: data
  note: "spectrum_W = spectrum_Q = {56:1, 6:224, -8:175}、n_8cliques_W = n_8cliques_Q = 400、disjoint_8clique_pairs_W = disjoint_8clique_pairs_Q = 68600、neighbourhood_components は両側 [7]。disjoint 対が一致するのは 8-clique のincidence が双対四辺形になるためで、この不変量も duality-invariant である"
- path: research/experiments/w37-cospectral-dual-20261206/spreads.py
  role: solver
  note: "直線集合の完全被覆（spread）を全数探索で求め、与えた spread と直線を共有しない spread を探す。q=3 では 10 本の spread が 11 ノード、q=5 では 26 本が 27 ノードで見つかり、いずれも disjoint な相手は存在しない（既存の全数 census と一致）"
- path: research/experiments/w37-cospectral-dual-20261206/output/spreads_q7.json
  role: data
  note: "q=7: 40 回の独立な試行すべてで spread は見つかるが、その spread と disjoint な spread は存在しない（各試行は残り 350 本の全数探索、ノード数 87k-94k、上限 2M 未達）。したがって 3 個の disjoint spread の union としての 3-ovoid 構成は q=7 では使えない"
- path: research/experiments/w37-cospectral-dual-20261206/geom.py
  role: source
  note: "W(3,7) の点・直線と双対 Q(4,7) の入射を 1 枚の表から作り、両方の点グラフが SRG(400,56,6,8) であること、直線が極大等方であること、x^perp が 57 点であることを assert する"
---

## 主張

`N` を `W(3,7)` の点-直線入射行列（400 x 400、各列 8 個の 1）とする。0/1 ベクトルに対する 2 つの系

```
(点側)   N^T u = 3·1,  u in {0,1}^400    <=>  u は 3-ovoid（Q9.1、未決）
(直線側) N  t = 3·1,  t in {0,1}^400    <=>  t は 3-cover <=> Q(4,7) の 3-ovoid
```

は同じ入射行列の転置で、`N N^T = A_W + 8I`、`N^T N = A_Q + 8I`（`A_W` は点の共線グラフ、`A_Q` は直線の交差グラフ）なので**両側の点グラフは同スペクトル**である。実測で両側とも

```
SRG(400,56,6,8),  spectrum 56^1, 6^224, (-8)^175,
近傍は 8K_7、8-clique は 400 個、disjoint な 8-clique 対は 68600 組
```

が一致する。にもかかわらず直線側は解を持ち、点側は持つかどうか分かっていない。したがって

**Q9.1 を決めるには、スペクトル・SRG パラメータ・局所構造・クリーク構造のどれでもない情報が要る。**

## 直線側の witness

`p5_02`（位数 5 の元）の直線側セルは変数 80（直線軌道、すべて大きさ 5）、方程式 81 本で、全数探索すると **140 解**、30769 ノード、`capped=false`。各解は

```
150 本の直線、各点の被覆数ヒストグラム {3: 400}（全 400 点がちょうど 3 本）
defect = 0、中心化指示ベクトル t - (3/8)1 は A_Q の -8 固有ベクトル（残差 0.0）
```

を満たす。**個数 140・30769 ノードは K1739 がすでに記録している**（本項は同じセルを独立に再実行して同じ値を得た）。本項が加えるのは、(i) その 140 解がすなわち Q(4,7) の 3-ovoid であることの同定、(ii) 各解の中心化指示ベクトルが A_Q の -8 固有ベクトルであることの検査、(iii) そこから出る blindness の主張、(iv) 層状構成が使えないことの確認である。BLT 2009 Example 5 は同じ対象を点軌道 6+24+24+48+48 で構成しており、本項の 150 直線はその独立な機械検証可能な実現になっている。`capped=false` なので 140 は下限ではなく完全な個数（位数 5 の元で不変なものに限る）。

## 層状構成が使えないこと

3-ovoid を「3 個の 1-被覆の union」として作る自然な道は両側とも塞がっている。

* **直線側**: 1-被覆 = spread（50 本の互いに素な直線）。spread を 1 つ取り、残り 350 本から disjoint な spread を全数探索すると、40 回の独立な試行すべてで**存在しない**（各 87k-94k ノード、上限未達）。よって 150 本 = 3 spread の形の 3-cover は q=7 では作れない。q=3（36 spread）と q=5（300 spread）の完全 census でも disjoint 対は 0 で、同じ現象である。
* **点側**: `S = A ⊔ B ⊔ C`、`|A|=|B|=|C|=50`、各 `|A cap L| <= 1` とすると `sum_L |A cap L| = 8·50 = 400 = #lines` で各項が 1 以下なので全直線でちょうど 1、すなわち `A` は ovoid。奇 `q` の `W(3,q)` に ovoid は無い（BLT §3）ので、この形の分解は存在しない。

つまり Q 側の 3-ovoid は層状ではない。それでも存在する、というのが本項の内容である。

## なぜ点側と直線側で答えが違いうるか

`PGSp(4,7)` の点集合への作用と直線集合への作用は**同値な G-set ではない**。同値なら ovoid（点側の 1-ovoid）と spread（直線側の 1-cover）が同時に存在するはずだが、`W(3,7)` は spread を持ち ovoid を持たない（奇 `q`）。有限幾何的にはこれが唯一の非対称性で、スペクトルはこの非対称性を見ない。したがって次に試すべきは、点作用と直線作用を区別する置換群側の不変量であって、行列の固有値側ではない。

## 検算

`geom.py` が両側 SRG と直線の極大等方性を assert、`spectral.py` がスペクトル・8-clique・disjoint 対を仮定なしに数え、`lineside_witness.py` が 140 解すべてを直接数え直して `{3:400}` と `-8` 固有ベクトル性を確認する。数値検算であって、上の「同スペクトル」と「層状構成の不可能性（点側）」は定義から出る証明である。

---
