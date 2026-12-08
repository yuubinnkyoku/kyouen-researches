---
id: K1895
title: "最大 cap 層が張る F_2 符号と整数格子 — 5 盤の rank_Q・rank_Fp・dim C・格子指数を厳密計算。Smith 不変因子のうち p で割れる個数は rank_Q − rank_Fp で厳密に分かり、C^⊥ は「全最大 cap と偶数個で交わる点集合」。直線符号（K1660）と違い標数依存"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the maximum-cap code of a generalized quadrangle
- F_2 span of the maximum caps
- Smith invariant factor counts from p-ranks
- rank_Q minus rank_Fp counts p-divisible invariants
- even-intersection point sets and the dual distance
- minimum even cover of the maximum-cap layer
- 最大 cap 層の符号と格子
- 偶数被覆の最小重み
relations:
- type: depends_on
  target: K1826
  note: "doily（W(3,2)）の最大 cap は 6 個でどの 2 個も 1 点で交わる。本項はその 6 個の接続ベクトルを入力にする。分割（fan）不可能性そのものは本項の対象ではない。"
- type: depends_on
  target: K1827
  note: "最大層の全数（doily 6、GQ(2,4) 72、W(3,3) 2,880）を K1827 の census と照合した。本実験は 5 盤の最大層を独立に全列挙しているが、その正しさの判定は K1827/K1863/K1867 との一致に依る。"
- type: depends_on
  target: K1863
  note: "W(3,4) の 17-cap 全数 120 を K1863 と照合した。本実験の W(3,4) 盤は 85 点（= (q+1)(q²+1)）で、符号不変量はここで初めて計算される。"
- type: depends_on
  target: K1867
  note: "H(3,4) の 9-cap 全数 200 を K1867 と照合した。K1867 の 40 + 160 分割（平面切断か否か）は本項では使っていない。"
- type: related
  target: K1660
  note: "K1660 は W(3,q) の直線–点接続行列の階数が標数に依らないことを示す。本項の最大 cap 層の符号は 5 盤のうち 4 盤で標数依存（GQ(2,4) 27/26/21、W(3,4) 35/25、doily 6/5、W(3,3) 40/39）。対象も結論も逆向きで、直線符号の剛性は最大層に移らない。"
- type: related
  target: K1596
  note: "K1596 は定値交差族が 2-設計の天井に届かないことを示す。設計でない族には Assmus–Mattson 型の設計–符号対応が使えないので、層の符号は定義できるが古典的な設計符号の理論は沈黙する。本項はその沈黙を計算で埋める。"
- type: related
  target: K1752
  note: "W(3,7) の m-ovoid 被覆系を合同・SNF・格子飽和で解析する。本項と同じ道具箱（SNF・格子）を別の対象（被覆系の整数解の存在）に使っており、本項の先行所有チェックで見つかった唯一の近縁。K1753 はそのセル版。"
- type: related
  target: K1890
  note: "同じ 5 盤・同じ最大層。K1890 は層の被覆と trapping depth、本項は層の張る線形対象。n_j の値は本項では使わない。"
- type: related
  target: K1891
  note: "同じ 5 盤・同じ最大層。K1891 は非共線対の一様被覆、本項は符号と格子。"
- type: related
  target: K1896
  note: "本項が数値表、K1896 が同定（doily = K_6 のカット空間、GQ(2,4) = 偶重み符号、W(3,3) = augmentation-7 格子、H(3,4) = primitive、W(3,4) の 5-cap 双対語）。"
artifacts:
- path: research/experiments/w3q-maxcap-code-lattice-20261209/codelattice.py
  role: solver
  note: "Bareiss の分数なし消去（rank_Q・行列式）、F_p 消去（rank_Fp）、F_2 の RREF と核、増分 HNF（格子指数）、meet-in-the-middle（最小零和）。numpy 非依存の厳密整数演算のみ。"
- path: research/experiments/w3q-maxcap-code-lattice-20261209/run.py
  role: source
  note: "5 盤を回して output/code.json を書く決定論的ドライバ。ペイロードに時刻・経路を入れない。"
