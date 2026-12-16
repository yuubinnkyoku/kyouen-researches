---
id: K2514
title: "W(3,q) で交わらない 2 線に交わらない線は可逆対称 2×2 行列で parametrize され、2 本が交わる ⟺ det(β₁−β₂)=0、本数は q²(q−1)。射影類ではなく行列そのもので、N_β と N_{λβ} は別の線。aligned な regulus は {L, M} ∪ {N_{λI}} で q+1 本すべて盤の線"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "the lines of W(3,q) skew to a fixed skew pair are the graphs of isomorphisms L -> M with symmetric beta, and they are parametrised by invertible symmetric 2x2 matrices"
- "two such lines meet exactly when det(beta_1 - beta_2) = 0"
- "the number of lines of W(3,q) meeting neither L nor M is q^2 (q-1)"
- "N_beta and N_{lambda beta} are different lines unless lambda = 1, so the parameter is the matrix and not its projective class"
- "the regulus attached to the pair is L, M and the scalar lines N_{lambda I}, and all q+1 of them are lines of the quadrangle"
- "spreads through a fixed skew pair are the cliques of size q^2-1 of the invertible-symmetric-matrix graph"
- 交わらない 2 線に交わらない線の対称行列モデル
- 対称行列モデルの交わり判定
- スカラー行列が regulus を与える
relations:
- type: extends
  target: K2511
  note: "K2511 は spread 複体の交わりを数えただけで、spread の局所構造を持っていない。本項は 1 組の交わらない 2 線の上で線の集合を可逆対称行列の空間として同定し、交わりを det の非零性に、regulus をスカラー行列に翻訳する。K2511 の数値を書き換えない"
- type: depends_on
  target: K1820
  note: "spread の総数 q²(q²−1)/2 は K1820 が q=2,3,5,7 で確認している。本項はその総数を使わず、局所モデルだけを主張する"
- type: related
  target: K2515
  note: "本項のモデルで spread は「大きさ q²−1 の clique」になり、K2515 の交わり分布の説明を与える。K2515 側は数え上げだけで、本項のモデルを仮定しない"
- type: related
  target: K1603
  note: "K1603 は L と L^⊥ を結ぶ (q+1)² 本の線が相異なる等方線であることを持つ。本項は L, M が交わらない場合の graph 表示で、設定が違う"
artifacts:
- path: research/experiments/w3q-spread-regulus-20261216/spreadmodel.py
  role: solver
  note: "W(3,q) を symplectic form から構成し、spread を完全被覆で列挙し、1 組の交わらない 2 線について (i) 幾何的に数えた「両方に交わらない線」と (ii) 可逆対称行列からの parametrize の像を集合として比較し、(iii) det(β₁−β₂)=0 と subspace 交わりの一致を全対で検査し、(iv) 射影 transversal を全て満たす盤の線として regulus を独立に計算する"
- path: research/experiments/w3q-spread-regulus-20261216/output/model.json
  role: data
  note: "q=2,3,4,5 の点・線・spread 数・交わり分布・モデルの各数・regulus・共通集合。canonical JSON で 2 回 byte 一致（sha256 4f8b092a7090b00d00cd688767e5aa13b55467277b5811149555e260063d52ba）"
- path: research/experiments/w3q-spread-regulus-20261216/test_spreadmodel.py
  role: verifier
  note: "18 tests。体の演算（F_4 の表引きは生の減算で壊れることの回帰を含む）、Q⁺(3,q) の零点数の手計算較正 (q+1)²、モデルの全数一致、concurrency の独立検査、λβ が別の線であること、各盤の census"
- path: research/experiments/w3q-spread-regulus-20261216/README.md
  role: proof
  note: "モデルの証明（V = L ⊕ M、graph 表示、等方性 ⟺ β の対称性、可逆性、行列の個数 q³−q²）、regulus の証明、clique 表示、検証と限界"
---

## 設定

`V = F_q^4`、`b` を非退化交代形式とし、`W(3,q)` を点 = 1 次元部分空間、線 = 全等方 2 次元部分空間
とする generalized quadrangle とする。点も線も `(q+1)(q²+1)` 個。

`L, M` を交わらない 2 直線（`L ∩ M = 0`）とする。`dim L + dim M = 4 = dim V` なので `V = L ⊕ M`。
さらに `b: L × M → F_q` は完全対である。実際 `b(L, m) = 0` なる `m ∈ M` があれば
`L ⊕ ⟨m⟩` は 3 次元の全等方部分空間になり、`b` の非退化性に反する。

## 主張

