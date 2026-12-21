---
id: K2080
title: "M(W(3,3)) の dim ≥ 1 の面のリンク 37,044 個は dim ≤ 4 の球面（dim ≤ 2 初等・dim 3 Poincaré・dim 4 位相 Freedman）なので M は 40 頂点を除くすべての点で位相 6 多様体である。dim 5 の頂点リンク 40 個は当時 Z/p（p ≤ 97）で S⁵ の homology までで、Smale の H₂ = 0 が条件だった（K2090 が証明して解消）"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "M(W(3,3)) is a topological 6-manifold off its 40 vertices"
- "every link of M(W(3,3)) of dimension at most 4 is a sphere"
- "the vertex link of M(W(3,3)) is a simply connected 5-manifold whose homology is that of S^5 over every p <= 97"
- "M(W(3,3)) is a topological 6-manifold if H_2 of its vertex link vanishes (now unconditional, K2090)"
- "M(W(3,3)) は頂点以外では位相 6 多様体"
- "頂点リンクの H₂ だけが位相多様体性の障害"
relations:
- type: depends_on
  target: K2079
  note: "9 型の join 分解・リンク鎖・球面証明器の有限計算。本項はその鎖を dim ≤ 4 で閉じ、dim 5 だけを Smale に渡す"
- type: depends_on
  target: K2033
  note: "M(W(3,3)) の定義（2880 個の 7-cap が生成する部分複体）と f-vector・mod 2 環 F_2[a]/(a⁴)。本項の face 数と層別の型の個数はこの f-vector に一致する"
- type: related
  target: K2061
  note: "9 型の懸垂判定と p ≤ 97 の torsion scan。本項は同じ 25 素数で dim ≤ 4 を閉じ、dim 5 の H₂ torsion だけを残す"
- type: related
  target: K2067
  note: "M の最上位自己交差 ι = −1 と単連結性。本項は M を位相多様体として扱える範囲を確定させ、p₁ 以外のデータが CP³ と一致することを背景にする"
- type: related
  target: K2090
  note: "本項の唯一の穴（頂点リンクの H₂(L;Z)）を K2090 が全リンクの整数 SNF で閉じ、M を無条件の閉位相 6 多様体にした。本項の条件付き部分はそちらで置き換えて読む"
artifacts:
- path: research/experiments/w33-link-join-primes-20261211/joinprime.py
  role: solver
  note: "link の抽出、pseudomanifold 判定（pure・ridge 2・双対 graph 連結）、orientability（奇素数での最上位 reduced Betti）、reduced Betti、π₁、dimension ごとの球面証明器"
- path: research/experiments/w33-link-join-primes-20261211/run.py
  role: solver
  note: "9 型の代表について dim・f-vector・homology・π₁・join 分解・証明器の判定・25 素数の torsion scan を artifact に書き、リンク鎖を列挙する"
- path: research/experiments/w33-link-join-primes-20261211/output/joinprime.json
  role: data
  note: "1/27 の証明器は kind smale_dim5・sphere None（条件付き）・torsion_open true、2/18 は freedman_dim4、3/12 と 3/8 は poincare_dim3、4/8・4/6 は surface、5/4・5/5 は cycle、6/2 は S0。sha256 7ea6810c4b85da7f77598cf197c687483c5e2470d1c124517c606e927be5ed36"
- path: research/experiments/w33-link-join-primes-20261211/test_joinprime.py
  role: verifier
  note: "27 tests。球面証明器の正負 control（torus・RP²・単体・頂点共有 2 球面を拒否）と、artifact の証明器 kind・リンク鎖・多重度の pin"
---

# 命題

`M = M(W(3,3))` は 40 点に台を持ち、面は cap（pairwise non-collinear な点集合）で、2880 個の 7-cap が生成する 6 次元複体である。以下を主張する。

1. `M` の face `σ` で **dim σ ≥ 1** のもの（37,044 個）について `lk(σ)` は球面である。37,084 個の link すべてを個別に証明器にかけた（種類ごとの代表ではない）うちのこの部分で、内訳は `S⁰` 10,080・cycle 13,824・surface 9,360・Poincaré 3,240・Freedman 540、失敗 0。残る 40 個は dim σ = 0（頂点）のリンクで、dim 5 だからこの主張の範囲外であり、当時は Smale の H₂ = 0 を条件とする判定だった（下の 3 と K2090 を見よ）。
2. したがって **`M` は 40 頂点を除くすべての点で位相 6 多様体**である。
3. 頂点リンク `L = 1/27`（27 頂点・504 facet）は閉・単連結・orientable な 5 次元位相多様体で、`H_*(L;Z/p) ≅ H_*(S⁵;Z/p)` が 25 素数 `p ≤ 97` で成り立つ。整係数で `H_*(L;Z) ≅ H_*(S⁵;Z)` は本項の時点では未決で、`H₂(L;Z) = 0` ならば Smale により `L ≅ S⁵`、ゆえに `M` は位相 6 多様体である。**K2090 がこの `H₂ = 0` を（実際には全リンクの整数球面性を）証明したので、条件は解消している。**

