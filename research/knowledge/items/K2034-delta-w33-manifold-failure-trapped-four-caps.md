---
id: K2034
title: "Δ(W(3,3)) が多様体条件に失敗するのはちょうど 90 個の捕捉 4-cap の閉包 1,030 面だけ — 40 頂点のリンクは S⁵∨9S² の Betti ベクトル、540 辺は S⁴∨S¹ の Betti ベクトル、360 三角形は 2 成分、90 個の 4-cap 自身は 4 頂点のファセット。M = Δ からその 90 面を除いたものが多様体で、6 次元ホモロジー多様体の部分複体としては最大。欠陥は捕捉層の閉包に閉じている"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- Delta(W(3,3)) fails the manifold condition exactly at the trapped four-caps
- the 90 trapped four-caps are the defect of the cap complex
- M is Delta minus 90 four-caps, and that is the largest 6-dimensional mod 2 homology-manifold subcomplex of Delta (not a minimal repair)
- 捕捉 4-cap が多様体条件の欠陥
- 1,030 面の失敗
relations:
- type: depends_on
  target: K2033
  note: "リンク球面判定と census の実装、および M が 0 失敗であること。本項は同じ実行の Δ 側（1,030 失敗）を読む"
- type: depends_on
  target: K1890
  note: "層 4 の捕捉数 90（と拡張スペクトル `{0: 90, 12: 6480, 8: 2880}`）。本項の失敗集合はこの 90 個の閉包と集合として一致する"
- type: depends_on
  target: K1463
  note: "W(3,3) の極大 cap はサイズ 4 が 90 個、サイズ 7 が 2,880 個。Δ のファセットは 2,880 + 90 = 2,970 個で、この 2 値から作れる"
- type: depends_on
  target: K2021
  note: "Δ の重み 1 コサイクル 90 個（= 極大 4-cap）と同じ 90 個。本項はそれがリンクの失敗として現れることを示す"
- type: related
  target: K1972
  note: "双対盤 Q(4,3) 側の P（部分 spread 複体）も閉多様体ではない（β が 2 次と 3 次に散る）。8 複体と Σ/P のうち閉多様体になりうるのは M(W(3,3)) だけ"
artifacts:
- path: research/experiments/w33-maxcap-homology-manifold-20261210/output/links.json
  role: data
  note: "w33.delta.by_size（サイズ別リンク f-vector と Betti の多重集合）、failure_sizes={1:40,2:540,3:360,4:90}、failure_modes（サイズ・リンク Betti・要求次元・個数）、failures_equal_trapped_closure=true。canonical JSON、sha256 8ba562fa13ed212ab15663cd40a472b69de4f123d599a9ffb6a1830a9c025f11、2 回連続実行で byte 一致"
- path: research/experiments/w33-maxcap-homology-manifold-20261210/run.py
  role: solver
  note: "Δ のファセット（最上位 2,880 + 極大 4-cap 90）を facets_of で求め、失敗集合が closure(捕捉 4-cap) と等しいことを assert する"
- path: research/experiments/w33-maxcap-homology-manifold-20261210/test_links.py
  role: verifier
  note: "test_failure_count_and_sizes（1,030 とサイズ別内訳）、test_failures_are_the_closure_of_the_trapped_four_caps（集合一致）、test_vertex_link_of_delta_gains_nine_two_spheres、test_m_is_delta_minus_exactly_the_ninety_caps"
---

## 結果

`Δ(W(3,3))` は 40,054 面。うち **1,030 面**でリンクが要求される球面でない。失敗は次の 4 種のみで、
サイズ別の個数は捕捉 4-cap の閉包の相異なる面数と一致する。

| サイズ | 失敗数 | リンクの `β` | 要求 | 読み方 |
|--:|--:|:--|:--|:--|
| 1 | 40 | (1,0,9,0,0,1) | `S^5` | `S^5 ∨ 9S^2` の Betti ベクトル（2 次元類が 9 個増える） |
| 2 | 540 | (1,1,0,0,1) | `S^4` | `S^4 ∨ S^1` の Betti ベクトル |
| 3 | 360 | (2,0,0,1) | `S^3` | 2 成分、片方だけが `H_3` を持つ |
| 4 | 90 | () | `S^2` | 4 頂点のファセット（6 次元複体では pure 性違反） |

`f` の差も 1 だけ：頂点リンクは (27,243,**945**,1728,1512,504) 対 `M` の (27,243,**936**,…) で、
増えた 945−936 = 9 個の 2-cell が 2 次元類 9 個に対応する。辺は 105 対 104。

**機構。** 捕捉 4-cap `F` は `Δ` のファセット（5-cap を持たない）で、`F` を含む 5-cap が無いため
その 15 個の部分面 `G` はどれもリンクに余分な単体 `F minus G` を得る（頂点には三角形、辺には辺、
三角形には頂点）。`F` の 4 頂点・6 辺・4 三角形がそれぞれ
リンクに 1 個ずつ余分な単体を足し、40/540/360 はその相異なる個数
（Σ 4 = 360 だが頂点は 40 個に潰れる、Σ 6 = 540 はすべて相異なる、Σ 4 = 360 も相異なる）に一致する。
失敗集合は `closure(90 個の捕捉 4-cap)` と**集合として等しい**（差 0）。したがって

    M = Δ から 90 個の捕捉 4-cap を除いたもの

が多様体への修復で、しかも 6 次元 **mod 2** ホモロジー多様体の部分複体としては**最大**である：6 次元の
mod 2 ホモロジー多様体は次元 4 のファセット（= この 90 個）を持てない（pure 性）ので、そのような部分複体は
必ず 90 個すべてを落とし、したがって `M` に含まれる。欠陥は捕捉層の閉包の外へ漏れない。

## 同じ 90 個

この 90 個は 3 つの先行結果に別々に現れていた同一の対象である：K1463 の極大 4-cap 90 個、
K1890 の層 4 の捕捉 90 個、K2021 の重み 1 コサイクル 90 個。本項はそれが
「多様体条件の失敗点」でもあることを示す。4 つの見方が同じ 90 個に当たる。

## 8 複体の判定

閉・連結 `d` 次元多様体は `β_d = 1` かつ `β_i = β_{d-i}`。K1900 の Betti 数では `M(W(3,3))` だけが通り、
`Δ(W(3,3))` は `β_2=0 ≠ β_4=1` で落ちる。必要条件にすぎないので「通ったから多様体」は言えないが、
落ちた複体は多様体でない。`M(W(3,3))` については K2033 が全リンクを検査して多様体であることを示す。

## 限界

- 失敗の記述は mod 2。リンクの整ホモロジーは計算していない。
- 「修復」は 90 面を除くという意味で、他の修復（面を足す等）との最小性は主張しない。言えるのは
  「6 次元 mod 2 ホモロジー多様体の部分複体として最大」まで。
- `Δ` の 40 頂点リンクの mod 2 Betti ベクトルが `S^5 ∨ 9S^2` のものになるという形は、90 個の捕捉 cap が
  各頂点を 9 回通ること（90 x 4 / 40 = 9）から来る。Betti ベクトルの一致だけで homotopy 型は主張しない。
  この 9 が他の `q` でどうなるかは未知。
