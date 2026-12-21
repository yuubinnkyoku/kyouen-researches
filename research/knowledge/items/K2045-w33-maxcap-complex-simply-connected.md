---
id: K2045
title: "M(W(3,3)) は単連結 — edge-path 表示（生成元 501・関係式 3,240）の Tietze 消去で 501 個すべてが消え、残る関係式もすべて空語に潰れる。Δ も同じ 2 骨格なので π₁(Δ)=1。証明書 sha256 付き。消去は貪欲で語長上限に依存し、木を変えると既定上限 4,000 では stall するが、上限を 200,000 に上げれば同じ木でも通る（最長語 10,977）ので、stall は非自明の証拠にならない"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "pi_1 of the maximum-cap complex of W(3,3) is trivial"
- "M(W(3,3)) is simply connected"
- "the cap complex of W(3,3) is simply connected"
- "Tietze certificate: 501 generators eliminated, every relation collapses to the empty word"
- "a stall in the Tietze eliminator is not evidence of a nontrivial group"
- "最大 cap 複体は単連結"
- "キャップ複体の基本群は自明"
relations:
- type: depends_on
  target: K2033
  note: "M の定義（Δ から捕捉 4-cap 90 個を除いた 39,964 面）と 2 骨格の面数 40/540/3,240。本項はその 2 骨格の π₁ を計算する"
- type: depends_on
  target: K2034
  note: "除いた 90 個は 3 次元（4-cap は 4 点＝3-単体）なので 2 骨格は Δ と同一。したがって π₁(Δ)=π₁(M) が無条件で従う"
- type: related
  target: K1990
  note: "「Betti 数と critical 数だけでは homotopy 型が決まらない」という警告の裏返し。本項は homology では見えない不変量（π₁）を実際に計算した最初の項"
- type: related
  target: K1754
  note: "有限計算・観測・独立検証・証明の区別。本項の verdict は Tietze 変換が群を保つという定理に載る証明であり、stall は何も主張しない"
artifacts:
- path: research/experiments/w33-fundamental-group-20261210/pi1.py
  role: solver
  note: "presentation（極大木・生成元・三角形ごとの関係式）と tietze（生成元が 1 回だけ現れる関係式での消去、出現回数の索引、語長上限）。trivial のとき「生成元 0 かつ関係式 0」でなければ assert で落ちる"
- path: research/experiments/w33-fundamental-group-20261210/run.py
  role: solver
  note: "W(3,3) を F_3^4 の symplectic 形式から再構成し、cap 40,054・捕捉 4-cap 90・M 39,964 を assert。π₁(M) と b₁ の 2 経路（境界行列 rank / 表示の可換化）を計算し output/fundamental.json を書く"
- path: research/experiments/w33-fundamental-group-20261210/output/fundamental.json
  role: data
  note: "pi1_M = {status: trivial, generators: 501, relations: 3240, tree_edges: 39, max_word_length: 733, substitutions: 501, certificate_sha256: 9f0c7540d1df1526b1111b3a60e2d61c4b2b69b1c08cb7ca6a4aa0624097a7d5, b1_from_boundary: 0, b1_from_presentation: 0}。canonical JSON、sha256 523cff8139d53cc86f6f6965a371a4231f0b5fddc8a3b22211fa04562bee3d62、2 回連続実行で byte 一致"
- path: research/experiments/w33-fundamental-group-20261210/test_pi1.py
  role: verifier
  note: "31 テスト。較正は両方向（S²/S³/八面体/RP² の懸垂は trivial、トーラス・6 頂点 RP²・円周・垂れ辺付き 3 角形は stalled、抽象表示 ⟨a|a³⟩=Z/3・⟨a,b|ab⟩=Z・⟨a,b|[a,b]⟩=Z² は stalled）。加えて M と頂点リンクの判定が BFS 木と DFS 木で変わること（[trivial, stalled]）を固定し、b₁ の 2 経路一致・artifact sha256・リンク表・360 三角形の同定も検査する"
- path: research/experiments/w33-fundamental-group-20261210/README.md
  role: proof
  note: "方法（edge-path 表示と Tietze）、較正表、結果、交差検証、限界（表示依存・他の 7 複体は未計算・多様体性は未決）"
