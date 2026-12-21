---
id: K1733
title: "Q(4,q) を parabolic quadric から直接構成し（双対を使わない）、同じ 40x40 隣接行列の 2 つの読みが Q(4,3) と W(3,3) の m-ovoid 個数を与えることを実測した: Q 直接 = 36/324/36、転置 = 0/432/0。q=5 でも Q 直接 m=1 = 300・転置 m=1 = 0 で、300 は独立な spread  census と一致。両幾何の点グラフは同じ SRG(40,12,2,4)（spectrum 12¹ 2²⁴ (−4)¹⁵）で **cospectral なので、ovoid 個数の方が 2 つの GQ を分離する**。さらに反射で生成した全 collineation 群の位数を測って 51840 = |O(5,3)|/2 = |Sp(4,3)| を得た（PSp(4,3) = 25920 は指数 2）。これは K1731 の群同定の誤りを訂正する"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- Q(4,q) built directly from the parabolic quadric rather than as the dual of W(3,q)
- the transpose of the Q(4,3) incidence matrix is the W(3,3) incidence matrix
- the duality W(3,q) dual to Q(4,q) verified by counting on one matrix
- Q(4,3) has 36 ovoids, 324 two-ovoids and 36 three-ovoids
- Q(4,q) and W(3,q) are cospectral and the ovoid spectrum separates them
- the full collineation group of Q(4,3) has order 51840, not 25920
- similitudes are collineations so Aut is GammaSp modulo scalars
relations:
- type: verifies
  target: K1716
  note: "K1716 (8) は q=3 の点側 0/432/0 と直線側 36/324/36 を完全探索で確定した。本項は直線側 36/324/36 が『双対越しの Q(4,3)』ではなく、quadric から直接構成した Q(4,3) 自身の個数であることを、双対を仮定せずに測って確認する。道具は同じ enumerate_exact.py"
- type: related
  target: K1731
  note: "K1731 は transvection の閉包 25920 を『点への忠実作用の全体』としたが、それは PSp(4,3) で全群の指数 2。similitude λg も等方性を保つので collineation であり、全群は位数 51840。K1731 の 2-cover 162+162 はこの指数 2 部分群での分解で、全群では 1 軌道 324（固定群 160）。本項 (5) がその実測"
- type: related
  target: K1732
  note: "K1732 の完成予想は『Q(4,q) は m=1..q の m-ovoid を全て持つ』。本項は q=3 で 36/324/36 を、q=5 で m=1 = 300 を Q 側で直接測り、予想の Q 側の数を独立に与える。q=5 の m≥2 は今回回していない"
- type: related
  target: K1687
  note: "K1687 は Q(4,9) の m-ovoid を spread 合併で構成した。本項は Q(4,q) の構成そのもの（quadric からの直接構成）と双対の実測を与えるので、K1687 の土台を独立に支える"
- type: related
  target: K1704
  note: "K1704 は q=7 の点・直線隣接行列の rank 分解 9+36+180 を与えた。本項は q=3 で同じ隣接行列の転置が別の GQ を与えることを示す。rank で見る限り転置は rank を変えないので、個数（整数計画の可行性）だけが 2 つの GQ を分離する"
artifacts:
- path: research/experiments/q4q-direct-20261206/q43.py
  role: solver
  note: "本体。Q(x) = x0x1 + x2x3 + x4²（奇数 q）の等方 1-space を点、B(x,y) = Q(x+y)−Q(x)−Q(y) が消える 2-space を直線として Q(4,q) を作る。**GQ 公理を点-直線形で assert**（直線上にない点はその直線の点とちょうど 1 個で collinear）、2 点は高々 1 直線を共有、|点| = |直線| = (q+1)(q²+1)。さらに点グラフが SRG((q+1)(q²+1), (q+1)q, q−1, q+1) であることを全点対で検証。出力は直接読みと転置読みの両方"
- path: research/experiments/q4q-direct-20261206/q43_orbits.py
  role: solver
  note: "反射 s_v(x) = x − (B(x,v)/Q(v))v（Q(v) ≠ 0、81 個）を Q(4,3) の 40 点の置換として作り、閉包を列挙して位数 51840 を確認。その群で m=1,2,3 の解集合を BFS で軌道分解。補集合が 2-ovoid を保つことと m=1 と m=3 の個数一致を assert"
- path: research/experiments/q4q-direct-20261206/output/q43_q3.json
  role: data
  note: "q=3。n_points 40、spectra_all_equal true、spectrum 12¹ 2²⁴ (−4)¹⁵。Q_direct_m1 36・m2 324・m3 36、dual_of_Q_m1 0・m2 432・m3 0。capped は全て false（nodes 506/19824/20636 と 189/6847/2695）"