- path: research/experiments/w3q-maxcap-code-lattice-20261209/output/code.json
  role: data
  note: "全不変量。md5 343b96a62e1110ffffba215a6a4ccfcf（4,975 バイト・309 行、2 回の実行でバイト一致）。"
- path: research/experiments/w3q-maxcap-code-lattice-20261209/test_codelattice.py
  role: verifier
  note: "19 テスト。frozenset の対称差による符号の再構成、K_6 のカット空間・サイクル空間の独立構成、置換による行列式、明示 Gauss–Jordan による F_p 階数、部分集合全列挙による最小零和。"
- path: research/experiments/w3q-maxcap-code-lattice-20261209/README.md
  role: source
  note: "定義・4 補題・表・ゲート・再現手順・未計算の範囲。"
---

# 最大 cap 層の符号と格子

## 設定

盤（GQ）の点集合を `Ω`、`v = |Ω|`、最大 cap のサイズを `alpha`、サイズ `alpha` の cap
全体を `MAX`、`N = |MAX|` とする。`MAX` の接続ベクトル（`1_M ∈ {0,1}^v`）が張る対象を 2 つ取る。

    C = < 1_M : M ∈ MAX >  ⊂ F_2^v          L = < 1_M >  ⊂ Z^v.

`A` を `v × N` の 0/1 接続行列とする。`A` は 0/1 なので `1_M` は `M` の特性ベクトルである。

この 2 つは cap を「対象」としてではなく「線形対象の生成元」として扱う。第 50–60 巡は
個々の cap・cap の対・層の被覆を見ていたので、ここで圏が変わる。

先行所有の確認: 本項を書く前に `research/knowledge/items/` を `ripgrep` した。`binary code`・
`linear code`・`weight enumerator`・`Smith normal`・`dual code`・`self-orthogonal`・`rank over`・
`Gaussian elimination` はいずれも 0 件（現在は本項自身が当たる）。英語の `lattice` の 34 件は
occupancy lattice・lattice point で無関係だが、**同じ道具箱を使う項目は存在する**: `K1752` は
W(3,7) の m-ovoid 被覆系を合同・SNF・格子で解析し、`K1753` がそのセル版である。対象は
被覆系の整数解の存在で、本項の「最大 cap 層が張る符号と格子」とは別物だが、SNF と格子飽和を
盤の接続行列に使う点は共通する。被覆側の所有は `K1826`、設計と階数は `K1596`/`K1660`。

## 4 つの初等補題

**補題 1（不変性と偶奇）.** `C` と `L` は点群 `G` の加群なので、`dim C`・`C` と `C^⊥` の重み
分布・`L` の指数は盤の不変量。`alpha` が偶数なら `1_Ω ∈ C^⊥`。実際 `1_Ω · 1_M = alpha ≡ 0 (mod 2)`。□

**補題 2（augmentation）.** 各生成元の座標和は `alpha` なので

    L ⊆ M_alpha := { x ∈ Z^v : Σ x_i ≡ 0 (mod alpha) }.

`[Z^v : M_alpha] = alpha`。`L` が階数 `v` なら `alpha | [Z^v : L]`、さらに指数が `alpha` に
等しければ両方とも階数 `v` の部分格子で指数が同じなので `L = M_alpha`。□

**補題 3（双対辞書）.** `x ∈ C^⊥` ⟺ すべての `M ∈ MAX` について `|supp(x) ∩ M|` が偶数。
とくに `d^⊥ = 1` ⟺ どの最大 cap にも入らない点がある。**全点が最大 cap に入る盤では**
`d^⊥ = 2` ⟺ 2 点が「同じ最大 cap の集合」を持つ（被覆仮定なしでは「⇒」だけが成り立つ。
入らない点 `p` と `q` はどちらも空の族を持ち、右辺は真だが `d^⊥ = 1` である）。5 盤はいずれも
`min(deg) > 0` を assert している。すなわち `d^⊥` は層の分離不変量である。□

**補題 4（Smith 個数）.** `r = rank_Q(A)`、Smith 標準形を `diag(d_1,…,d_r,0,…)` とすると、
mod `p` 還元は `p | d_i` のものだけを落とすので

    rank_Fp(A) = #{ i : p ∤ d_i },   mult_p := r − rank_Fp(A) = #{ i : p | d_i }.

