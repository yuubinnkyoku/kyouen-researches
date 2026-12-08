---
id: K1867
title: "H(3,4)（位数 (4,2)、45 点）の完備 cap スペクトルは点側 {5:216, 7:4320, 9:200}・直線側 {5:216, 6:72}（両側とも全数・各層の profile は一意）— エルミート曲面の spectrum 問題の q=2 完全解、ovoid 200 = 平面切断 40 + 非平面 160、spread は 0"
kind: computation
status: computed
topics: [geometry, maximal-safe]
aliases:
- complete maximal partial ovoid spectrum of H(3,4)
- saturation spectrum of the Hermitian quadrangle H(3,4) and its dual GQ(2,4)
- 216 caps of size 5, 4320 of size 7, 200 ovoids of size 9
- plane ovoids 40 and tripods 160 of H(3,4)
- H(3,4) has ovoids but no spread
relations:
- type: related
  target: K1866
  note: "Theorem D（K1866）の等号 profile が全数で実現している：サイズ 5 = s+1 の 216 個は (n_1,n_3) = (30,10) = (qk(q²−1), qk)、サイズ 9 = st+1 の 200 個は (0,0,36) = ovoid profile。直線側 GQ(2,4) は s+1 = 3 を達成せず、その理由は t ∤ s(s+1)（4 ∤ 6）として K1866 の系で説明できる"
- type: related
  target: K1517
  note: "K1517 が同じ盤を別の問い（二重鉛筆のブロッキング数）で使い、45 点 / 27 直線、q=3 で 280 / 112、共線対の perp 合併 2st+s+1 = 21（q=3 で 64）、および『GQ(2,4) に ovoid が無い ⟹ H(3,4) に spread が無い』を記録した。本項の実験はこの 4 つの数値を独立な構成（GF(q²) の Hermite 形式）から再現し、spread 0 も全数で確認した"
- type: related
  target: K1864
  note: "K1864 は自己双対な GQ では双対が極大 cap を極大 partial spread に写すので両側のスペクトルが一致する、という定理。H(3,4) は自己双対でなく（W(3,4) とは別の盤）、ここで初めて両側が食い違う例が出た：点側 {5,7,9} 対 直線側 {5,6}。共有するのはサイズ 5 の 216 個だけ"
- type: related
  target: K1865
  note: "K1865 の C2『q 偶数なら極大サイズはすべて奇数』に反例の材料を与える。同じ q=2（標数 2）の双対盤 GQ(2,4) はサイズ 6 の極大 cap を 72 個持つので、C2 は q だけの関数ではありえない。H(3,4) 側は {5,7,9} で全奇数なので、偶奇は盤の構造（自己双対性や (s,t)）に依存する"
- type: related
  target: K1832
  note: "K1832 は W(3,q) の直線側（Q(4,q)、同じく自己双対）が床 q+1 を達成しないことを q=3 で示した。本項の直線側は自己双対でない盤の直線側で、スペクトル全体が食い違う。両者を合わせると『点側と直線側の一致は自己双対性に由来する』という K1864 の主張が両方向から検証される"
- type: related
  target: K1831
  note: "K1831 の最小サイズ則（W(3,q) で q+1、q²(q²+1) 個）は symplectic 盤の性質で、Hermitian 盤では最小が q²+1 = s+1 になる（個数も 216 ≠ q²(q²+1) = 272）。同じ『s+1』でも盤が変われば個数は変わる"
artifacts:
- path: research/experiments/h34-saturation-20261208/herm.py
  role: solver
  note: "H(3,q²) を GF(q²) 上の Hermite 形式 h(x,y) = Σ x_i^q y_i から構成する。点 = 等方 1-空間、共線 = h = 0、直線 = 全点等方な射影直線。GQ の公理（1 直線 q²+1 点・1 点 q+1 直線・2 点は高々 1 直線を共有・2 直線は高々 1 点を共有）と両側の SRG パラメータを assert する。q=2,3,4 の既約多項式を記録"
- path: research/experiments/h34-saturation-20261208/run.py
  role: solver
  note: "両側の全数 census（domination lookahead 付き）、平面の切断サイズ census、ovoid の平面/非平面分割、spread の全数、モーメント床、doily の再計算を 1 つの byte-stable JSON に書く。全 5,050 個の極大 cap で 4 恒等式を assert し、落ちれば JSON を書かない"
