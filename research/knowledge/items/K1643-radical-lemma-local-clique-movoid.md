---
id: K1643
title: "接平面の根基補題と局所クリック定理 — m-ovoid の誘導部分グラフは (q+1)K_m に分解し、非共線 2 点の共通近傍は coclique になる"
kind: proposition
status: proved
topics: [geometry, verification, maximum-safe]
aliases:
- radical lemma for tangent planes of W(3,q)
- local clique theorem for m-ovoids
- neighbourhood of a point in an m-ovoid is (q+1)K_m
- mu-graph of an m-ovoid is a coclique
- BLP partition identity for W(3,7)
relations:
- type: extends
  target: K1523
  note: 定理 H（x ∈ S のとき近傍が (q+1)K_{m−1}、m=3 のみ）を「任意の点 x・任意の m」に一般化し、さらに「他の辺が存在しない」という逆向きを含める。λ = m−2 の一般化と、μ グラフが coclique であることを追加する
- type: related
  target: K1579
  note: 非等方 line 上の極性分割 |S∩M|+|S∩M^⊥| = 2m の別証明（M 上の和）を与え、8 witness で独立検証する。命題自体は K1579 が持つ
- type: related
  target: K1520
  note: 線形盲目性の枠組み。本項の恒等式系も (7,3) で 55,089 個の整数解を持ち、決定に至らない（K1579 の値の独立再現）
- type: related
  target: K1642
  note: 分割・モノイド路線との接続。定理 E は BLP 4 分割に対する恒等式で、等号を達成するのは union-of-parts 族（P_{i1}∪…∪P_{ik}）である
- type: related
  target: K1649
  note: 定理 E の精密化。part 数を r=(q+1)/2 に固定し、Σz_i−Σa_i の閉形式 (q²+1)(q+1)((q+1)/2−m) を与える。さらに「Σ_i e_i は #{L : ある i で k_i=2} に等しい」が偽であること、等号達成が union-of-parts 族に限られること（一般の 4-ovoid は 355 で上界 800 に達しない）を実測で示す
artifacts:
- path: research/experiments/w37-polarity-partition-20261204/geom.py
  role: source
  note: W(3,q) を一から構成（点・isotropic line・全 line・極性）。sanity() が点数・line 数・分割性・根基補題・fixed-point-free involution を assert
- path: research/experiments/w37-polarity-partition-20261204/verify.py
  role: verifier
  note: 定理 A(2) を q=3,5,7 で全数検査、定理 B と D を 8 witness で全数検査、系 D2 のモーメント、整数解数
- path: research/experiments/w37-polarity-partition-20261204/partition.py
  role: verifier
  note: 定理 E（BLP 4 分割の恒等式 e_i = #{L : |S∩L∩P_i| = 2} と等号達成）
- path: research/experiments/w37-polarity-partition-20261204/PROOF.md
  role: proof
  note: 4 命題の証明と、何が新しく何が K1579 の再現かの切り分け
- path: research/experiments/w37-polarity-partition-20261204/output/report.json
  role: data
  note: 幾何の sanity、8 witness の k 分布、モーメント照合、整数解数
