---
id: K2520
title: "GQ(2,4) の 27 点は三次曲面上の 27 直線で、共線 = 交わる、GQ の 45 直線 = 45 三接平面 — 古典的な同型だが本コーパスには無かったので、5 体上の blow-up 模型と Fermat 三次 x³+y³+z³+t³=0 の 2 通りで作り、H(3,4) の双対と同型であることを検査して記録した。6-cap = sixer が 72 個、互いに交わらない 2 つの sixer の各直線が相手のちょうど 5 本と交わる関係が完全マッチングになり 36 double six に組む（これが 72 の理由）。先行記録 w37-k53-20261202 の「F_4 では最大 12 直線」という負の結果は探索予算の産物で、Fermat 三次が 27 本すべてを持つ"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- GQ(2,4) is the 27 lines of a cubic surface, collinearity is meeting
- the 45 lines of GQ(2,4) are the 45 tritangent planes of the cubic surface
- sixers of a cubic surface are the 6-caps of GQ(2,4); 72 sixers form 36 double sixes
- the Fermat cubic x^3+y^3+z^3+t^3 over F_4 has 27 rational lines
- a recorded search negative over F_4 was a budget artefact
- 三次曲面の 27 直線としての GQ(2,4)
- sixer と double six、三接平面
relations:
- type: related
  target: K1865
  note: "K1865 が「GQ(2,4) はサイズ 6 の極大 cap を 72 個持つ」と既に書いている。本項はその 72 を sixer と同定し、なぜ 72 なのかを 36 double six の完全マッチングとして与える。数 72 自体は本項の新規性ではない"
- type: related
  target: K1867
  note: "K1867 の「5: 216、6: 72」は極大 cap の個数。本項は 5-cap 全体が 648 で、そのうち 216 が極大、差 432 = 6·72 が sixer に延びる分であることを検査した。216 と 72 の値は K1867 が先"
- type: depends_on
  target: K2489
  note: "K2489 は GQ(2,4) の非共線グラフを Schläfli グラフ srg(27,16,10,8) と同定している。本項はその補グラフ（共線グラフ）を三次曲面の直線の交わりとして実現する。同じ盤を別の幾何で作っている"
- type: verifies
  target: K2519
  note: "本項の盤の cap 多項式 [1,27,216,720,1080,648,72] は K2519 の GQ(2,4) 行と同じ。K2519 が real-rooted を主張する唯一の盤を、本項は別の構成（三次曲面）から再現する"
- type: related
  target: K1971
  note: "K1971 は点側と直線側の双対辞典を持つ。本項の辞典は三次曲面の直線と三接平面で、GQ(2,4) の 45 直線が三接平面にあたる"
artifacts:
- path: research/experiments/w3q-cubic-lines-20261216/pg2.py
  role: solver
  note: "GF(p^m) の表、PG(2,q)、5 点で決まる二次曲線（斉次 2 次の 6 次元空間の 1 次元核）、射影正規化"
- path: research/experiments/w3q-cubic-lines-20261216/cubic.py
  role: solver
  note: "6 点 blow-up の 27 直線。交点数は因子類 D = aH − Σ b_k E_k と D·D' = a a' − Σ b_k b'_k で計算する。E_i は b_i = −1。H(3,4) を Hermite 形式から作り、双対の 27 点を作る"
- path: research/experiments/w3q-cubic-lines-20261216/fermat.py
  role: solver
  note: "PG(3,q) の直線の全列挙と、三次形式の零点としての直線判定。monomials は指数ベクトルで、座標番号と混同しない"
- path: research/experiments/w3q-cubic-lines-20261216/caps.py
  role: solver
  note: "cap 数の全列挙、Sturm 列、log-concavity、有理根、sixer と double six の数え上げ"
- path: research/experiments/w3q-cubic-lines-20261216/run.py
  role: solver
  note: "60 ゲート。5 体の blow-up、3 体の Fermat 模型、H(3,4) との同型、古典量、極大 cap、F_5 の障害"
- path: research/experiments/w3q-cubic-lines-20261216/output/model.json
  role: data
  note: "digest eddfd9f466c967fb9d7a9909f3b9cf08ef0960a7634f0bafb90a20749b441885、60 ゲート 0 失敗。3 回連続で同一 digest"
- path: research/experiments/w3q-cubic-lines-20261216/test_cubic.py
  role: verifier
  note: "31 tests。GF(4) の表、PG(2,q) の点と直線の数、二次曲線が q+1 点、因子類の自己交点数 −1 と各行の和 10、Fermat の 27 直線と F_5 の 3 直線、C_5 と K_3 と空グラフでの cap 数の手計算較正、Sturm の既知根"
- path: research/experiments/w3q-cubic-lines-20261216/mutate.py
  role: verifier
  note: "8 変異体: 7 kill、1 は同値（0 係数の skip は値を変えない）と記録"
- path: research/experiments/w3q-cubic-lines-independent-20261216/REPORT.md
  role: verifier
  note: "独立実装（別プロセス・別コード）。`H(3,4)` の双対と `F_25` 上の Fermat 三次の直線という 2 経路で同じ盤を作り、明示的な全単射を 729 頂点対すべてで検査。cap 多項式は 2 経路 × 3 アルゴリズムで一致。本項の 27 直線・45 三接平面・72 sixer を独立に再現した"
