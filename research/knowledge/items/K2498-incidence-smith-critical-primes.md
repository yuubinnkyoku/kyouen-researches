---
id: K2498
title: "一般四元数の点-線接続行列 A の Smith 不変量に現れうる素因子は (s+1)(t+1)(s+t)(st+1) の素因子に限る（A A^T が 3 固有値しか持たないことからの証明）。6 盤では実際に全不変量が 1 で coker(A) は自由"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the critical-prime criterion for the incidence matrix of a generalized quadrangle
- only primes dividing (s+1)(t+1)(s+t)(st+1) can appear in the Smith invariants
- the point-line incidence matrix of a quadrangle is torsion-free
- Smith normal form of a generalized quadrangle incidence matrix
- 点-線接続行列の Smith 不変量の素因子
- 臨界素数判定法
- 四元数の接続行列は torsion-free
relations:
- type: depends_on
  target: K2488
  note: "同じ点グラフの Laplacian の cokernel を使って「固有値の重複度が SNF を数える」という道具を確立した項。本項は同じ発想を接続行列の Gram 行列 A A^T に移し、固有値が 3 個しかないので素数を有限個に絞れる、という点が違う"
- type: related
  target: K2476
  note: "同じ 4 盤の cap 複体 Δ の面数と Betti 数。本項の 4 盤は同じ点グラフを使うが、対象は複体ではなく接続行列 A（点と線の両側を持つ唯一の対象）"
- type: related
  target: K1900
  note: "Δ の Euler 標数 11・27・−86・365。双対盤 GQ(2,4) と H(3,4) で χ(Δ) が異なるのに、本項の Smith 群は転置不変なので両者を区別できない。これは定理ではなく恒等（転置で不変なだけ）"
- type: related
  target: K2494
  note: "共線複体 Λ。本項の 2 つの Gram 恒等式が『A の片方の Gram が点グラフ、もう片方が双対盤の点グラフ』を言うので、Λ(GQ) と Λ(双対盤) が同じ 1 骨格の別側になる理由がここにある"
artifacts:
- path: research/experiments/w3q-incidence-20261216/incidence.py
  role: solver
  note: "接続行列の構成、A A^T と A^T A の恒等検査、Smith 不変量と p-rank、臨界素数判定法（critical_product / critical_primes / critical_identity）、最小多項式の厳密証明書、AG(2,q) と PG(2,q) の対照、パラメータ一致スクランブル"
- path: research/experiments/w3q-incidence-20261216/output/incidence.json
  role: data
  note: "4 盤 + 双対 4 盤 + 族 4 盤 + 対照 6 盤 + シェリング 2 盤 + スクランブル 2 組の全数値と 89 ゲート。canonical JSON（時刻を含めない）で 2 回の実行が byte 一致、sha256 0708ca00955529e4"
- path: research/experiments/w3q-incidence-20261216/test_incidence.py
  role: verifier
  note: "38 テスト。手計算の GQ(1,1)（2x2 格子、rank 3）、Fano 平面（|det| = 24、不変量 1,1,1,1,2,2,6）、最小多項式証明書が偽になりうることの負のテスト、臨界素数が走査素数の真部分集合であることの確認"
- path: research/experiments/w3q-incidence-20261216/mutate.py
  role: verifier
  note: "17 変異、17 捕捉、生存 0。当初の生存 2 件は実在の穴だった（証明書を真としか主張しないテスト、偽になりえない flag のゲート）。後者は tautology として削除した"
- path: research/experiments/w3q-incidence-20261216/brief.md
  role: log
  note: "監査記録。本項の判定法は監査で与えられた補題を本 round が厳密に検証して確定したもので、順序が逆である点を明記する"
---
## 主張

`GQ(s,t)`（相異なる 2 点は**高々** 1 本の線に乗る）の点-線接続行列 `A`（行 = 点、列 = 線、
`A[p][L] = 1` は `p ∈ L`）を考える。`v = (s+1)(st+1)`、`b = (t+1)(st+1)`。

**(1) 2 つの Gram 恒等式.** 行ごとの内積を数えると

    A A^T = (t+1) I + Adj(Γ_p),        A^T A = (s+1) I + Adj(Γ_l)

が成分ごとに成り立つ。ここで `Γ_p` は点の共線グラフ、`Γ_l` は線の共線グラフ（交われば隣接）。
つまり 1 個の行列 `A` の 2 つの Gram 行列が、四元数の点グラフと**双対四元数**の点グラフである。

**(2) 階数.** `A A^T` は半正定値で `ker A A^T = ker A^T` だから `rank A = rank A A^T`。
`Γ_p` は `srg(v, s(t+1), s−1, t+1)` で固有値 `s(t+1)`、`s−1`、`−(t+1)` を持ち、
`−(t+1)` の重複度は 2 本のトレース方程式から

    g = s² (st+1) / (s+t)