---

## 判定法

2 複体 `Y` の極大木 `T` を選ぶと、`π₁(Y)` は「`T` に無い辺」を生成元とし、三角形ごとに
1 本の関係式を持つ表示になる（`T` の辺は単位元に潰す）。この edge-path 表示は `T` に
依らない（標準定理）。`tietze` は関係式に**ちょうど 1 回**現れる生成元 `g` を見つけ、
`A g B = 1` から `g = A^{-1}B^{-1}` として全関係式に代入し、その関係式を捨てる。
これは Tietze 変換なので**群を保つ**：`trivial`（全生成元が消え、残る関係式が空語のみ）は
その表示が自明群を表すという証明である。`stalled` は何も主張しない。

安全弁を 2 つ入れてある。消去後に生成元が尽きたとき関係式が 1 本でも残れば assert で落ちる
（表示の取り違えはここで露見する）。`b₁` は境界行列の rank と表示の可換化 rank の
2 経路で計算し一致を要求する。ただし表示の可換化は `H₁` に等しいので**必ず一致する**；
食い違えばコードのバグである。独立な不変量の検査ではなく実装の整合性検査と読むこと。

## 較正

| 複体 | `π₁` | 判定 |
|:--|:--|:--|
| 四面体の境界 `S²`、4-単体の境界 `S³`、八面体 `ΣC₄`（6 頂点・12 辺・8 三角形） | 1 | `trivial` |
| `RP²` の懸垂（8 頂点・27 辺・40 三角形） | 1（構造的理由） | `trivial` |
| Császár トーラス（7 頂点） | `Z²` | `stalled` |
| 6 頂点 `RP²` | `Z/2` | `stalled` |
| 円周、3 角形 + 垂れ辺 | `Z` | `stalled` |
| `⟨a|a⟩`、`⟨a,b|ab,b⟩` | 1 | `trivial` |
| `⟨a|a³⟩`、`⟨a,b|ab⟩`、`⟨a,b|[a,b]⟩` | `Z/3`, `Z`, `Z²` | `stalled` |

`RP²` の懸垂は「`π₁=0` が構造的に正しいが 2 骨格は単体でない」硬い正例で、
6 頂点 `RP²` は `trivial` を絶対に返してはならない負例である。

## 結果

`M` の 2 骨格：40 頂点・540 辺・3,240 三角形。生成元 501（= 540 − 39）、関係式 3,240。

- 501 個すべてが消去でき、残った 2,739 本の関係式は**すべて空語に潰れる**。
- 証明書（消去列 `(生成元, 代入語)` の JSON の sha256）
  `9f0c7540d1df1526b1111b3a60e2d61c4b2b69b1c08cb7ca6a4aa0624097a7d5`、最長語 733。
- `b₁ = 0`（境界行列経路）かつ `b₁ = 0`（表示の可換化経路）。

よって `π₁(M(W(3,3))) = 1`。除いた 90 個は 3 次元（4-cap は 3-単体）なので 2 骨格は Δ と同一であり、
`π₁(Δ(W(3,3))) = 1` も同時に従う。

## guard 依存（この項の一番大事な但し書き）

初版はここを「表示依存」と書いたが、それは誤りだった。`M` の edge-path 表示は、木を
変えると既定の語長上限 `max_len=4000` の下では `stalled` になる。しかし上限を
`max_len=200000` に上げると**同じ DFS 木でも `trivial` になる**（最長語 10,977）。
つまり stall を生んでいたのは表示ではなく**上限**である。既定の木では最長語 733 で
収まるので上限に触れない。

したがって正しい但し書きはこうなる：

- `tietze` は貪欲で、語長上限と手数上限で打ち切られる。**`stalled` はその回の実行に
  ついての事実であって、群についての事実ではない。**上限を上げれば解ける stall がある。
- 公開している `π₁(M)=1` は stall の不在ではなく、501 手の消去**証明書**に載っている。
- 同じ理由で、他の盤や他の複体で stall した場合に「非自明」と読んではならない。

`artifact` の `trees` は 2 つの木（スタック順の深さ優先木と、隣接をソートした深さ優先木）
それぞれの判定と最長語を記録する：両方 `trivial`、最長語 733 と 10,977。
