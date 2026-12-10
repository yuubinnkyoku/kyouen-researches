---
id: K2078
title: "Δ(Q(4,3)) の reduced ホモロジーは次数 4 のみに 282 で、π₁ = 1。よって（p ≤ 97 の torsion を除いて）Δ(Q(4,3)) ≃ ∨₂₈₂ S⁴。一方 M(Q(4,3)) は H̃₂ = 30, H̃₃ = 45 で最高次ホモロジーを持たず pseudomanifold でもない。同じ (40,12,2,4) を持つ W(3,3) の CP³ 構造は双対不変ではない"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the reduced homology of Delta(Q(4,3)) vanishes off degree 4 and has rank 282 there"
- "Delta(Q(4,3)) is homotopy equivalent to a wedge of 282 four-spheres, modulo torsion above 97"
- "M(Q(4,3)) has homology only in degrees 2 and 3, with ranks 30 and 45"
- "the CP^3 structure of M(W(3,3)) is not dual-invariant"
- "the two GQ(3,3) share the parameters (40,12,2,4) but their cap complexes are not homotopy equivalent"
- "the nerve of the 36 spreads reproduces the homology of the 10-dimensional maximum-cap subcomplex"
- "Δ(Q(4,3)) は 282 個の S⁴ の wedge"
- "CP³ は W(3,3) 側だけの現象"
- "M(Q(4,3)) は最高次ホモロジーを持たない"
relations:
- type: depends_on
  target: K2077
  note: "双対盤の構成・f-vector・K1716 の 36 との一致・π₁ の機械はすべて本項の入力。本項は同じ複体からホモトピー型を読む"
- type: depends_on
  target: K2067
  note: "M(W(3,3)) は次数 -1 の写像で CP³ に写り、β(M;F_p) は p ≤ 97 で CP³ 型。本項はその双対側が単一次数の wedge であることを示し、CP³ が双対で閉じないことを確定させる"
- type: related
  target: K2059
  note: "π₁ = 1 の判定（round 69 の規準：単連結かつ reduced ホモロジーが単一次数のみ ⇒ wedge of spheres）を本項が双対側に適用する"
- type: related
  target: K2062
  note: "M(W(3,3)) が census で唯一の向き付け可能 pseudomanifold であること。本項は双対側 M(Q(4,3)) が pseudomanifold でないことを、36 spread が pairwise に交わるという K1716 の事実から説明する"
- type: related
  target: K2033
  note: "mod 2 環 F_2[a]/(a^4)。本項の対照は同じ 40 点上の別複体が単一次数の wedge になるというもので、環の非自明性が点集合の性質ではないことを示す"
artifacts:
- path: research/experiments/q43-partial-spread-complex-20261210/dualside.py
  role: solver
  note: "reduced Betti の F_2 bitmask 版と F_p signed sparse 版、nerve、purity/ridge/双対 graph 連結成分、edge-path π₁ への橋渡し。F_p の符号は (-1)^j で、全て +1 にすると境界が d² ≠ 0 になり Betti が負になりうる（test が固定）"
- path: research/experiments/q43-partial-spread-complex-20261210/output/dualside.json
  role: data
  note: "Δ(Q(4,3)) の reduced Betti は F_2, F_3, F_5, F_7, …, F_97 の 25 素数すべてで (0,0,0,0,282,0,0,0,0,0)。M は (0,0,30,45,0,…)、nerve も同一。sha256 f6b8af2a7ebd5a5a1bb93c77e849327fc119cb141e36eee806ef361a64890fac"
- path: research/experiments/q43-partial-spread-complex-20261210/test_dualside.py
  role: verifier
  note: "24 tests。Δ(Q(4,3)) の Betti を F_2/F_3/F_5 で固定し、nerve と direct の一致、π₁ の球面 control（四面体）と自由群 branch（3-cycle → ⟨g|⟩）、sparse rank の密行列との一致を含む"
---

# 結果

Δ(Q(4,3))（= W(3,3) の partial spread complex、K2077）は 40 点・45,445 faces・次元 9 で、reduced ホモロジーは

```
H̃_*(Δ(Q(4,3)); F_p) = (0, 0, 0, 0, 282, 0, 0, 0, 0, 0)     p = 2, 3, 5, …, 97
```

**次数 4 以外はすべて 0。** π₁ = 1 も edge-path Tietze 消去で確定している（最長中間語 371、`max_len` 200,000）。

round 69 の規準（単連結かつ reduced ホモロジーが単一次数のみ ⇒ 球面の wedge と homotopy 同値）により