scope: W(3,q)（q 奇数、symplectic form ⟨x,y⟩ = x₀y₁ − x₁y₀ + x₂y₃ − x₃y₂）の m-ovoid S と、任意の点 x、および W(3,7) の BLP 4 分割。
evidence: |
  定理 A（根基補題、証明）: (1) x を通る q+1 本の isotropic line は x^⊥∖{x} を分割する。(2) x^⊥ に含まれる isotropic line はすべて x を通る。(3) |x^⊥| = q²+q+1。
  証明: x^⊥ は 3 次元で制限形式は交代だから根基は 1 次元、x ⊥ x より根基は ⟨x⟩。よって x^⊥/⟨x⟩ は非退化 2 次元で点は q+1 個、これが x を通る isotropic line と一対一。各 line は x^⊥ と q+1 点で交わり相異なる 2 本は x 以外で交わらないので 1+(q+1)q 点を分割する。(2) M ⊆ x^⊥ を totally isotropic とすると x ∈ M^⊥、M ⊆ M^⊥ で両者 2 次元だから M^⊥ = M、よって x ∈ M。
  定理 B（局所クリック定理、証明）: S を m-ovoid、x を任意の点とすると、共線グラフの (S ∩ x^⊥) ∖ {x} への誘導部分グラフはちょうど q+1 個の clique（各サイズ m − [x ∈ S]）の disjoint union で、異なる clique の点同士は共線でない。証明: 定理 A(1) の分割の各パーツは line あたり m − [x∈S] 個の S 点を含む。x^⊥∖{x} の 2 点が共線 ⟺ 共通の isotropic line L ⊆ x^⊥ 上にある ⟺ 定理 A(2) より L が x を通る ⟺ 同じパーツ。
  系 C（証明）: (1) W[S] は (q+1)(m−1) 正則。(2) m ≥ 2 で λ(W[S]) = m−2 がちょうど: r が p,q の共通近傍なら r ∈ ⟨p,q⟩^⊥、pq が isotropic なら ⟨p,q⟩^⊥ = ⟨p,q⟩ = pq なので r ∈ S ∩ pq∖{p,q}（m−2 個）。(3) m ≥ 3 で三角形数 = (q+1)(q²+1)（line と一対一）。(4) p ≁ q なら ⟨p,q⟩^⊥ は非等方 line N で共通近傍 = S ∩ N、非等方 line の 2 点は決して直交しないので S ∩ N は coclique。(4) が新規で、μ がグラフの言葉でなく幾何量 |S ∩ N| として書けることを意味する。
  定理 D（定理 A の点等式からの別証明）: 非等方 line M に対し M^⊥ も非等方 line、M ∩ M^⊥ = ∅、M^⊥⊥ = M。任意の点 y に対し #{x ∈ M : x ⊥ y} は y ∈ M^⊥ なら q+1、そうでなければ 1。よって Σ_{x∈M}|S ∩ x^⊥| = |S| + q|S ∩ M^⊥|。左辺は |S ∩ x^⊥| = (q+1)m − q[x∈S] より (q+1)²m − q|S ∩ M|。|S| = m(q²+1) を代入して q(|S∩M|+|S∩M^⊥|) = 2qm。命題は K1579 が既に proved で持つ。
  系 D2（証明・検証）: 非等方 line は q²(q²+1) 本、1 点を通るのは q² 本。Σ n_j = q²(q²+1)、Σ j n_j = |S|q²、Σ C(j,2) n_j = |S|(|S|−1−(q+1)(m−1))/2、Σ C(j,2)(2m−j) n_j = #{2-path p–a–q : p ≁ q}。
  定理 E（証明・検証）: BLP 4 分割 P₁..P₄（各 100 点、各 line と 2 点）に対し k_i(L) = |S ∩ L ∩ P_i| は Σ_i k_i = m、k_i ≤ 2。e_i を W[S] の P_i 内の辺数とすると e_i = #{L : k_i(L) = 2}、Σ_i e_i ≤ ⌊m/2⌋·400。
  検証（すべて実行済み）: W(3,3), W(3,5), W(3,7) の幾何 assert（点 40/156/400、line 同数、all lines 130/806/2850、非等方 line 90/650/2450、|x^⊥| = 13/31/57、極性は 45/325/1225 対の fixed-point-free involution）。定理 A(2) を q=3,5,7 の全点・全 isotropic line で検査して反例 0。定理 B と D を 8 witness（q=7 の 2-ovoid 4 個・4-ovoid、q=5 の 3-ovoid・2-ovoid、q=3 の 2-ovoid）× 全点/全非等方 line で検査して失敗 0。系 D2 の 3 モーメントは分布からの値と独立計算値がすべて一致（例: (7,3) の 3-ovoid が存在すれば Σ C(k,2) = 9975、Σ C(k,2)(6−k) = 16800）。(5,3) の実在 3-ovoid の分布は 0:19, 1:66, 2:150, 3:180, 4:150, 5:66, 6:19。(7,2) は 0:390, 1:540, 2:590, 3:540, 4:390、(7,4) は 0:16, 1:108, 2:268, 3:500, 4:666, 5:500, 6:268, 7:108, 8:16。定理 E は m = 2,4,6,8 で各 part の等式が成立する。等号を達成するのは union-of-parts 族だけで（パターンが各 400 本で単一型になるのはこの族に限る）、保存された一般の 4-ovoid では Σ_i e_i = 355 で上界 800 に達せず、パターンも 19 種に分かれる（K1649 §4）。
  限界（正直な負の結果）: (q,m) = (7,3) の極性分割系は整数解 55,089 個で feasible。(5,3) 3,405、(7,2) 234、(3,2) 11。いずれも実在 witness の分布を含むので系は正しいが、存在を強制しない。3 次モーメントは 2 次に代数的に吸収されるため、この路線では Q9.1 は決まらない。
---

# 接平面の根基補題と局所クリック定理

`W(3,q)` を symplectic polar space（`q` 奇数、`⟨x,y⟩ = x₀y₁ − x₁y₀ + x₂y₃ − x₃y₂`）とする。
点集合は `PG(3,q)` の全点、線は totally isotropic な 2 次元部分空間。`S` は m-ovoid
（すべての isotropic line `L` に対し `|S ∩ L| = m`、よって `|S| = m(q²+1)`）。

## 1. なぜ「数え上げ」ではないのか