- path: research/experiments/q4q-direct-20261206/output/q43_q5.json
  role: data
  note: "q=5。n_points 156、spectrum 30¹ 4⁹⁰ (−6)⁶⁵ = SRG(156,30,4,6)。Q_direct_m1 = 300（nodes 592899）、dual_of_Q_m1 = 0（nodes 111232）。m≥2 は未実行"
- path: research/experiments/q4q-direct-20261206/output/q43_orbits.json
  role: data
  note: "全 collineation 群（位数 51840、生成に使った反射 28 個）による軌道。ovoid_m1 [36] 固定群 1440、twoovoid_m2 [324] 固定群 160、threeovoid_m3 [36] 固定群 1440。complement_of_twoovoid_is_twoovoid true"
scope: "奇数素数 q = 3,5 の Q(4,q) に限る。**双対 W(3,q)^D ≅ Q(4,q) は古典的事実であり、本項の発見ではない**。本項が与えるのは、これまで repo 全体が輸入していたその双対を、1 枚の隣接行列の 2 通りの読みとして明示的に測ったこと、および Q 側の m-ovoid 個数を Q の直接構成の上で確定したことである。q=5 は m=1 のみ（m≥2 の完全探索は q=3 で 20k ノード、q=5 の m=1 で 593k ノードなので、q=5 の m≥2 は同じ方法では現実的でない）。奇素数に限るのは canon が mod q の逆元を使うため（q=9 などには F₉ 実装が要る）。軌道の主張は q=3 のみ。文献上の新規性は確認していない。"
evidence: |
  **(1) 直接構成**: `Q(x) = x0x1 + x2x3 + x4²` を F_q（q 奇数素数）上の 5 変数
      2 次形式とし、`B(x,y) = Q(x+y) − Q(x) − Q(y)` を polar form とする。
      点 = 等方な 1-space、直線 = `B(p,r) = 0` なる 2-space（このとき
      `Q(ap+br) = 0` が恒等的に成り立つ）。双対も W(3,q) も参照しない。

      | q | 点 | 直線 | SRG パラメータ | spectrum |
      |---|---|---|---|---|
      | 3 | 40 | 40 | (40,12,2,4) | 12¹ 2²⁴ (−4)¹⁵ |
      | 5 | 156 | 156 | (156,30,4,6) | 30¹ 4⁹⁰ (−6)⁶⁵ |

      GQ 公理は点-直線形（直線上にない点はその直線の点とちょうど 1 個で
      collinear）で全 (点, 直線) 対について assert し、2 点が 2 直線を共有しない
      ことも assert した。**当初この公理を「非 collinear な 2 点は共通近傍を
      ちょうど 1 個持つ」と書いて落ちた（39 vs 27）**。GQ(s,t) では非 collinear な
      2 点の共通近傍は t+1 個で、1 個なのは点-直線形の方である。

  **(2) 1 枚の行列の 2 つの読み**: 隣接行列 `N`（行 = 直線、列 = 点）を
      「点を選び直線で数える」と Q(4,q) の m-ovoid、転置 `Nᵀ` を同じ規則で
      読むと双対 GQ の m-ovoid になる。実測:

      | q | 読み | m=1 | m=2 | m=3 |
      |---|---|---|---|---|
      | 3 | Q 直接 | 36 | 324 | 36 |
      | 3 | 転置（= W(3,3)） | 0 | 432 | 0 |
      | 5 | Q 直接 | 300 | 未実行 | 未実行 |
      | 5 | 転置（= W(3,5)） | 0 | 未実行 | 未実行 |

      q=5 の 300 は K1716 の spread census（W(3,5) の spread はちょうど 300）と
      一致し、転置側の 0 は奇数 q の W(3,q) が spread を持たないという古典的事実と
      一致する。よって **W の直線側で測っていた個数は Q(4,q) 自身の個数**である。
      q=3 の 36/324/36 と 0/432/0 の不一致が、2 つの GQ が同型でないことの
      計算的な証拠になっている。

  **(3) cospectral なので spectrum では分離できない**: Q(4,3) と W(3,3) の点グラフは
      どちらも SRG(40,12,2,4)（k = (q+1)q = 12, λ = q−1 = 2, μ = q+1 = 4）で、
      spectrum は完全に一致する（12¹ 2²⁴ (−4)¹⁵、3 つのグラフ = Q の点グラフ・
      転置の点グラフ・W の点グラフで全て同じ）。q=5 でも SRG(156,30,4,6) で一致。
      **したがって両者を分けるのはスペクトルではなく m-ovoid 個数**であり、
      この repo のスペクトル計画（K1716, K1704）が 2 つの GQ を区別できないのは
      当然である。

  **(4) 個数の非対称性**: 同じ位数 q、同じ点数 (q+1)(q²+1)、cospectral な点グラフを
      持ちながら、q=3 で Q は 36/324/36、W は 0/432/0。W 側の m=1 と m=3 が 0 なのは
      奇数 q に ovoid が無いという古典的事実（BLP §9 の {偶数 m} ∪ {(q+1)/2}）と
      整合する。Q 側は m=1,2,3 すべて非零。

  **(5) 全 collineation 群の位数（K1731 の訂正）**: Q(4,3) の 40 点上で、
      `Q(v) ≠ 0` なる 81 個の射影点 v に対する反射
      `s_v(x) = x − (B(x,v)/Q(v))v` の閉包を列挙すると位数 **51840**。
      これは `|O(5,3)|/2 = 103680/2` に等しく、`|Sp(4,3)| = 3⁴·8·80 = 51840` とも
      等しい。反射は Q を保つので collineation であり、この位数は `|Aut|` の
      **下界**。上界は古典的同定 `Aut(Q(4,q)) = PΓO(5,q)`（双対により
      `Aut(W(3,q)) = PΓSp(4,q) = ΓSp(4,q)/F_q^*` で同じ位数 `|Sp(4,q)|·f`）が
      `|PO(5,3)| = 51840` を与える。下界と上界が一致するので**この群が全群**。
      この群による軌道は

      | 族 | 個数 | 軌道 | 固定群 |
      |---|---|---|---|
      | m=1 | 36 | 1 | 1440 |
      | m=2 | 324 | **1** | 160 |
      | m=3 | 36 | 1 | 1440 |

      `51840/160 = 324`、`25920/160 = 162`。K1731 が 2-cover について報告した
      162+162 は、固定群 160 を共有したまま指数 2 部分群 PSp(4,3) で数えた値で
      ある。**群の同定が誤っていた**（similitude `λg`, `λ ∈ F_q^*`, `g ∈ Sp` は
      form を `λ²` 倍するだけで等方性を保つので collineation であり、全群は
      `ΓSp(4,q)/F_q^*`、位数 `|Sp(4,q)|·f`。奇数 q では `|PSp| = |Sp|/2` なので
      全群は PSp の 2f 倍）。q=2 では `F₂^*` が自明なので全群 = PSp = 720 となり、
      K1731 の q=2 対照と一致する。