- path: research/experiments/h34-saturation-20261208/test_h34.py
  role: verifier
  note: "15 テスト。うち IndependentEnumeration は枝刈りなしの all_caps + 極大フィルタで両側の census を再導出し、完全一致を要求する（216/4320/200 と 216/72）。Literature は公開値 216/72 と K1462 の doily {3:20, 5:6} を検査する"
- path: research/experiments/h34-saturation-20261208/output/h34.json
  role: data
  note: "全数値。point_side.counts = {5:216, 7:4320, 9:200}、line_side.counts = {5:216, 6:72}、ovoids = 200（平面 40・非平面 160、span 次元 {3:40, 4:160}）、planes.section_size_histogram = {9:40, 13:45}、spreads = 0。sha256 e46a45ed785dfb0b8e07c42bac4d39907f6d26cf66965df9fb8fcf4f6fdb0c2a"
- path: research/experiments/h34-saturation-20261208/README.md
  role: manifest
  note: "結果表・較正・未解決（q=3 の最小は未決定）・manifest（6 ファイルの sha256）"
scope: "H(3,4)（45 点・27 直線・位数 (4,2)）の点側とその双対 GQ(2,4)（27 点）の全極大 cap。両側とも全数・完全。q=3（H(3,9)、280 点）は K1866 の区間 [10,28] だけが証明済みで最小は未決定（全数は未計算）。q ≥ 4 は未計算。"
evidence: "点側: 45 点の全極大 cap は 4,736 個でサイズ {5:216, 7:4320, 9:200}。禁止サイズは 6, 8, 10 以上。各層の外点 profile は一意：5 → (n_1,n_2,n_3) = (30,0,10)、7 → (9,12,17)、9 → (0,0,36)。直線側（= H(3,4) の極大 partial spread）: 27 点の全極大 cap は 288 個で {5:216, 6:72}。ovoid: サイズ 9 の 200 個はすべて 27 直線とちょうど 1 点で交わる（真の ovoid）。うち 40 個は平面内にあり、それは H(3,4) と 9 点（unital）で交わる 40 個の平面の切断そのもの（残り 45 平面は 13 点で交わる）。160 個は 4 次元全体に張る。spread（9 本の互いに交わらない直線による 45 点の分割）は 0 個。較正: 直線側 {5:216, 6:72} は arXiv:2211.16580 §4.1 の q=2 全数（216 maximal skew sets of size 5, 72 of size 6）と一致。ovoid 200 と 40/160 分割は Brouwer–Wilbrink（Saniga arXiv:1001.0659 が plane ovoids 40 と tripods 160 として引用）と一致。doily {3:20, 5:6} は K1462 と一致。K1517 の 45/27・280/112・perp 合併 21/64 を独立構成から再現。機械検査: 全 5,050 個（H(3,4) 4,736 + GQ(2,4) 288 + doily 26）で極大性・cap 性・3 モーメント・欠損重みの 4 恒等式が厳密成立。枝刈りなし列挙との完全一致、2 回の実行が byte 一致（sha256 e46a45ed…）、15 テスト通過。文献状況: Giuzzi (arXiv:1210.2600) は『H(3,q²) の完備 cap のサイズスペクトルを決めるのは未解決問題』と明記しており、本項は q=2 での完全解。Metsch の予想『q 偶数で q²+1 と q²+q+1 の間に極大 partial ovoid は無い』は q=2 で成立（サイズ 6 不在）。Klein–Metsch『ovoid でない最大の極大 partial ovoid は q³+1−q』は q=2 で 7 となり、実測の第 2 層 7 と一致。"
---

## 盤

`H(3,q²)` は `PG(3,q²)` 内の Hermite 曲面で、一般化四角形 `GQ(q²,q)`。
`q = 2` では 45 点・27 直線、位数 (4,2)。点グラフは `SRG(45,12,3,3)`、
双対 `GQ(2,4)` の点グラフは `SRG(27,10,1,5)`（両方 assert 済み）。
極大 cap = これ以上点を加えられない pairwise 非共線集合 = 極大 partial ovoid。

## 結果（両側とも全数）

| 盤 | 点 | 極大サイズ（個数） |
|---|---:|---|
| `H(3,4)` 点側 | 45 | **5: 216、7: 4320、9: 200** |
| `GQ(2,4)` 点側 = `H(3,4)` の極大 partial spread | 27 | **5: 216、6: 72** |