K1520 の ghost 定理により、line の負荷 `k_L` に関する**数え上げ条件はすべての (q,m) で充足可能**であり、
K1514/K1523 のモーメントも 2 次まででは盲目である。本項の起点は数え上げではなく
**「どの line が接平面に入るか」という incidence の事実**（定理 A(2)）である。

## 2. 定理 A（根基補題）

1. `x` を通る `q+1` 本の isotropic line は `x^⊥ ∖ {x}` を分割する。
2. **`x^⊥` に含まれる isotropic line はすべて `x` を通る。**
3. `|x^⊥| = q²+q+1`。

(1)(3) は「接平面は錐である」という古典的事実。(2) が要で、
「接平面の中に根基を通らない isotropic line は無い」と言っている。

## 3. 定理 B（局所クリック定理）

任意の点 `x` に対し、`(S ∩ x^⊥) ∖ {x}` の誘導部分グラフは
**ちょうど `q+1` 個の clique（各サイズ `m − [x ∈ S]`）の disjoint union** で、他の辺は無い。

* `x ∉ S` なら `(q+1)K_m`、`x ∈ S` なら `(q+1)K_{m−1}`。
* 証明は定理 A の 2 条だけ。`x^⊥` の 2 点が共線 ⟺ 共通の isotropic line が `x` を通る。

K1523 定理 H は `x ∈ S`, `m = 3` の場合だけを述べていた。本項は `x ∉ S` を含み、
さらに「他の辺が存在しない」という逆向きを持つ。

## 4. 系 C（誘導グラフの剛性）

1. `W[S]` は `(q+1)(m−1)` 正則。
2. `m ≥ 2` で `λ(W[S]) = m−2` **ちょうど**。辺 `pq` は唯一のサイズ `m` の clique `S ∩ pq` に含まれ、
   それ以外の共通近傍は存在しない（`⟨p,q⟩^⊥ = ⟨p,q⟩ = pq`）。
3. `m ≥ 3` で三角形数は isotropic line の本数 `(q+1)(q²+1)`。
4. **`p ≁ q` の共通近傍は coclique**。サイズは `|S ∩ ⟨p,q⟩^⊥|`（`⟨p,q⟩^⊥` は非等方 line）。

(4) により `μ` は「非等方 line 上の `S` 点数」という幾何量になる。グラフの言葉では出てこない。

## 5. 定理 D と系 D2（極性分割）

**定理 D.** 非等方 line `M` に対し `|S ∩ M| + |S ∩ M^⊥| = 2m`。よって `n_j = n_{2m−j}`。

命題は K1579 が `status: proved` で持つ。本項の寄与は**別証明**（`M` 上の和）と独立検証である。
`#{x ∈ M : x ⊥ y}` が `y ∈ M^⊥` なら `q+1`、そうでなければ `1` になることが要点。

**系 D2.** `Σ n_j = q²(q²+1)`、`Σ j n_j = |S|q²`、
`Σ C(j,2) n_j = |S|(|S|−1−(q+1)(m−1))/2`、`Σ C(j,2)(2m−j) n_j = #{2-path p–a–q : p ≁ q}`。

## 6. 定理 E（BLP 分割恒等式）

`P₁..P₄` を `W(3,7)` の BLP 4 分割（4 個の互いに素な 2-ovoid）とする。
`k_i(L) = |S ∩ L ∩ P_i|` は `Σ_i k_i = m`, `k_i ≤ 2` を満たし、`e_i`（`W[S]` の `P_i` 内の辺数）について

```
e_i = #{L : k_i(L) = 2},      Σ_i e_i ≤ ⌊m/2⌋·400.
```

等号を達成する既知の族は `union-of-parts`（`P_{i1} ∪ … ∪ P_{ik}`）で、そこでは line のパターンが
`(2,0,0,0)`, `(2,2,0,0)`, `(2,2,2,0)`, `(2,2,2,2)` の各 400 本のみになる。ただし等号は**この族に限る**:
保存された一般の 4-ovoid は `Σ_i e_i = 355`（上界 `800`）でパターンも 19 種に分かれる（K1649 §4）。
`m = 3` が存在すれば各 line は `(2,1,0,0)` 型か `(1,1,1,0)` 型で、後者は等号を破るパターンである。

## 7. 検証と限界

8 個の witness（`q=7` の 2-ovoid 4 個・4-ovoid、`q=5` の 3-ovoid・2-ovoid、`q=3` の 2-ovoid）で
定理 B・D を全点／全非等方 line について検査し、失敗 0。定理 A(2) は `q=3,5,7` で全数検査。

`(q,m) = (7,3)` の極性分割系は整数解 **55,089 個**で feasible。これは K1579 の値の独立な再現であり、
**極性分割は数え上げ系を強めない**。3 次モーメントは 2 次に代数的に吸収されるので、
この路線では Q9.1 は決まらない。Q9.1 は依然として未決である。
