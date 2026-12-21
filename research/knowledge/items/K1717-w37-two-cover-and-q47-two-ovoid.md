---
id: K1717
title: "W(3,7) の 2-cover を明示構成し独立検証した: 100 直線・各点ちょうど 2 本（{2:400}）、補集合は 6-cover（{6:400}）。W(3,q) と Q(4,q) は互いに双対な GQ なので m-cover of W(3,q) = m-ovoid of Q(4,q)（この辞書は K1692 が m=3 で実物を両方向に検証済み）であり、よって Q(4,7) に 2-ovoid と 6-ovoid が存在する。K1691 が記録した BLT Table 1 の q=7 の未決 {2,6} はどちらも実現し、既知 {1,3,4,5,7} と合わせて m=0..8 の全値が揃う。導出グラフ H は 100 頂点・8-正則・単純・三角形なし・非二部で、互いに素な 2 本の spread の和ではない。Q9.1 については何も主張しない"
kind: verification
status: verified
topics: [geometry, verification, provenance]
aliases:
- explicit 2-cover of W(3,7) with 100 lines and 2 lines through every point
- Q(4,7) has a 2-ovoid and a 6-ovoid
- the q=7 row of BLT Table 1 is complete
- the two-cover of W(3,7) is not a union of two disjoint spreads
- a two-cover was found by MIP on the point-line incidence matrix
- the last two gaps at q=7 on the line side are closed
relations:
- type: depends_on
  target: K1692
  note: "本項の結論は『m-cover of W(3,q) = m-ovoid of Q(4,q)』という双対辞書に乗っている。K1692 は FMX の Q(4,7) 3-ovoid（150 点、{3:400}）を Klein 対応で W(3,7) の 3-cover（150 直線、{3:400}）に移し、両側を明示座標で検証している。したがって辞書は m=3 で実物により確認済みであり、本項はその同じ辞書を m=2 に適用する。辞書そのものの証明（双対 GQ の incidence 反転）は 3 行の議論で、本項では再掲するが新規ではない"
- type: related
  target: K1691
  note: "K1691 は BLT Table 1 が Q(4,q) の m-ovoid の表であることを確定し、q=7 は既知 {1,3,4,5,7}・未決 {2,6} と記録した。本項は未決 {2,6} の両方を明示オブジェクトで実現する。ただし 2009 年以降の出版状況の変化は offline では確認できないので、『文献の未決が解けた』とは主張せず『本項の辞書と構成により Q(4,7) の m=2,6 が存在する』に留める"
- type: related
  target: K1708
  note: "K1708 の Singer 不変 census は直線側 m=2 を 0 としていた。本項のオブジェクトが存在するので、その 0 は『Singer 不変な 2-cover が無い』の意味で正しく、本項の 2-cover は Singer 不変でない。両者は矛盾しない"
- type: related
  target: K1687
  note: "K1687 は Q(4,9) を 4 本の互いに素な spread の合併と補集合で埋めた。k 本の互いに素な spread は k-cover を与え、双対で Q(4,q) の k-ovoid になる。素数 q=7 では Ball–Govaerts–Storme により 2 本も取れないので、この方法は m=2,6 に到達できない。本項の 2-cover は H が非二部、つまり 2 本の spread に分解しないので、この障害を実際に回避している"
- type: related
  target: K1716
  note: "K1716 は q=2,3,5 の両側スペクトルを決め、直線側が全 m になるという法則を与える。本項はその法則の q=7 側の 1 点（直線側 m=2,6 の実現）をオブジェクトで埋める"
artifacts:
- path: research/experiments/w3q-both-sides-spectrum-20261206/spectrum_mip.py
  role: solver
  note: "本体。F_q 上の交代形式 <x,y> = x1y2−x2y1+x3y4−x4y3 から 1-空間 400 個と totally isotropic 2-空間 400 本を作り、GQ(7,7)（各直線 8 点・各点 8 直線・2 点は高々 1 直線を共有・2 直線は高々 1 点を共有・交わる直線対が 400·8·7）を assert。transvection τ_a(x)=x+<x,a>a の群が点でも直線でも軌道 400/400（推移性）を確認してから x[0]=1 の対称性破りを使う。scipy.optimize.milp (HiGHS) で Nx = 2·1, x∈{0,1}^400 を解き 256.1 秒で解を得る"