すなわち `mult_p` は「`p` で割れる不変因子の個数」の**厳密値**で、評価ではない。□

`ker(A mod 2)` の次元は `N − dim C` で、その元を**偶数被覆**と呼ぶ（すべての点を偶数回
覆う最大 cap の集合）。その最小重み `kappa` が最大 cap 間の最小の mod 2 関係である。

## 5 盤の値

| 盤 | v | alpha | N | rank_Q | rank_F2 | rank_F3 | rank_F5 | rank_F7 | dim C | dim C^⊥ | d^⊥ | kappa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| doily = W(3,2) | 15 | 5 | 6 | 6 | 5 | 6 | 6 | 6 | 5 | 10 | 3 | 6 |
| GQ(2,4) | 27 | 6 | 72 | 27 | 26 | 21 | 27 | 27 | 26 | 1 | 27 | 6 |
| W(3,3) | 40 | 7 | 2,880 | 40 | 40 | 40 | 40 | 39 | 40 | 0 | ∞ | > 2 |
| H(3,4) | 45 | 9 | 200 | 25 | 25 | 25 | 25 | 25 | 25 | 20 | 8 | 4 |
| W(3,4) | 85 | 17 | 120 | 35 | 25 | 35 | 35 | 35 | 25 | 60 | 5 | > 5 |

`rank_Fp` は標数依存である。GQ(2,4) は `Q` で 27、`F_2` で 26、`F_3` で 21。W(3,4) は 35 と 25。
doily は 6 と 5。W(3,3) は 40 と 39（`p = 7`）。H(3,4) だけが 5 盤で唯一、調べたすべての
`p ∈ {2,3,5,7}` で `rank_Fp = rank_Q = 25`（無捻れ）。`K1660` の直線符号が標数に依らないのと
対照的で、最大層の符号は剛性を持たない。

`mult_p = rank_Q − rank_Fp` の値:

| 盤 | rank_Q | mult_2 | mult_3 | mult_5 | mult_7 |
|---|---:|---:|---:|---:|---:|
| doily | 6 | 1 | 0 | 0 | 0 |
| GQ(2,4) | 27 | 1 | 6 | 0 | 0 |
| W(3,3) | 40 | 0 | 0 | 0 | 1 |
| H(3,4) | 25 | 0 | 0 | 0 | 0 |
| W(3,4) | 35 | 10 | 0 | 0 | 0 |

## 格子

| 盤 | 階数 | 指数 | 飽和指数 | 根拠 |
|---|---:|---:|---:|---|
| doily | 6 | 定義されない（6 < 15） | 2 | 階数 6 の小行列式 2、`mult_2 = 1` より上と下が一致 |
| GQ(2,4) | 27 | 4,374 = 2·3⁷ | 同左 | 増分 HNF。小行列式も 4,374 で `4374 % 4374 == 0` |
| W(3,3) | 40 | 7 = alpha | 同左 | 小行列式 7 と補題 2（`alpha | 指数`）で指数は 7 に確定 |
| H(3,4) | 25 | 定義されない（25 < 45） | 1（primitive） | 階数 25 の小行列式が 1 |
| W(3,4) | 35 | 定義されない（35 < 85） | 2¹⁰ 以上 2¹² 以下 | 飽和指数は階数 35 の小行列式 2¹² を割り、`mult_2 = 10` 個の偶数因子が 2¹⁰ を強制する |

W(3,3) の格子は `L = M_7`、すなわち**40 点の整数重みベクトルのうち座標和が 7 で割れるもの全体**
に等しい。指数の計算は HNF に依らず、小行列式 7 と補題 2 だけで確定する（指数は 7 を割り、
7 で割れる）。

GQ(2,4) の指数 4,374 = 2·3⁷ は HNF の出力で、小行列式との整除性だけが検査されている。
`mult_3 = 6` と `v_3(4374) = 7` から、3 で割れる不変因子はちょうど 6 個、そのうち 1 個だけが
9 で割れる。

H(3,4) は 25 次元部分格子が**原始的**（飽和に等しい）。したがって 25 個の Smith 不変因子は
すべて 1 である。

## 検証