scope: "GQ(2,4)（27 点 45 直線）と、その上の cap 複体。blow-up 模型は GF(4)・GF(7)・GF(8)・GF(9)・GF(11)、Fermat 模型は GF(4)・GF(7)・GF(5)（GF(5) は立方根が無いので 3 直線のみ）。他の盤（W(3,3)・H(3,4)・Q(4,3)）は本項の対象外で、K2519 と K2513 が持つ。"
evidence: "同型: blow-up 模型の共線グラフ、Fermat 模型の共線グラフ、H(3,4) の双対の共線グラフの 3 つがすべて srg(27,10,1,5) で、明示的な全単射で結ばれる（ゲート blowup-isomorphic-to-GQ24、fermat-model-isomorphic-to-blowup、same-graph-*）。古典量: 27 直線、3-clique（三接平面）45、4-clique 0、sixer 72、double six 36、極大 5-cap 216、5-cap 全体 648。交点数を平面の有理点の数で代用してはいけないこと: q=4 では不一致が 30/210 で、すべて (L_ij, C_i) 型（K2521）。F_5: PG(2,5) の 6-arc 3100 個すべてが二次曲線上なので一般位置の 6 点が存在しない（Segre の定理）。Fermat 三次が F_4 で滑らかなこと: 偏導関数は (3x_i²) = (x_i²)（標数 2）で原点以外で消えない。"
---

## 主張

`GQ(2,4)`（27 点、45 直線、`srg(27,10,1,5)`）の点集合は、滑らかな三次曲面 `S ⊂ PG(3)` の 27 直線と同一視できる。この同一視で

| GQ(2,4) | 三次曲面 `S` | 個数 |
| --- | --- | --- |
| 点 | 直線 | 27 |
| 点 `p`, `q` が共線 | 対応する 2 直線が交わる | — |
| 直線 | 三接平面（3 直線を載せる平面。3 直線は三角形をなすとは限らない — K2523） | 45 |
| `k`-cap | 互いに交わらない `k` 直線 | — |
| 最大 cap（6 点） | sixer | 72 |
| double six | 互いに交わらない 2 sixer で各直線が相手の 5 本と交わる対 | 36 |

これは古典的である（Schläfli、Cayley–Salmon、近年では Saniga–Planat–Pracna,
*The Veldkamp Space of GQ(2,4)*, arXiv:0903.0715）。本項の内容は発見ではなく、
**本コーパスにこの辞典が無かったので、形式から作って検査した上で記録する**ことである。

## 2 通りの構成

**blow-up 模型。** `PG(2,q)` の一般位置の 6 点 `P_0..P_5` を blow up する。27 直線は

| 族 | 定義 | 個数 |
| --- | --- | --- |
| `E_i` | 例外因子 | 6 |
| `L_ij` | 直線 `P_iP_j` の固有変換 | 15 |
| `C_i` | `P_i` 以外の 5 点を通る二次曲線の固有変換 | 6 |

交点数は因子類 `D = aH − Σ_k b_k E_k` と `D·D' = a a' − Σ_k b_k b'_k` で計算する。
`E_i` は `b_i = −1`（この符号を落とすと次数が {0,5,8} になる）。結果として各直線は
ちょうど 10 本と交わる。GF(4)・GF(7)・GF(8)・GF(9)・GF(11) のいずれでも
`srg(27,10,1,5)` が出て、5 つは互いに同型である。

**Fermat 模型。** `x³+y³+z³+t³ = 0` は `F_4` 上滑らか（偏導関数は `(x_i²)`）で、
`F_4` 有理な直線をちょうど 27 本持つ。`PG(3,4)` の 85 点・357 直線を全列挙して
零点判定で数えると 27 本、3-clique が 45、共線グラフが `srg(27,10,1,5)`。
`F_7` でも 27 本。`F_5` では 3 本だけになるが、これは `F_5^*` の位数が 4 で
1 の原始立方根が無いことによる。

## 先行記録の負の結果は探索予算の産物

`research/experiments/w37-k53-20261202/independent_other_gq/` は `F_4` 上の三次形式を
4000 個ランダムに試して `best line count: 12`、`{"ok": false, "best": 12}` を残している
（`out_GQ24.json`、`log_gq24.txt`）。上の Fermat 三次は 1 つの明示的な形式で 27 本すべてを
持つので、この負の結果は「`F_4` に存在しない」ではなく**探索が届かなかった**ことを意味する。
当時の記録は一次資料として残し、本項は結論だけを訂正する。

## 数 72 の理由

72 は K1865 と K1867 がすでに cap の個数として持っている。本項が加えるのは
**なぜ 72 なのか**である。互いに交わらない 2 つの sixer `S, T` について、
`S` の各直線が `T` の何本と交わるかのプロファイルを全部で数えると

| プロファイル | 対の数 |
| --- | --- |
| `(5,5,5,5,5,5)` | 36 |
| `(2,2,2,5,5,5)` | 720 |

`(5,5,5,5,5,5)` の関係は各 sixer について**ただ 1 つの相手**を与えるので（ゲート
`sixer-partner-unique`）、72 sixer は 36 対に割れる。これが double six の 36 である。
なお「各直線が相手のちょうど 2 本と交わる」という条件では 0 対になる。この条件を
先に試して 0 が出たことが、正しい条件を特定する手がかりになった。

5-cap については、全体 648 のうち 216 が極大（どの 6-cap にも含まれない）で、
差の 432 = 6·72 が sixer に延びる分である。216 と 72 は K1867 の公表値と一致する。

## 限界

* 辞典自体は古典。新規性は「形式から作って検査した計算」と「先行する負の記録の訂正」にある。
* `10080` 対 `10800`（層 6 での `W(3,3)` と `Q(4,3)` の分離）は本項でも計算するが、
  値は K1972 と K2077 が先である。本項は主張しない。
* 本項はホモロジーについて何も言わない。`χ = 1 − Z(−1) = 27` は K2111 の公表値との
  照合だけである。
* `W(3,q)` 族や `H(3,4)` を三次曲面で実現する話は無い。`H(3,4)` は `GQ(2,4)` の双対
  としてのみ現れる。
