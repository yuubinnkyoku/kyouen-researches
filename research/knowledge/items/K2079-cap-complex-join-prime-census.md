---
id: K2079
title: "M(W(3,3)) のリンク 9 型は join 分解で 3 つの非自明な S⁰-join（16-cell・八面体・C₄）と S⁰ 自身と 5 つの join-prime 型に分かれる。round 71 が懸垂で決められなかった 5 型はちょうど join-prime 型である。join 分解は最小非面から canonical に定まり、多重度の和は 37,084 で f-vector と層ごとに一致する"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the canonical join factorization of a simplicial complex is read off its minimal non-faces"
- "the five non-suspension link types of M(W(3,3)) are exactly its five join-prime types"
- "M(W(3,3)) has nine link types: three nontrivial joins, S^0, and five join-primes"
- "the join rank is an invariant of the triangulation, finer than the f-vector"
- "Delta(W(3,3)) and M(W(3,3)) are themselves join-prime"
- "M(W(3,3)) のリンクは join 分解で 3 つの非自明 join と 5 つの prime に分かれる"
- "join 分解は最小非面から定まる canonical な不変量"
relations:
- type: depends_on
  target: K2061
  note: "リンク 9 型のうち 4 型が S⁰ 分解で球面、5 型が非懸垂という結果。本項は懸垂より広い join を判定し、その 5 型が join-prime であることを示す。深さ 4/3/2/1 と多重度は本項の control でも再現する"
- type: related
  target: K2033
  note: "M(W(3,3)) の定義（2880 個の 7-cap が生成する部分複体）と f-vector・mod 2 環。本項の多重度の和と f の層別一致はこの f-vector を再計算して確かめている"
- type: related
  target: K2077
  note: "第 5 盤 Q(4,3) の双対側。M(Q(4,3)) は最小非面の構造が違い、本項の join 分解は適用対象が異なる"
artifacts:
- path: research/experiments/w33-link-join-primes-20261211/joinprime.py
  role: solver
  note: "facets_of（単頂点拡張による極大判定）、最小非面の完全探索、union-find による join 分解、canonical な貼り直し（同型の十分条件としてのみ使う）、pseudomanifold 判定、sphere 証明器"
- path: research/experiments/w33-link-join-primes-20261211/run.py
  role: solver
  note: "駆動。9 型の代表を f-vector で群別し、多重度・join 因子・join 再構成の完全一致・homology・π₁・証明器の判定を artifact に書く"
- path: research/experiments/w33-link-join-primes-20261211/output/joinprime.json
  role: data
  note: "9 型の全データとリンク鎖、Δ と M の join 分解。sha256 008d2199a11ddbdee66cfcbf0a750d6a13afe02c0b049d8438be75e1dbd990bf、2 回連続実行で byte 一致"
- path: research/experiments/w33-link-join-primes-20261211/test_joinprime.py
  role: verifier
  note: "24 tests。16-cell・八面体・C₄・C₅・単体境界・C₆ の join 分解、最小非面の完全性の brute force 照合、torus/RP²/三角形/頂点共有 2 球面の拒否、RP² の非 orientability、artifact の数値の pin"
---

本項は 2 部構成である。第 1 節の canonical join 分解定理は**証明**（quantification は全有限複体）で、`proposition`/`proved` に相当する。第 2 節以降の 9 型 census・リンク鎖・join-prime の同定は**有限計算**であり、front matter の `kind: computation` / `status: computed` はその計算部分に合わせてある。

# 命題（canonical join 分解）

有限 simplicial complex `X` が join `A * B` であるとは、facet 集合が `{f_A ∪ f_B}`（`f_A`, `f_B` はそれぞれ `A`, `B` の facet）に一致することとする。face でない集合 `S` で、その真部分集合がすべて face であるものを**最小非面**という。

**定理.** 2 頂点 `u, v` が共通の最小非面に含まれるとき `u ~ v` と結ぶ。この graph の連結成分 `C₁, …, Cᵣ` が誘導する部分複体を `X_i` とすると `X = X_1 * … * X_r` であり、これは**最細**の join 分解である：他の任意の分解はこの分解の coarsening である。

*証明.* 各成分から 1 つずつ face を取った合併は face である：そうでなければ最小非面を含むが、構成から最小非面は 1 つの成分に閉じている。逆に任意の face は最小非面を含まないので成分ごとに分かれる。よって facet はちょうど合併全体であり、`X` はその join である。最小非面は `X` に内在するので成分も内在し、最細分解の因子の多重集合は不変量である。∎

「一意」と言えるのは**最細分解についてだけ**である。単体 `Δ²` は `Δ¹ * Δ⁰` とも書けるし 3 点の join とも書ける（facet 集合がどちらも `{{0,1,2}}` になる）ので、join rank は最細分解の因子数としてのみ well-defined である。本項が以下で「join rank」と呼ぶのは常にこの最細分解の因子数である。

系として、**join rank（因子数）は複体の不変量**で f-vector より細かい。球面の join は球面なので、正の分解は計算なしの球面の証明になる。