---

## 何をしたか

この repo の m-ovoid に関する個数は、ずっと `W(3,q)` の**直線側**で測られてきた
（`K1687`, `K1717`, `K1731`, `K1732`）。それが `Q(4,q)` の m-ovoid の個数である
ことは古典的な双対 `W(3,q)^D ≅ Q(4,q)`（奇数 q）から従うが、その双対を実際に
確かめたことは無かった。本項は `Q(4,q)` を parabolic quadric から直接構成し、
同じ隣接行列を 2 通りに読んで両側の個数を出す。

## 結果

`q=3` で Q 直接 = 36/324/36、転置 = 0/432/0。`q=5` で Q 直接 m=1 = 300、転置 = 0。
300 は独立な spread census と一致する。よって**直線側の個数は Q(4,q) 自身の
個数**であり、同時に 2 つの GQ が非同型であることの計算的証拠にもなっている。

## 何が面白いか

Q(4,3) と W(3,3) の点グラフは同じ SRG(40,12,2,4) で **cospectral** であり、
スペクトルでは区別できない。区別するのは ovoid の個数（36/324/36 対 0/432/0）。
同じ現象は `q=5` でも SRG(156,30,4,6) で成り立つ。

また副産物として `K1731` の群同定の誤りが見つかった。反射の閉包は 51840 で、
25920 は指数 2 部分群 `PSp(4,3)` にすぎない。`K1731` の 2-cover の 162+162 は
この部分群での分解であり、全群では 1 軌道 324。

## 範囲と限界

奇数素数 q = 3,5。双対自体は古典的事実で本項の発見ではない。`q=5` は m=1 のみ
（`q=5` の m≥2 はこの方法では現実的でない）。`q=9` などには `F₉` 実装が必要。
軌道の主張は q=3 のみ。文献上の新規性は確認していない。
