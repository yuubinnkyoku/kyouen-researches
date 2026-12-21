---
id: K2060
title: "W(3,3) の最大 cap 複体の 9 リンク型は p ∈ {2,3,5,7} のすべてで球面の縮約 Betti を持つ — K2046 が mod 2 だけだった穴を p ≤ 7 に狭める。境界の符号 (-1)^j を落とすと ∂²≠0 になり負の Betti が出る（実例つき）。RP² は F₂ で (0,1,1)・F₃ で (0,0,0) で手法が torsion を見ることの較正になる"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the link homology of M(W(3,3)) is independent of the prime for p in {2,3,5,7}"
- "no p-torsion in the links of M(W(3,3)) for p at most 7"
- "the reduced Betti numbers of every link type agree over F_2, F_3, F_5 and F_7"
- "リンクのホモロジーは p ≤ 7 で素数に依らない"
- "境界の符号を落とすと負の Betti が出る"
relations:
- type: depends_on
  target: K2046
  note: "9 リンク型（面サイズ 1〜6）の f-vector・縮約 Betti・π₁。本項は同じ型の縮約 Betti を p=3,5,7 で計算し、K2046 の「mod 2 のみ」という限界を p ≤ 7 まで狭める"
- type: depends_on
  target: K2033
  note: "同じ 9 型のリンクが mod 2 で球面であること。本項はその土台を 4 素数に広げる"
- type: related
  target: K1754
  note: "有限計算と証明の区別。p を 4 つ試すことは「すべての素数で torsion なし」の証明ではない。範囲を明示して主張する"
artifacts:
- path: research/experiments/cap-complex-pi1-census-20261210/run.py
  role: solver
  note: "reduced_betti(faces, p)：境界の係数を (-1)^j にして疎消去 rank_fp で rank を取る。rank_fp は密消去と乱数 200 個（p ∈ {2,3,5,7}）で一致を確認済み"
- path: research/experiments/cap-complex-pi1-census-20261210/output/census.json
  role: data
  note: "links：9 型それぞれの face_size, dim, vertices, faces_with_this_vertex_count, f_vector, reduced_betti（p=2,3,5,7）, independent_of_prime。sha256 4dd0bd3dbbf64cdecdcb55703272988b6bf169b4dc5095aeadcc7b7488ae7526"
- path: research/experiments/cap-complex-pi1-census-20261210/test_census.py
  role: verifier
  note: "test_rp2_has_torsion_only_mod_2（F₂ で (0,1,1)・F₃ で (0,0,0)：手法が torsion を見ることの較正）、test_link_homology_independent_of_prime_up_to_seven、test_sphere_and_circle_over_several_primes、test_csaszar_torus_over_odd_primes、test_sign_convention_matters"
---

## 何を閉じたか

K2046 は「リンクのホモロジーは mod 2 でしか計算しておらず、奇数 torsion は見えない」と
明記して限界を残した。本項は同じ 9 型（面サイズ 1〜6、頂点数 27/18/8/12/6/8/4/5/2）の
縮約 Betti を **p ∈ {2,3,5,7}** で計算し、4 つが完全に一致することを示す。したがって
リンクの整ホモロジーの torsion は **p ≤ 7 では存在しない**。

| 型（面サイズ/頂点数） | 次元 | 縮約 Betti（p=2,3,5,7 共通） |
|:--|--:|:--|
| 1 / 27 | 5 | [0,0,0,0,0,1] |
| 2 / 18 | 4 | [0,0,0,0,1] |
| 3 / 8 | 3 | [0,0,0,1] |
| 3 / 12 | 3 | [0,0,0,1] |
| 4 / 6 | 2 | [0,0,1] |
| 4 / 8 | 2 | [0,0,1] |
| 5 / 4 | 1 | [0,1] |
| 5 / 5 | 1 | [0,1] |
| 6 / 2 | 0 | [1] |

## 実装の罠：境界の符号

`∂` の係数は `(-1)^j`。全 +1 で作ると `∂² ≠ 0` になり rank が意味を失い、縮約 Betti が
負になる（実測：27 頂点リンクで `[-1,-26,-216,-632,-442,0]`）。符号を直すと 4 素数すべてで
球面の値に揃う。この罠は「負の Betti が出たら符号を疑う」という形で再発見できる。

## 較正

`RP²`（6 頂点）を同じ関数に通すと F₂ で `(0,1,1)`、F₃ で `(0,0,0)` になる。整ホモロジーが
`Z/2` に集中する複体なので、**手法が torsion を検出できること**の較正になる。円周・4 単体
境界・円盤・Császár トーラス（14 三角形）も各素数で正しい値を返す。

## 限界

- p ≤ 7 のみ。一般の素数は未排除。4 素数で一致することは「torsion なし」の証明では
  ない。この範囲は後に K2061 が非懸垂 5 型について p ≤ 97 まで広げた。
- 9 型は「面サイズ × 共面の個数」で分類した代表 1 本ずつ。サイズ 6 の 2 軌道は
  どちらも 2 点で同一の複体なので 1 本で足りる。