- **MacWilliams 恒等式**を独立ゲートにした。`C` の重み分布は梯段基底から全列挙し、`C^⊥` の
  重み分布は直交系を解いて別に全列挙する。両者が定義できるのは `2^dim ≤ 2^20` の盤だけで、
  doily が該当する（`dim C = 5`, `dim C^⊥ = 10`）。恒等式は assert してあるので、どちらかの
  列挙が誤れば落ちる。
- **`d^⊥` は 2 経路**。次元が小さければ `C^⊥` の全列挙、そうでなければ最小零和の
  meet-in-the-middle。H(3,4) は両経路が 8 で一致し、doily は 3 で一致する。GQ(2,4) は全列挙が
  27、meet-in-the-middle は `≥ 14` まで確認で、両者が重ならないので突き合わせではなく
  `27 > 13` を assert している（以前の版はこの assert を GQ(2,4) で飛ばしていた）。
- **`kappa` は 2 経路になるのは核の次元が 20 以下のときだけ**。doily は `|MAX| − dim C = 1` なので
  `ker(A mod 2)` の 2 語を全列挙でき、meet-in-the-middle の 6 と一致する。H(3,4)（核 175 次元）・
  GQ(2,4)（46）・W(3,4)（95）では meet-in-the-middle の 1 経路だけで、その主張は
  「重み `verified` 以下には存在しない」という下限に留まる。
- **格子指数も 2 経路**。増分 HNF と明示的な非特異小行列式、`小行列式 % 指数 == 0` を assert。
- `|MAX|` は `EXPECTED_MAXCAPS` として `K1826`（doily 6）・`K1867`（GQ(2,4) 72、H(3,4) 200）・
  `K1827`（W(3,3) 2,880）・`K1863`（W(3,4) 120）と assert で照合する（引用定数であって
  再計算ではない）。各盤の SRG パラメータ（(15,6,1,3)、(27,10,1,5)、(40,12,2,4)、(45,12,3,3)、
  (85,20,3,5)）はその盤の隣接データから assert した。
- **ゲートでない assert もある**。最大 cap の重複なしと `sum(deg) == N·alpha` は構成上つねに真で、
  何も検査しない（前者は `set` 由来、後者は各 cap が `alpha` 個の接続を寄与するだけ）。
  ゲートとして数えているのは上の 4 つだけである。
- `test_codelattice.py` の 19 テストは、doily の符号を `frozenset` の対称差で再構成し、
  `K_6` のカット空間とサイクル空間をゼロから作り、行列式を置換の交代和で、`F_p` 階数を明示
  Gauss–Jordan で、最小零和を部分集合の全列挙で検査する。実装の内部関数を共有しない。

## 較正（発見ではないもの）

- doily の `kappa = 6` は「6 個すべての和が 0」という 1 次元の関係そのもので、
  `dim ker = 1` から直ちに出る。
- H(3,4) の `d^⊥ = 8` は全列挙（`2^20` 語）と meet-in-the-middle の一致で決まる。
- `d^⊥ = 3`（doily）の 20 個の witness は `K_6` の三角形 20 個と個数まで一致する（`K1896`）。

## 限界

- W(3,4) の重み分布は計算していない（`2^25` と `2^60` は予算外）。W(3,4) について確定して
  いるのは階数（35 / 25）・`mult_p`（`mult_2 = 10`）・`d^⊥ = 5`（重み 1–4 の不在を含む）・
  `kappa ≥ 6`・`even_cover_dim = 95`・`saturation index ∈ [2^10, 2^12]`・点次数 24。
- W(3,3) の `kappa` は `> 2` までしか確定していない（核の次元 2,840、meet-in-the-middle は
  重み 2 で予算切れ）。W(3,3) は `dim C = 40 = v` なので `C^⊥ = 0`、したがって `d^⊥` は
  存在しない（表の ∞）。meet-in-the-middle の `≥ 10` はこれと矛盾しない。
- GQ(2,4) の指数 4,374 は HNF の出力で、理論だけでは 2·3⁶ と 2·3⁷ の区別がつかない。
- q = 5・q = 7 は列挙していない。5 盤の外は扱っていない。
- `H(3,4)` の 200 個の 40 + 160 分割（`K1867`）と符号の関係は見ていない。