と閉じた形で解ける。よって `rank A = v − g`、`nullity_ℚ A = g`。これは補題であって主張ではない。

**(3) 判定法（本項の内容）.** `A A^T` の固有値はちょうど 3 個、

    alpha = (s+1)(t+1)   （重複度 1）,   beta = s+t   （重複度 v−1−g）,   0   （重複度 g）

なので最小多項式は `x(x−alpha)(x−beta)` を割る。素数 `p` が `alpha`、`beta`、`alpha−beta` の
いずれも割らないなら、3 根は `F_p` 上で相異なり、`A A^T` は同じ重複度で `F_p` 上対角化可能である。
したがって

    rank_p(A A^T) = 1 + (v−1−g) = rank_ℚ(A).

`im(A A^T) ⊆ im(A)` だから `rank_p(A) ≥ rank_p(A A^T)`、また `rank_p(A) ≤ rank_ℚ(A)`。
3 つを合わせて `rank_p(A) = rank_ℚ(A)`、すなわち `p` はどの不変因子も割らない。ゆえに

> **`A` の Smith 不変量に現れる素因子は `alpha beta (alpha−beta) = (s+1)(t+1)(s+t)(st+1)`
> の素因子に限られる。**

これは全 `(s,t)` に対する主張で、`(s+1)(t+1) − (s+t) = st+1` という恒等を使って初めて
「位数だけで読める」形になる。

**(4) 6 盤での決着.** 上の判定法が与える素数の集合は小さく、6 盤すべてでその各素数に
ついて `rank_p(A) = rank_ℚ(A)` が成り立つ。よって `coker(A)` は自由で、torsion は 0。

| 盤 | s | t | alpha | beta | alpha−beta | 臨界素数 | rank |
|---|---|---|---|---|---|---|---|
| doily | 2 | 2 | 9 | 4 | 5 | 2, 3, 5 | 10 |
| GQ(2,4) | 2 | 4 | 15 | 6 | 9 | 2, 3, 5 | 21 |
| W(3,3) | 3 | 3 | 16 | 6 | 10 | 2, 3, 5 | 25 |
| H(3,4) | 4 | 2 | 15 | 6 | 9 | 2, 3, 5 | 21 |
| W(3,5) | 5 | 5 | 36 | 10 | 26 | 2, 3, 5, 13 | 91 |
| W(3,7) | 7 | 7 | 64 | 14 | 50 | 2, 5, 7 | 225 |

`alpha beta (alpha−beta) = 0, 1` が起きないので「素数がない」退化は起きない。

## 検証

- ゲート 89 個、失敗 0。うち判定法の恒等（`alpha beta (alpha−beta) = (s+1)(t+1)(s+t)(st+1)`）
  6 件、`(A A^T)(A A^T − alpha)(A A^T − beta) = 0` の厳密整数証明書 4 件（`v ≤ 60` の盤のみ）、
  臨界素数での `rank_p = rank_ℚ` 6 件。`W(3,5)` と `W(3,7)` の証明書は「theory」
  （2 本のトレース方程式から従う）と明記し、密な整数積では計算していない。
- 走査は 18 素数（2..61）で行い、判定法が要求する臨界素数の集合がその真部分集合であることを
  テストで確認した。臨界素数以外でも `rank_p = rank_ℚ` が成り立つ（判定法は十分条件）。
- 較正: `GQ(1,1)`（2x2 格子、4 点 4 線）で rank 3・nullity 1 を手計算と照合。
  Fano 平面 `PG(2,2)` の接続行列は `|det| = 24` で不変量 `1,1,1,1,2,2,6`、積が 24 に一致。
- 変異 17 件、17 捕捉、生存 0。

## 限界

- 判定法は「どの素数が現れうるか」を絞るだけで、一般 `(s,t)` で不変量が 1 であることは
  示していない。6 盤と `W(3,q)` 族（q = 2,3,5,7）で閉じただけである。
  Sin の総説（*Sci. China Math.* 56, 2013、arXiv:1401.8210）は一般四元数の接続行列の
  Smith 標準形を未解決として挙げている。
- `W(3,q)` の **p-rank** 自体は公表済み（Sastry–Sin, Proc. Sympos. Pure Math. 63, 1998 が
  偶数 q、Chandler–Sin–Xiang, *J. Algebra* 318, 2007、arXiv:math/0603100 が奇数 q）。
  本項の寄与は p-rank の値ではなく、判定法と、それが有限個の素数で閉じるという構造である。
- `H(3,4)` の向き `(s,t) = (4,2)` は corpus の盤モジュール（`K2476`）から取っており、
  本項では導いていない。
- "Smith 群が点/線の非対称性を見ない" は定理ではなく恒等（転置で不変なだけ）であり、
  主張として立てていない。実際 6 盤すべてで Smith 群は自明なので何も分離しない。