1. **graph 表示.** `W(3,q)` の線 `N` が `N ∩ L = N ∩ M = 0` を満たすとき `N` は線型同型
   `φ: L → M` の graph `N_φ = {(x, φx) : x ∈ L}` であり、`N_φ` が全等方であることは
   `β(x, y) = b(x, φy)` が対称であることと同値。対称なら `β` は自動的に可逆。
   よってこのような線は**可逆対称 2×2 行列** `β` で parametrize される。

2. **交わりの判定.** `N_{β_1} ∩ N_{β_2} = 0` ⟺ `det(β_1 − β_2) ≠ 0`。

3. **本数.** `q²(q−1)`。対称 2×2 行列は `q³` 個、そのうち特異なものは階数 0 の 1 個と
   階数 1 の `(q−1)(q+1) = q²−1` 個で計 `q²`、よって可逆は `q³ − q² = q²(q−1)`。

4. **スカラー行列が regulus.** `N_β` が `L, M` の定める射影 transversal すべてと交わるのは
   `β` がスカラー行列のときだけ。よって `{L, M} ∪ {N_{λI} : λ ∈ F_q^*}` は `q+1` 本の
   相異なる線で、そのすべてが盤の線。これは `Q⁺(3,q)` の一組の rule で、反対側の rule は
   `{(x, ψx) : x ∈ PG(L)}`（`ψ` は `b` の定める `L → M` の同型）。

5. **clique 表示.** したがって `{L, M}` を含む spread は、可逆対称行列のグラフ
   （辺 = `det(β₁−β₂) ≠ 0`）の大きさ `q²−1` の clique と一対一。

## 証明

**(1)** `N ∩ L = 0` なら射影 `N → M`（`L` に沿う）は単射、`dim N = dim M = 2` なので同型、
よって `N` はある線型同型 `φ: L → M` の graph。`N` の等方性は任意の `x, x' ∈ L` に対し
`b(x, φx') + b(φx, x') = 0` と同値。`b` による `M ≅ L^*` の同定の下で
`b(x, φx') = β(x', x)`、`b(φx, x') = β(x, x')` なので、これは `β` の対称性。
`β` が対称で `φ` が同型なら可逆。逆に `β` 対称可逆なら `φ = b^{-1}β` は同型で
`N_φ` は全等方。

**(2)** `N_{β_1} ∩ N_{β_2} ≠ 0` ⟺ ある `x ≠ 0` で `φ_{β_1} x = φ_{β_2} x`
⟺ `φ_{β_1} − φ_{β_2}` が特異 ⟺ `β_1 − β_2` が特異（`φ` と `β` は可逆写像で移り合う）。

**(3)** 上の個数。`q=2,3,4,5` で `4, 18, 48, 100` を計算が再現（ゲート）。

**(4)** `T_x = ⟨x, ψx⟩`（`x ∈ PG(L)`）を transversal とする。`N_β` が `T_x` と交わるのは
`φ_β x` と `ψ x` が比例するときだけ。`q+1` 個の `x` すべてでこれが成り立てば
`φ_β = λψ`、すなわち `β = λI`。逆に `β = λI` なら全 `x` で成り立つ。`λ` は `q−1` 個あり、
`N_{λI}` は行列が違えば線も違うので相異なる。合計 `q+1` 本。計算は `q=2,3,4,5` で
regulus の大きさ `3,4,5,6`、スカラー行列の本数 `1,2,3,4`、および
「射影 transversal 全部と交わる盤の線」がちょうどこの集合であることを確認している（ゲート）。

**(5)** spread は `L, M` の他に `q²−1` 本を必要とし、それらは必ず「両方に交わらない線」から
選ばれ、互いに交わらない。`L ∪ M` の外の点数は `(q+1)(q²−1)` で `q²−1` 本の線の点数の和に
等しいので、互いに交わらないことを課せば被覆は自動。よって clique との一対一。

## 限界

- 証明したのはモデルと regulus だけ。`1` か `q+1` の法則そのものは本項では扱わない（K2515）。
- `L, M` を通る regulus は一意ではない。本項の `{N_{λI}}` は `b` から決まる特定のもので、
  計算上 `q=3` では共通線集合の 114/270 だけがこの regulus に一致する（残りは別の regulus）。
  査読による数え上げ: `L ∪ M` を通る二次曲面は `PG(3,q)` の net をなし、`(q+1)²` 個が特異
  （平面対）、`q(q²−1)` 個が滑らかな双曲型。よって交わらない 2 線を通る regulus は
  `q(q²−1)` 個ある。本項の `{N_{λI}}` を載せるのはこのうち `b` から決まる 1 個。
- **対称であって交代ではない.** 条件は `β` の対称性で、交代性ではない。交代で課すと個数が
  `q−1` になり `q>2` で計算と合わない。標数 2 では対称行列が交代でもあり得るので
  （`J = [[0,1],[1,0]]` など）ここは混同しやすい。
- 文献上の先行は未確認。本項は計算と上の証明に限る。
