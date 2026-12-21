---
id: K1731
title: "W(3,3) の厳密な解集合を群で分解した。**訂正込みの結論**: spread 36・3-cover 36・2-ovoid 432 は作用群を大きくしても 1 軌道のままだが、2-cover 324 個は PSp(4,3)（位数 25920、transvection の閉包）では 162+162 の 2 軌道、**拡大群 ΓSp(4,3)/F₃*（位数 51840、similitude を含む実際の全 collineation 群）では 1 軌道**になる。したがって 162+162 は Aut 不変量ではなく指数 2 部分群の産物である。両 2-cover 類の導出グラフ H が同型だった事実は、これで説明がつく（同じ Aut 軌道にあるため）。|Y ∩ Y'| ≡ 2 (mod 3) は PSp の 2 軌道を分離するが Aut 軌道は分離しない"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- orbit decomposition of the m-ovoids and m-covers of W(3,3)
- the 324 two-covers of W(3,3) split into two orbits of 162 under PSp(4,3) only
- the 324 two-covers of W(3,3) form a single orbit under the full collineation group
- complementation swaps the two PSp-classes of two-covers
- the two PSp-classes of two-covers have isomorphic derived graphs
- 36 spreads form a single orbit with stabiliser of order 720
- Sp(4,3) acts on the points of W(3,3) with image PSp(4,3) of order 25920
- the full collineation group of W(3,q) is the similarity group, twice PSp for odd q
- intersection size mod 3 detects the PSp-class of a two-cover
relations:
- type: depends_on
  target: K1716
  note: "K1716 (8) が完全探索 enumerate_exact.py で q=3 の個数（点側 0/432/0、直線側 36/324/36）を確定した。本項はその同じ解集合を群で分解したもので、個数は K1716 のものを使う。個数えの道具の校正（432・36・300）も K1716 側にある"
- type: depends_on
  target: K1733
  note: "K1733 が Q(4,3) を quadric から直接構成し、反射で生成した全 collineation 群（位数 51840）の下で 324 個の 2-ovoid が単一軌道（固定群の位数 160）であることを示した。本項の 162+162 はその指数 2 部分群での分解である。51840/160 = 324、25920/160 = 162 で両者は同じ固定群から整合する"
- type: related
  target: K1717
  note: "K1717 は q=7 の線側 2-cover を 1 個構成した。本項は q=3 の 2-cover が 324 個あり、指数 2 部分群では 2 類、全群では 1 類であることを示す。q=7 で同じ分解があるかは未計算"
- type: related
  target: K1732
  note: "K1732 の完成予想は『m ごとに存在するか』だけを問う。本項は q=3 で存在する解が群作用で何類に分かれるかまで見ており、存在より細かい構造を与える"
- type: related
  target: K1695
  note: "K1695 は点側 2-ovoid が 432 個であることを別実装で示した。本項はその 432 個が PSp(4,3) の単一軌道であること（固定群の位数 60）を加える。単一軌道という主張は群を拡大しても壊れない"
- type: related
  target: K1708
  note: "K1708 は q=7 で Singer 不変 census を 5 類について回り、類に依らないことを示した。本項は q=3 で不変性を課さずに全解を群分解しており、対称還元では見えない類の存在を具体的に示す点で相補的"
artifacts:
- path: research/experiments/w3q-both-sides-spectrum-20261206/orbits.py
  role: solver
  note: "指数 2 部分群（transvection の閉包）での分解。transvection τ_a(x)=x+<x,a>a から点の置換と誘導される直線の置換を作り、解集合を BFS で軌道に分ける。**この閉包が 25920 = PSp(4,3) であり、全 collineation 群ではない**（similitude λg, λ ∈ F₃*\\{1} が落ちている）"
- path: research/experiments/q4q-direct-20261206/q43_orbits.py
  role: solver
  note: "訂正側。Q(4,3) を quadric から直接構成し、反射 s_v(x)=x−(B(x,v)/Q(v))v の閉包（位数 51840）で 324 個の 2-ovoid を分解する。軌道は [324]、固定群の位数 160"
- path: research/experiments/w3q-both-sides-spectrum-20261206/orbit_invariants.py
  role: solver
  note: "2 類を何が分けるかを調べる。導出グラフ H、spectrum、4-サイクル数（対角線の共通近傍 C(c,2) の和 /2）、5-サイクル数（三角形なしなら trace(A⁵)/10）、WL 1-refinement、交差数分布。**当初の総当たりサイクル数えは誤り（13/41, 15/44）で、恒等式は 10/32 を両類に与えるので削除した**"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/orbits_q2.json
  role: data
  note: "q=2 の対照。group_order 720（= |Sp(4,2)| = |PSp(4,2)| ≅ |S6|。q=2 では scalars が自明なので PSp と全群が一致する）、点側 m=1,2 と直線側 m=1,2 がすべて [6]。2 類分割は q=3 の指数 2 部分群で初めて現れる"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/orbits_q3.json
  role: data
  note: "指数 2 部分群での q=3 軌道分解。point_m1 []・point_m2 [432]・point_m3 []・line_m1 [36]・line_m2 [162,162]・line_m3 [36]"