- path: research/experiments/w3q-both-sides-spectrum-20261206/audit_two_cover.py
  role: verifier
  note: "spectrum_mip を import しない独立監査。GF(7) の逆元・400 点・400 直線・incidence を定義から書き直し、(1) 100 個の添字が相異なる、(2) 各 8 点集合が全ての対で直交しかつ 2 点の張る 2-空間に一致する（= 本当に等方直線）、(3) 各点がちょうど 2 本に載る {2:400}、(4) 補集合 300 本が {6:400}、(5) H が 8-正則・単純・三角形 0・非二部、を assert"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q7_line_m2.json
  role: data
  note: "解。status optimal、witness は 100 個の直線添字、histogram {2:400}、witness_ok true、time_limit 1500 秒に対し 256.1 秒、fixed_first true、transvection 軌道 400/400"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/audit_two_cover.json
  role: data
  note: "独立監査の結果。witness_size 100、point_histogram {2:400}、complement_histogram {6:400}、all_chosen_are_isotropic_lines true、H = {vertices 100, degree [8], triangles 0, bipartite false}"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q7_point_m3.json
  role: data
  note: "点側 m=3 (Q9.1) の 2400 秒走行。status timeout、witness なし。負の校正 (直線側 m=3 も timeout) があるので存在の否定ではない"
- path: research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q7_line_m3.json
  role: data
  note: "負の校正。直線側 m=3 を 900 秒回して timeout。この cell は K1692 が 150 本の 3-cover を構成して存在が確定しているので、timeout が存在の否定にならないことの実例"
- path: research/experiments/w3q-both-sides-spectrum-20261206/README.md
  role: data
  note: "実験の一次記録。両側スペクトル表、検証したこと・していないこと、H と共点補題のメモ"
scope: "q=7 の直線側（= 双対により Q(4,7) の点側）の m=2 と m=6 だけを対象にする。**Q9.1（W(3,7) の点側 m=3）については何も主張しない。**点側 m=3,5 は 2400 秒の MIP でも解けず未決のまま。さらに**同じ実装は直線側 m=3 でも 900 秒で解けない**（K1692 が 3-cover の存在を証明している cell で timeout する）ので、q=7 の timeout は存在について何の情報も持たない。双対辞書 m-cover of W(3,q) = m-ovoid of Q(4,q) は古典的であり本項の新規性ではない。BLT Table 1 の原文との照合、および 2009 年以降に同表が更新されたかは offline では確認できない。2-cover の個数・分類・Singer 不変でないことの直接確認（K1708 の 0 からの帰結としてのみ述べる）は行っていない。"
evidence: |
  **(1) 探索**: `N x = 2·1, x ∈ {0,1}^400`（N は 400 直線 × 400 点の接続行列、
      x は直線添字）を HiGHS で解いた。対称性破り `x[0] = 1` は、変換群の直線への
      作用が推移的（軌道 400/400 を計算で確認）なので WLOG として妥当。
      `optimal`、256.1 秒、`|Y| = 100 = 2(q²+1)`、全 400 点でちょうど 2 本。

  **(2) 独立監査**（別プロセス・別実装）: 100 本の添字は相異なり、各 8 点集合は
      64 対すべてが直交で、2 点の張る 2-空間に一致する（= totally isotropic 2-空間）。
      点ごとの被覆数ヒストグラムは `{2: 400}`、補集合 300 本は `{6: 400}`。
      よって W(3,7) の 2-cover と 6-cover が存在する。

  **(3) 双対**: W(3,q) と Q(4,q) は互いに双対な GQ だから、incidence を反転する
      全単射 φ で「直線集合 Y」を「点集合 φ(Y)」に移すと、点 p を通る Y の直線数が
      直線 φ(p) と φ(Y) の交点数になる。よって m-cover of W(3,q) = m-ovoid of Q(4,q)。
      この辞書が実物で正しいことは K1692 が m=3 で両方向に検証している。

  **(4) 帰結**: Q(4,7) に 2-ovoid（100 点）と 6-ovoid（300 点）が存在する。K1691 が
      記録した BLT Table 1 の q=7 行は既知 `{1,3,4,5,7}`・未決 `{2,6}` だったので、
      未決 2 値がどちらも実現し、`m = 0..8` の全値が揃う。

  **(5) 負の校正**: 同じ実装・同じ q=7 の幾何で、直線側 m=3 を 900 秒回すと
      `timeout`（`output/spectrum_q7_line_m3.json`）。しかし直線側 m=3 は K1692 が
      150 本の 3-cover を明示構成して存在を確定している cell である。つまり
      **存在が既知の cell でも timeout する**ので、点側 m=3 の 2400 秒 timeout は
      「解が無い」ことの証拠にはならない。この校正は m=2 で 256 秒かかったこと
      とも整合する（m が増えると難しくなる）。

  **(6) H の構造**: Y を頂点、点を辺とする導出グラフ H は 100 頂点・400 辺・
      8-正則・単純・三角形 0・**非二部**（監査で assert）。H が二部であることは
      Y が互いに素な 2 本の spread の和であることと同値なので、この 2-cover は
      spread の合併では作れない。素数 q で 2 本の互いに素な spread が取れない
      （K1692 が記録した Ball–Govaerts–Storme の読み）ことと整合する。