最小非面の探索は有限で完全である：最小非面 `S` は任意の `v ∈ S` について `S − v` が face なので、`S ⊆ F ∪ {v}` なる facet `F` と `v ∉ F` が存在する。よって `F ∪ {v}` の部分集合だけを見ればよい。

# エンジンが捕まえた 2 つの欠陥

- 最初の実装は `S ⊆ F` を `F ⊆ S` と書いていたため、facet の部分集合をすべて非面と判定し、**16-cell が join-prime と出た**。16-cell が `S⁰*S⁰*S⁰*S⁰` であることは round 71 が独立に証明しており、その矛盾で誤りを特定した。修正後は最小非面がちょうど 4 本の対蹠 pair になる。
- `facets_of` が全 face の総当たり（`|faces|²` の包含判定）で、`M` に 72 秒、`Δ` には 1 回あたり数分かかり走行が 2 度止まった。face が単頂点拡張を持たないことと極大であることが同値（複体は部分集合で閉じる）なので `|faces| · |V|` で足りる。`M` は 0.6 秒で構築できる。

# 9 型

`M` は 39,964 faces、facet は 7 点集合 2,880 個。`k`-face の link は `5−k` 次元なので、型の次元は face の次元を決める（逆は一対一ではない：次元 3・2・1 には型が 2 つずつある）。

| 型 | dim | 頂点 | facet | 多重度 | join 因子 | 読み |
|:--|--:|--:|--:|--:|:--|:--|
| `1/27` | 5 | 27 | 504 | 40 | `[27]` | **prime** |
| `2/18` | 4 | 18 | 112 | 540 | `[18]` | **prime** |
| `3/12` | 3 | 12 | 33 | 2,880 | `[12]` | **prime** |
| `3/8` | 3 | 8 | 16 | 360 | `[2,2,2,2]` | 16-cell |
| `4/8` | 2 | 8 | 12 | 6,480 | `[8]` | **prime** |
| `4/6` | 2 | 6 | 8 | 2,880 | `[2,2,2]` | 八面体 |
| `5/4` | 1 | 4 | 4 | 8,640 | `[2,2]` | `C₄` |
| `5/5` | 1 | 5 | 5 | 5,184 | `[5]` | **prime**（`C₅`） |
| `6/2` | 0 | 2 | 2 | 10,080 | `[2]` | `S⁰` |

多重度の和は 37,084 = 39,964 − 2,880（facet の link は空）で、層ごとに `f(M)` と一致する：

```
f(M) = (40, 540, 3240, 9360, 13824, 10080, 2880)
f₁ = 540 = 540             f₂ = 3240 = 2880 + 360
f₃ = 9360 = 6480 + 2880    f₄ = 13824 = 8640 + 5184
```

**round 71 が懸垂で決められなかった 5 型（27・18・12 頂点の球面、8 頂点 `S²`、`C₅`）は、ちょうど 3 頂点以上の join-prime 型である。** `6/2` は `S⁰` 自身で、join 因子 1 個（`S⁰` は 2 因子の join ではない）。したがって「分解できない」のではなく「分解の軸が懸垂ではなかった」のであり、5 型は join に関して prime な局所模型である。

# リンク鎖

```
1/27 (dim 5)  ->  27 links of 2/18 (dim 4)
2/18 (dim 4)  ->   2 of 3/8  + 16 of 3/12   (dim 3)
3/12 (dim 3)  ->   3 of 4/6  +  9 of 4/8    (dim 2)
3/8  (dim 3)  ->   8 of 4/6                 (dim 2)
4/6  (dim 2)  ->   6 of 5/4                 (dim 1)
4/8  (dim 2)  ->   4 of 5/4  +  4 of 5/5    (dim 1)
5/4  (dim 1)  ->   4 of 6/2                 (dim 0)
5/5  (dim 1)  ->   5 of 6/2                 (dim 0)
```

各 entries は `F_p`（25 素数 `p ≤ 97`）で球面の reduced Betti を持ち、dim ≥ 2 の型は `π₁ = 1`（edge-path Tietze 消去）。

# cap complex 自身は join-prime

`Δ(W(3,3))`（40,055 faces・2,970 facets）も `M`（39,964 faces・2,880 facets）も join rank 1、因子は 40 点全体 1 個で再構成は完全一致（最小非面はそれぞれ 240 個・330 個）。この幾何の join 構造はリンク側だけにある。

# 限界

- join 分解は**三角形分割の不変量**であって空間の不変量ではない。`S⁵` の別の三角形分割は prime でありうる。よって本項は「この複体」についての主張で、空間についての主張ではない。
- `W(3,4)`・`H(3,9)` など他の盤は対象外。`M(Q(4,3))` は多様体でないので同じリンク鎖を持たない。
- f-vector による群別は代表 1 個の join 分解を全 member に拡張して確かめている（各群 3 個までを実際に再計算）。同じ f-vector で異なる join 型が混ざる可能性は排除していないが、r71 の 9 型と個数が一致する。
