---
id: K2061
title: "W(3,3) 最大 cap 複体のリンク 9 型のうち 4 型は完全に S⁰ 分解でき（深さ 4/3/2/1：16-cell・八面体・C₄・S⁰）計算なしに球面、5 型（27/18/12 頂点の S⁵/S⁴/S³・8 頂点 S²・C₅）は懸垂でない。8 頂点 S² は f-vector が ΣC₆ と一致するが ΣC₆ ではない。非懸垂 5 型の縮約 Betti は 2 ≤ p ≤ 97 の 25 素数すべてで球面（K2060 の p ≤ 7 を拡張）"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "four of the nine link types of M(W(3,3)) decompose completely into S^0 factors"
- "the eight-vertex S^2 link is not the suspension of a six-cycle"
- "five link types are not suspensions"
- "no p-torsion in the links for every prime up to 97"
- "リンクの join 分解"
- "8 頂点 S² は ΣC₆ ではない"
relations:
- type: depends_on
  target: K2046
  note: "9 型の一覧・f-vector・縮約 Betti・3 型が join であること。本項は懸垂判定を直接行って残りを決着し、8 頂点 S² が ΣC₆ でないことを示す（K2046 が留保した f-vector 一致と同型の区別の実例）"
- type: depends_on
  target: K2060
  note: "p ≤ 7 の 4 素数。本項は同じ縮約 Betti を 2 ≤ p ≤ 97 の 25 素数で計算し、範囲を広げる"
- type: depends_on
  target: K2059
  note: "4 盤の π₁ 国勢調査と疎消去 rank_fp。rank_fp と reduced_betti をそのまま使う"
- type: related
  target: K2033
  note: "リンクが球面であることの mod 2 の土台。本項は 4 型を懸垂として同型込みで確定し、5 型の素数範囲を広げる"
artifacts:
- path: research/experiments/w33-link-joins-20261210/run.py
  role: solver
  note: "facets_of（frozenset の包含で極大面）、suspension_apices（頂点対 {a,b} に対し X のファセット集合が {a}∪G, {b}∪G と一致するかを検査）、join_decomposition（S⁰ 因子を再帰的に剥がす）、および非懸垂型の 2 ≤ p ≤ 97 の縮約 Betti"
- path: research/experiments/w33-link-joins-20261210/output/joins.json
  role: data
  note: "links（9 型の suspension_depth, steps, residue_dim, residue_vertices, residue_f_vector, faces_with_this_vertex_count）、primes（25 個、97 まで）、hard_types（非懸垂 5 型の betti と primes_disagreeing=[]）。canonical JSON、sha256 e3ef2857352ce6826827aaf5ac826859e760fd8ce5b0a9b8472de02c24c48d7a、2 回連続実行で byte 一致"
- path: research/experiments/w33-link-joins-20261210/test_joins.py
  role: verifier
  note: "13 テスト。facets_of の包含判定（tuple の < を使う誤りの回帰）、C₄ が深さ 2・C₅ が非懸垂、八面体が深さ 3、16-cell が深さ 4、単体が非懸垂、深さの固定表、非懸垂 5 型の同定、p ≤ 97 の 25 素数で不一致 0、多重度の和"
- path: research/experiments/w33-link-joins-20261210/README.md
  role: proof
  note: "判定法（flag 仮定不要）・結果表・8 頂点 S² の解決・符号/包含の落とし穴・限界"
---

## 判定法

`X = ΣY`（頂点 `a`, `b`）であるとは、`X` のファセット集合が
`{a} ∪ G` と `{b} ∪ G`（`G` は `Y = X[V∖{a,b}]` のファセット）の全体に一致すること。
これは flag 仮定を要さないので、K2046 が使った「1-骨格の補グラフ」判定より広い。
全頂点対を試し、正なら `Y` に再帰する。正の判定は証明である。

## 結果

| 型（面/頂点） | 次元 | 深さ | 残り | 読み |
|:--|--:|--:|:--|:--|
| 1/27 | 5 | 0 | — | 非懸垂 |
| 2/18 | 4 | 0 | — | 非懸垂 |
| 3/8 | 3 | 4 | 点 | `S⁰*S⁰*S⁰*S⁰`（16-cell） |
| 3/12 | 3 | 0 | — | 非懸垂 |
| 4/6 | 2 | 3 | 点 | `S⁰*S⁰*S⁰`（八面体） |
| 4/8 | 2 | 0 | — | 非懸垂 |
| 5/4 | 1 | 2 | 点 | `S⁰*S⁰`（`C₄`） |
| 5/5 | 1 | 0 | — | 非懸垂 |
| 6/2 | 0 | 1 | 点 | `S⁰` |

- 深さ ≥ 1 の 4 型は計算なしに球面。K2046 が f-vector の一致として書いた 2 型
  （16-cell・八面体）はここで**同型として**確定する。
- **8 頂点 `S²`（`f = (8,18,12)`）は `ΣC₆` ではない。** f-vector は `ΣC₆` と一致するが、
  懸垂の頂点対が存在しない。さらに**同型でもない**：ファセット次数の列が
  `[4,4,4,4,5,5,5,5]` で、`ΣC₆` の `[4,4,4,4,4,4,6,6]` と一致しない（独立に再計算）。
  f-vector 一致が同型を意味しないことの実例。
- 27・18・12 頂点の `S³` も非懸垂。

## p ≤ 97

非懸垂の 5 型について、2 ≤ p ≤ 97 の 25 素数すべてで縮約 Betti が F₂ の値（球面）と
一致する。K2060 の `p ≤ 7` を `p ≤ 97` に広げる。不一致 0。

## 落とし穴

`facets_of` で `f < g` と書くと **tuple の `<` は辞書順**なので極大判定が壊れ、全型が
「非懸垂」と出た。`frozenset` の `⊂` が正しい。この誤りは round 70 に自分で確かめた
16-cell の分解と矛盾することで発見した（回帰テスト済み）。

## 限界

- 「非懸垂」は懸垂でないことの証明であり、一般の join でないことの証明ではない。
- torsion は p ≤ 97 のみ。
- 各複体の分解が最大であることは示していない（深さは貪欲に剥がした結果）。