- path: research/experiments/q4q-direct-20261206/output/q43_orbits.json
  role: data
  note: "訂正側の実測。group_order 51840、ovoid_m1 [36]（固定群 1440）、twoovoid_m2 **[324]**（固定群 160）、threeovoid_m3 [36]（固定群 1440）。補集合が 2-ovoid を保つことも assert"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/orbit_invariants_q3.json
  role: data
  note: "2 類の不変量。両方とも H は 20 頂点 4-正則、spectrum 同一、C4=10、C5=32、WL=[20]。補集合の行き先は (0,1):162 と (1,0):162"
scope: "q=3 の W(3,3) と Q(4,3) に限る。**群について訂正がある**: K1731 の当初版は transvection の閉包 25920 を『点への忠実作用の全体』としたが、これは PSp(4,3) であり全 collineation 群ではない。similitude λg（λ ∈ F_q*, g ∈ Sp）も等方性を保つので collineation であり、全群は ΓSp(4,q)/F_q^*（位数 |Sp(4,q)|·f、奇数 q では PSp の 2f 倍）で、q=3 では 51840。**q=7 や一般 q の軌道分解は行っていない**（q=2 は対照で、scalars が自明なので全群 = 720 で全て単一軌道）。単一軌道という主張（spread 36・3-cover 36・2-ovoid 432）は群を拡大しても壊れないので訂正後も有効。壊れるのは 2-cover の 162+162 だけで、これは指数 2 部分群の分解。|Y ∩ Y'| ≡ 2 (mod 3) の分離は PSp 軌道に対する有限計算の観察で証明ではなく、Aut 軌道は分離しない。2 つの H が同型という事実は単一 Aut 軌道から説明される。"
evidence: |
  **(1) 作用群（訂正）**: 当初は transvection τ_a(x) = x + <x,a>a（a は 40 個の
      射影方向）の閉包を列挙して位数 **25920** を得て、これを「点への忠実作用の
      全体」と書いた。前半は正しく（±I が射影点に自明に作用するので
      Sp(4,3)/{±1} = PSp(4,3) = 25920）、後半が誤りである。
      **similitude** λg（λ ∈ F_q^*, g ∈ Sp(4,q)）は form を λ² 倍するだけなので
      等方ベクトルを等方ベクトルに写す。したがって λg も W(3,q) の collineation
      であり、全群は ΓSp(4,q)/F_q^* で位数 |Sp(4,q)|·f = 51840（q=3, f=1）。
      奇数 q では |PSp| = |Sp|/2 なので全群は PSp の **2f 倍**。当初の 25920 は
      指数 2 部分群だった。

  **(2) 軌道分解**（完全探索の解集合全体、capped=false、2 つの群で）:

  | 族 | 個数 | PSp(4,3) = 25920 | 全 collineation 群 = 51840 |
  |---|---|---|---|
  | 点側 m=1 (ovoid) | 0 | — | — |
  | 点側 m=2 (2-ovoid) | 432 | 1 × 432（固定群 60） | 1 × 432 |
  | 点側 m=3 | 0 | — | — |
  | 直線側 m=1 (spread) | 36 | 1 × 36（固定群 720） | 1 × 36 |
  | 直線側 m=2 (2-cover) | 324 | **2 × 162** | **1 × 324（固定群 160）** |
  | 直線側 m=3 (3-cover) | 36 | 1 × 36（固定群 720） | 1 × 36 |

      右 2 列の関係は論理的で、軌道は群を**拡大すると合流するだけで分裂しない**。
      だから単一軌道の 3 族は訂正後もそのまま有効で、壊れるのは 2-cover の
      162+162 だけである。固定群の位数 160 は両方で同じなので
      51840/160 = 324、25920/160 = 162 と、2 つの実測は同じ固定群から整合する。

  **(3) 訂正側の実測（K1733 の実験、双対を使わない Q(4,3) 直接構成）**:
      反射 s_v(x) = x − (B(x,v)/Q(v))v（Q(v) ≠ 0）の閉包を Q(4,3) の 40 点上で
      列挙すると位数 **51840**。この群による軌道は
      m=1: [36]（固定群 1440）、m=2: **[324]**（固定群 160）、m=3: [36]（1440）。
      324 が単一軌道であることが訂正の実体である。

  **(4) q=2 の対照**: 同じスクリプトで q=2 を回すと作用群の位数は **720**
      （= |Sp(4,2)| = |PSp(4,2)| ≅ |S₆|。q=2 では F₂^* が自明なので PSp と全群が
      一致する）で、点側 m=1,2 と直線側 m=1,2 はどれも **6 個の単一軌道**。
      自己双対な q=2 では点側と直線側の個数も軌道も一致する（6/6/6/6）。
      **2 類分割は q=3 の指数 2 部分群で初めて現れ、全群では現れない。**

  **(5) 補集合の作用**: q+1 = 4 なので補集合は m ↔ 4−m の全単射。m=2 では
      自分自身に戻る対合で、324 個の全数について行き先を調べると
      `(PSp 軌道0→軌道1): 162, (軌道1→軌道0): 162`。つまり**補集合は 2 つの
      PSp 軌道を入れ替える**（全群では 1 軌道なので入れ替え先も同じ軌道）。
      補集合が 2-ovoid を保つこと自体は全群でも成り立つ（K1733 で assert）。

  **(6) グラフでは区別できない**: 両 PSp 類の代表の H は 20 頂点・4-正則・
      三角形なし・非二部で、spectrum は両方
      `{4, 2⁵, (√5−1)², 0⁵, (−2)⁵, (−√5−1)²}`、4-サイクル 10、5-サイクル 32、
      WL 1-refinement の色ヒストグラムは `[20]`。明示的な同型探索で
      **2 つの H は同型**。当初これを「埋め込み方の違い」と読んだが、訂正後の
      説明はもっと単純で、**両者は同じ Aut 軌道にある**ので同型で当然である。

  **(7) 何が区別するか（PSp 水準の不変量）**: 全 104,652 対について
      `|Y ∩ Y'| mod 3` を計算すると、同じ PSp 軌道の対はすべて ≡ 2、別の
      PSp 軌道の対はすべて ≡ 0、例外は 1 つも無い。ただしこれは **PSp 軌道の
      分離**であって Aut 軌道の分離ではない（Aut は 1 軌道）。固定代表 rep0 との
      交差数は、PSp 軌道 0 が `{5:16, 8:45, 11:80, 14:20, 20:1}`、軌道 1 が
      `{0:1, 6:20, 9:80, 12:45, 15:16}`。交差 0 がちょうど 1 個ある
      ＝ **Y と互いに素な 2-cover は Y の補集合ただ 1 個**。
      なぜ mod 3 で分かれるのかは分かっていない。