点側で存在しないサイズ：`6, 8` および `10` 以上。合計 4,736 個。
直線側で存在しないサイズ：`3, 4, 7, 8, 9`。合計 288 個。
両側が共有するのはサイズ 5 の 216 個だけ。この一致（`5:216` が両側で同数）は
`6³` という以上の意味を本項では持たない：点側では 1 点あたり 24 個、直線側では
1 点あたり 40 個で、軌道分解もしていない。同数である理由は未解明。

## 各層の profile は一意

`n_i` = cap の外で cap のちょうど `i` 点と共線な点の数。

| サイズ | `(n_1, n_2, n_3)` | 意味 |
|---:|---|---|
| 5 | `(30, 0, 10)` | `k = s+1`。`K1866` の Theorem D が強制する `(qk(q²−1), qk) = (30,10)` に一致 |
| 7 | `(9, 12, 17)` | 中間層。強制されない唯一の層 |
| 9 | `(0, 0, 36)` | `k = st+1`。ovoid profile（外点はちょうど `t+1 = 3` 点を見る） |

層の中で profile が分かれることはない（各層 distinct = 1）。したがって
profile による軌道分離はこの盤では何も与えない。

## ovoid 200 = 平面 40 + 非平面 160

* サイズ 9 の 200 個はすべて 27 直線とちょうど 1 点で交わる＝真の ovoid。
* `PG(3,4)` の 85 平面のうち、`H(3,4)` と 9 点（unital）で交わるものは 40 個、
  13 点で交わるものが 45 個。**平面切断は ovoid である**（unital の 2 点は
  決して共線でない）。逆に平面内の ovoid は 9 点 = 切断そのもの。よって
  平面 ovoid はちょうど 40 個。
* 残り 160 個は平面に含まれず `PG(3,4)` 全体に張る。
  この 40/160 は Brouwer–Wilbrink の 2 軌道（plane ovoids 40、tripods 160）と一致する。
* **spread は 0 個**（9 本の互いに交わらない直線で 45 点を分割する方法はない）。
  すなわち `H(3,4)` は ovoid を持ち spread を持たない。

## なぜこの盤が q=2 で「文献だけで」閉じるか

一般の `q` について既知の 3 つの境界は

* 最小 `= s+1 = q²+1`（De Winter–Thas 4.1、q 偶数での達成は Cossidente–Korchmáros）、
* ovoid でない最大 `= q³+1−q`（Klein–Metsch）、
* ovoid `= q³+1`、

であり、`q = 2` では `q²+1 = 5`、`q³+1−q = 7`、`q³+1 = 9` となって
**3 つがちょうど 5, 7, 9 に重なる**。さらに Metsch の予想
「`q` 偶数で `q²+1` と `q²+q+1` の間に極大 partial ovoid は無い」が
`q = 2` では「6 は無い」になる。よって `q = 2` のスペクトルは
文献の境界だけから `{5,7,9}` に絞られ、本項の全数がその各点の存在と個数を与える。
`q ≥ 3` では `q²+q+1 < q³+1−q` なので境界が重ならず、gap を自分で決める必要がある。

## パリティ予想への影響

`K1865` の C2「`q` 偶数なら極大サイズはすべて奇数」について、同じ `q = 2`
（標数 2）の双対盤 `GQ(2,4)` はサイズ 6 の極大 cap を 72 個持つ。したがって
C2 は `q` だけの関数ではありえず、盤の構造（自己双対性や `(s,t)`）に依存する。
`H(3,4)` 側が全奇数 `{5,7,9}` であることは C2 と矛盾しないが、C2 の根拠を
「`q` が偶数だから」に置くことはできない。

## 限界

* `q = 3`（`H(3,9)`、280 点）は未計算。`K1866` が `10 ≤ k ≤ 28` を証明するだけで、
  最小が 10 かは未決定。k = 10, 11, 12 の厳密判定は 400,000 ノードの予算を
  超え（各 8–25 秒）、greedy/repair は 20 で止まる（これは上界であって最小ではない）。
* 中間層 7（= `q²+q+1`）の幾何的記述は未取得。サイズ・個数・profile のみ。
* 4,320 個の軌道分解は未計算。
* `q ≥ 4` については何も言わない。
