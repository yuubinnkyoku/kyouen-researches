---
id: K2062
title: "8 複体のうち擬多様体なのは M(W(3,3)) だけ（pure かつ各尾次元面がちょうど 2 ファセット）。それは向き付け可能（双対グラフが二色・連結成分 1）なので H_6(M;Z)=Z が rank 1 ではなく厳密に従う。さらに一般化 Dehn–Sommerville が χ=4 の補正項 χ(S⁶)−χ(M)=−2 で全次数に成立する（h=(1,33,321,1105,1035,363,19,3)）。対称形は χ=2 を強制するので成立しえず、これが CP³ の χ=4 の現れ"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "M(W(3,3)) is the only pseudomanifold among the eight complexes"
- "M(W(3,3)) is orientable, so H_6 is exactly Z"
- "the h-vector of M(W(3,3)) satisfies the generalized Dehn-Sommerville relations with chi = 4"
- "the symmetric Dehn-Sommerville relations cannot hold because chi(M) = 4, not 2"
- "擬多様体は M(W(3,3)) だけ"
- "χ=4 の一般化 Dehn–Sommerville"
relations:
- type: depends_on
  target: K2033
  note: "M が 6 次元 mod 2 ホモロジー多様体であること、および β_6=1 から H_6 の rank が 1 という留保。本項は向き付け可能性を構成して H_6(M;Z)=Z を厳密にする"
- type: depends_on
  target: K2034
  note: "Δ が多様体でないこと（1,030 面の失敗）。本項はリンクを使わず、Δ が pure でない（4-cap と 7-cap が混在）ことだけで同じ結論に達する"
- type: depends_on
  target: K2059
  note: "4 盤の Δ と M の面数・f-vector（capcomplex 経由）。本項はそれを入力に f-vector だけで判定する"
- type: related
  target: K2061
  note: "リンクの懸垂分解。本項はリンクを一切見ない第三の経路で多様体性を確認する"
artifacts:
- path: research/experiments/cap-complex-global-tests-20261210/run.py
  role: solver
  note: "facets_of（1 点拡張で O(#faces·n)）、purity と各尾次元面の個数、双対グラフの二色による向き付け可能性、h-vector、一般化 Dehn–Sommerville の残差。8 複体すべてを判定"
- path: research/experiments/cap-complex-global-tests-20261210/output/global.json
  role: data
  note: "8 複体それぞれの n_faces, dim, facets, f_vector, pure, every_ridge_in_two, pseudomanifold, orientable, dual_components, h_vector, symmetric_h, euler_characteristic, ds_residuals。canonical JSON、sha256 a2e0632dad0ae1f9906c0e83f20bb5469b9a79225d5cde4e2a89231246fc2590、2 回連続実行で byte 一致"
- path: research/experiments/cap-complex-global-tests-20261210/test_global.py
  role: verifier
  note: "13 テスト。h-vector の較正（単体・四面体境界・Császár トーラス）、一般化 DS をトーラスで数値確認、向き付け可能性（四面体境界は可、境界付き帯は判定拒否）、擬多様体が M(W(3,3)) だけであること、Δ がすべて非 pure、χ=4、一般化 DS の残差が全 0、他の M が尾次元条件で落ちること"
- path: research/experiments/cap-complex-global-tests-20261210/README.md
  role: proof
  note: "判定法・8 複体の表・一般化 DS の補正項・対称形が使えない理由・限界"
---

## 判定法（リンクを一切使わない）

1. **pure**：ファセットのサイズがすべて同じ。
2. **擬多様体**：pure かつ各尾次元面（ファセットから 1 点除いた面）がちょうど 2 個の
   ファセットに含まれる。
3. **向き付け可能**：双対グラフ（尾次元面を共有するファセットを結ぶ）の二色がつくか。
   隣接する 2 ファセット `Q, Q'` が尾次元面 `R` を共有するとき、`R` を除いた頂点の位置
   `p, p'` に対して `s(Q') = −(−1)^{p+p'} s(Q)`。矛盾すれば非可側。
   閉・連結・向き付け可能な `d` 擬多様体では `H_d(X;Z) = Z`（標準定理）なので、
   K2033 の「rank 1（torsion は p ≤ 11 までしか排除していない）」が**厳密**になる。
4. **一般化 Dehn–Sommerville**：`d` をファセットのサイズとして
   `h_i − h_{d−i} = (−1)^i C(d,i) (χ(S^{d−1}) − χ(X))`。
   古典的な対称形 `h_i = h_{d−i}` は `χ = 2` を強制するので、`χ = 4` の空間では
   **成立しえない**（この点を最初に取り違えて「DS が落ちる」と誤読した）。

## 結果

| 複体 | pure | 尾次元面が 2 | 擬多様体 | 向き付け | χ | 一般化 DS |
|:--|:--|:--|:--|:--|--:|:--|
| doily/Δ | × | × | × | — | — | × |
| doily/M | ○ | × | × | — | — | × |
| GQ(2,4)/Δ | × | × | × | — | — | × |
| GQ(2,4)/M | ○ | × | × | — | — | × |
| W(3,3)/Δ | × | × | × | — | 4 | × |
| **W(3,3)/M** | **○** | **○** | **○** | **○（成分 1）** | **4** | **○** |
| H(3,4)/Δ | × | × | × | — | — | × |
| H(3,4)/M | ○ | × | × | — | — | × |

`M(W(3,3))`：`h = (1, 33, 321, 1105, 1035, 363, 19, 3)`、`χ = 4`、残差は全次数で 0：

    h_0 − h_7 = 1 − 3 = −2 = (−1)^0 C(7,0)(2 − 4)
    h_1 − h_6 = 33 − 19 = 14 = (−1)^1 C(7,1)(2 − 4)
    h_2 − h_5 = 321 − 363 = −42 = (−1)^2 C(7,2)(2 − 4)
    h_3 − h_4 = 1105 − 1035 = 70 = (−1)^3 C(7,3)(2 − 4)

補正項 `χ(S⁶) − χ(M) = −2` は CP³ の `χ = 4` そのものである。

## これが何を確かめたか

- 8 複体のうち**擬多様体は `M(W(3,3))` だけ**。K2033 の「閉多様体になりうるのはこれだけ」
  を、リンクの計算なしに f-vector と局所incidence だけで独立に確認した。
- **向き付け可能**なので `H_6(M;Z) = Z`。K2033 が残した「rank 1 だが torsion は
  p ≤ 11 までしか排除していない」という留保が、top degree については解消する。
- 一般化 Dehn–Sommerville が成立することは、`M` がホモロジー多様体であることの
  **f-vector だけによる独立証拠**である（リンク・ホモロジー・Morse・環のいずれも使わない）。

## 限界

- Dehn–Sommerville は必要条件であって十分条件ではない（成立しても多様体とは限らない）。
- 「非 pure」は多様体でないことの証明だが、pure で尾次元条件を満たさない場合の解釈は
  「擬多様体でない」までで、より弱い条件での多様体性は否定しない。
- 位相多様体・PL 多様体かは依然として未決。