---

## 何をしたか

`K1716 (8)` の完全探索が与える q=3 の解集合（点側 0/432/0、直線側 36/324/36）を、
transvection が生成する群で軌道に分けた。閉包は位数 25920 で、
これは `Sp(4,3)/{±1} = PSp(4,3)` である。

ただし**これを「射影点への忠実作用の全体」としたのは誤りだった**。similitude
`λg`（`λ ∈ F₃^*`, `g ∈ Sp(4,3)`）は form を `λ²` 倍するだけで等方性を保つので
collineation であり、全群は `ΓSp(4,3)/F₃^*`（位数 51840）= `PO(5,3)` になる。
したがって 25920 は指数 2 部分群である。

## 訂正

`Q(4,3)` を quadric から直接構成し（`K1733`）、反射の閉包として位数 51840 の
全群を実際に作り、324 個の 2-ovoid を分解した。結果は **1 軌道（固定群 160）**。
`51840/160 = 324` と `25920/160 = 162` は同じ固定群から整合するので、
2 つの実測は矛盾せず、**162+162 は指数 2 部分群の分解**である。

軌道は群を拡大すると合流するだけで分裂しないから、単一軌道だった spread 36・
3-cover 36・2-ovoid 432 の主張は訂正後も有効である。壊れるのは 2-cover の
2 類だけ。

## 何が面白いか

当初「2 類は導出グラフ H が同型なのに非同値」という不思議な状況を報告したが、
訂正後は逆で、**同型なのは同じ Aut 軌道にあるから**。したがって
「グラフで区別できない 2 類」は存在せず、PSp 水準の `|Y ∩ Y'| mod 3` 分離は
部分群の coset 構造を反映している。

## 範囲と限界

q=3 のみ。群の同定を訂正した（PSp 25920 は指数 2、全群は 51840）。
q=7 や一般 q の軌道分解は行っていない。`|Y ∩ Y'| ≡ 2 (mod 3)` は PSp 軌道に
対する有限計算の観察で証明ではない。奇数 q では全群が PSp の 2f 倍なので、
PSp で軌道を数えると同じ族が余分に分裂しうる、というのがこの訂正の一般教訓。