```
Δ(Q(4,3))  ≃  ∨₂₈₂ S⁴      （p > 97 の torsion を除いて）
```

25 素数すべてで rank が動かないので p ≤ 97 の torsion はない。素数 > 97 の torsion は SNF なしには排除できず、この留保は round 69・71・74 と同じものである。

# 対照：CP³ は双対で閉じない

| | Δ(W(3,3)) 点側 | Δ(Q(4,3)) 双対側 |
|:--|:--|:--|
| 点 | 40 | 40 |
| SRG パラメータ | (40,12,2,4) | (40,12,2,4) |
| 次元 | 6 | 9 |
| faces | 40,054 | 45,445 |
| reduced Betti | β₃=89, β₄=1, β₆=1 | β₄=282 のみ |
| 単一次数の wedge か | いいえ | はい（∨₂₈₂S⁴） |

mod 2 環 `F_2[a]/(a⁴)` は K2033 が **M(W(3,3))** について証明したもので、Δ(W(3,3)) の環ではない。Δ の reduced Betti は 3 つの次数に散っており、CP³ の環（次数 2, 4, 6 に 1 次元ずつ）にはなりえない。CP³ の双対不変性を問う比較は M 同士でなければならない：

| | M(W(3,3)) | M(Q(4,3)) |
|:--|:--|:--|
| dim | 6 | 9 |
| reduced Betti | β₂=1, β₄=1, β₆=1 | β₂=30, β₃=45, それ以上 0 |
| 最高次 homology | Z | 0 |
| mod 2 環 | `F_2[a]/(a⁴)`（K2033） | 本項では計算していない。H⁴=0 なので `a²` は存在せず CP³ の環にはなりえない |

同じパラメータ (40,12,2,4) の 2 盤で、Δ の homotopy 型も M の homology も異なる。M は双対不変でないから（K2077）、**CP³ は order (3,3) の性質でもパラメータ (40,12,2,4) の性質でもなく、census の中では M(W(3,3)) だけが持つ**。round 68–74 の CP³ はこの意味で symplectic な member の M に属する。

census の 8 複体（点側 4・双対側 4、doily は両側同型なので実質 7）のうち、単一次数の wedge になるのは doily の両側（∨₁₀S²）、(2,4)/(4,2) の 27 点側（∨₂₆S⁴）、Δ(Q(4,3))（∨₂₈₂S⁴）である。wedge にならないのは Δ(H(3,4))（β₄=387, β₅=24, β₆=1）と Δ(W(3,3))（β₃=89, β₄=1, β₆=1）の 2 つだけで、どちらも点側である。ただし点側がすべて wedge でないわけではない（doily と GQ(2,4) の点側は wedge）。2 例であって法則ではない。特に「点数の多い盤ほど非 wedge」は成り立たない：Δ(Q(4,3)) は 40 点で Δ(W(3,3)) と同じ点数だが wedge である。

# M(Q(4,3))

36 個の spread が生成する部分複体は f = (40,540,3240,7290,9072,7560,4320,1620,360,36) で

```
H̃_*(M(Q(4,3)); F₂) = (0, 0, 30, 45, 0, …)
```

次数 2 と 3 のみ、**最高次ホモロジーは 0**。よって pseudomanifold ではない。これは f-vector から強制される：f₈ = 360 = 36·10 なので各 9-部分集合はちょうど 1 個の spread に含まれる。閉 pseudomanifold なら ridge の多重度は 2 でなければならないから、9-cycle は 0 しかなく H₉ = 0。（「spread が pairwise に交わるから」ではない。交わることと 9-ridge を共有しないことは別である。）

独立経路：36 個の spread の nerve は 36 頂点・f = (36,630,2820,5040,5040,3360,1440,360,40) で、その reduced Betti も `(0,0,30,45,0,…)`。10 次元 45,445 faces の複体の homology を、36 頂点から作った 8 次元の複体が再現している。nerve lemma の非自明な検算であり、同じ数の言い換えではない。

対照的に M(W(3,3)) は β₂=1, β₄=1, β₆=1 で最高次を持つ（K2033 の CP³）。

# 限界

- 97 より大きい素数での torsion は排除していない。wedge の主張はその留保付きである。
- 同型・homotopy 同値の主張はすべて「単連結 + ホモロジー」からの Whitehead 経由であり、写像を構成してはいない。
- M と Δ の比較は Betti のみ。双対側で Morse 簡約は回していない。
- 「wedge でない」ことは wedge でないことの証明ではなく、単一次数でないことの証明である（homology が複数次数に出れば wedge of spheres ではありえない、という片方向）。
- W(3,4)・H(3,9) の双対側は未計算。