# リンク次元の梯子

6 次元複体の `k`-face の link は `5 − k` 次元である。K2079 の 9 型の多重度は `M` の face 数と層ごとに一致する：

```
f(M)   = (40, 540, 3240, 9360, 13824, 10080, 2880)
k=0    : 40       = 40        (1/27, dim 5)
k=1    : 540      = 540       (2/18, dim 4)
k=2    : 3240     = 2880 + 360           (3/12 + 3/8, dim 3)
k=3    : 9360     = 6480 + 2880          (4/8 + 4/6, dim 2)
k=4    : 13824    = 8640 + 5184          (5/4 + 5/5, dim 1)
k=5    : 10080    = 10080                (6/2, dim 0)
k=6    : 2880     (facet, link は空)
```

よって「dim ≤ 4 の全 link」は `k ≥ 1` の全 face を覆う。残るのは `k = 0`、すなわち 40 頂点だけである。

# dim ≤ 4 を閉じる

- **dim ≤ 2 — 初等。** 2 点（`S⁰`）、cycle（`S¹`）、連結な閉曲面で `χ = 2` のもの（球面の分類で `S²`）。`4/8`・`4/6` は `χ = 2`、`5/4`・`5/5` は `χ = 0`、`6/2` は 2 点。
- **dim 3 — Poincaré。** 閉・orientable な 3 次元多様体で reduced homology が `S³` のものは `π₁ = 1` ならば `S³`。`3/12`・`3/8` が該当する（`3/8` は 16-cell で、より強く `S⁰*S⁰*S⁰*S⁰`）。
- **dim 4 — Freedman。** **位相** 4 次元多様体で `S⁴` と homotopy 同値なものは `S⁴` に同相（滑らかな圏では 4 次元 Poincaré 予想で未解決なので、圏の指定は必須である）。`2/18` が該当する。

dim 3・4 では**整係数 homology の追加計算が要らない**。Poincaré 双対性が `H_i` を `H^{n−i}` に置き換え、`π₁ = 1` が torsion を落とす：

- `n = 3`：`H₂ ≅ H¹ = Hom(H₁, Z) ⊕ Ext(H₀, Z) = 0`、`H₃ = Z`。
- `n = 4`：`H₂ ≅ H² = Hom(H₂, Z)` なので `H₂` は free。`F₂` 上の `β₂ = 0` と合わせて `H₂ = 0`。

（orientability は奇素数での最上位 reduced Betti が 1 であることで確かめる。閉連結 pseudomanifold の `H_n` は `Z` か `0` なので、これで十分。）

# 頂点だけが残る

`L = 1/27` は K2079 の鎖から：pseudomanifold で、27 個の頂点リンクがすべて `2/18 ≅ S⁴`、`π₁ = 1`、25 素数 `p ≤ 97` で reduced Betti が `S⁵` のもの。よって `L` は**閉 5 次元位相多様体**で homology 5-sphere、単連結。Smale の h-cobordism 定理により `L ≅ S⁵` である——ただし整係数で `H_*(L;Z) ≅ H_*(S⁵;Z)` が前提である。

`n = 5` では双対性が `H₂ ≅ H³ = Hom(H₃, Z) ⊕ Ext(H₂, Z)` を与えるだけで、`H₂` が有限群でも矛盾しない（例：単連結 5 次元多様体で `H₂ = Z/2` のものは存在する）。したがって `H₂(L;Z)` の素数 `> 97` の torsion は残る。**これが本項で唯一残る穴**であり、round 66・71・74 と同じ留保である。

# 何が確定するか

- `M` は 40 点を除いて位相 6 多様体である。多様体でない可能性がある点は有限個（40 個）に絞られた。
- `M` は閉・orientable・単連結で、`H^*(M;Z) = Z[a]/(a⁴)`、`ι = ⟨a³,[M]⟩ = −1`（K2067）。位相多様体として扱える範囲が確定したことで、これらの不変量は「homology manifold の不変量」ではなく**位相多様体の不変量**になる。
- CP³ との差を測る残りの量は `p₁` である。`M` の ring 上のデータ（`H^*`、`w`、`ι`）は CP³ と一致し、`p₁` は本項でも K2067 でも計算していない。

# 限界

- 頂点リンクの `H₂(L;Z)` は未決。`F_p`（`p ≤ 97`）では消えている。閉じるには 936 × 1728 の境界行列の Smith 標準形が要る。
- `L` が位相球面であることと、`M` が三角形分割多様体（全 link が combinatorially 球面）であることは別である。本項は位相多様体性だけを主張する。
- Poincaré・Freedman・Smale は引用定理であり、本項で証明したのは「それらの仮定が有限計算で満たされること」と「link 次元の梯子が全 face を覆うこと」である。