---

## 何をしたか

`W(3,7)` の点と直線を `F₇⁴` の交代形式 `<x,y> = x1y2 − x2y1 + x3y4 − x4y3` から
構成し（400 点・400 直線、`GQ(7,7)` を assert）、直線側の m-ovoid（= 各点をちょうど
m 本が通る直線集合）を `N x = m·1, x ∈ {0,1}^400` の整数計画として HiGHS で解いた。
`m = 2` で 100 本の解が 256.1 秒で出て、別実装の監査スクリプトが座標から
「100 本が全て等方直線」「各点ちょうど 2 本」「補集合が各点ちょうど 6 本」を
再確認した。

## なぜ Q(4,7) の話になるか

`W(3,q)` と `Q(4,q)` は互いに双対な一般四角形である。incidence を反転する全単射で
直線集合を点集合に移すと、「点 p を通る選ばれた直線の本数」が「直線 φ(p) と選ばれた
点集合の交点数」になるので、m-cover と m-ovoid が対応する。この辞書は K1692 が
`Q(4,7)` の 3-ovoid と `W(3,7)` の 3-cover の間で実物を用いて両方向に確認している。
したがって本項の 2-cover は `Q(4,7)` の 2-ovoid であり、補集合は 6-ovoid である。

## 範囲と限界

対象は `W(3,7)` の**直線側** m=2,6 であって、**点側 m=3（Q9.1）ではない**。Q9.1 に
ついては何も主張しない。点側 m=3,5 は同じ実装で 2400 秒かけても解けず、本項の
時点で未決である。しかも同じ実装は直線側 m=3 でも 900 秒で解けない。直線側 m=3 は
K1692 が 150 本の 3-cover を構成して**存在が確定している** cell なので、この timeout
は「解が無い」ことの証拠にならず、点側 m=3 の timeout も同じく何も言わない。
つまりこの整数計画は q=7 の m=3 を判定する道具になっていない。双対辞書は古典的で
新規性は無い。BLT Table 1 の q=7 の未決が
2009 年以降に埋められていないかは offline では確認できないので、「文献の未決を
解いた」ではなく「本項の辞書と構成により `Q(4,7)` の m=2,6 が存在する」と述べる。
