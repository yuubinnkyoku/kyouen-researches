---
id: K2482
title: "H 不変なマッチングの対は同じ点固定部分群をもつ（σ⊂τ が対なら Stab(σ)=Stab(τ)、partner 写像は軌道の全単射、よって |O_σ|=|O_τ|）— 系として等サイズでない軌道対は等変 Morse で消せない。実測では Z/9 と Z/6 が住む H(3,4) の G 行が units=1・equal=0 で圧縮可能な対が 1 つも無く、Sylow5 行は 99.6-100% が等サイズで阻害は層別化されている"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- an H-invariant matching pairs equal pointwise stabilisers
- equivariant Morse compression cannot cross a stabiliser stratum
- the obstruction to equivariant discrete Morse theory on the cap complex
- 等変 Morse の安定化部分群による障害
- 同じ軌道サイズの対しか消せない
relations:
- type: depends_on
  target: K2467
  note: "軌道基底でのゲージ恒等式 |O|*A[W][O] = |W|*dH[W][O] を使う。本項の系は『等サイズの位置でだけ A の単元が dH の単元でもある』という形で、K2467 の恒等式の一方向の読みである"
- type: depends_on
  target: K2468
  note: "Q_k = ⊕_{live O} Z/|Stab_O| という五複体の同定を使う。本項は Q の成分位数が等変圧縮で消えるのは等サイズ対だけだと述べ、K2468 が導出した Z/9 と Z/6 の行ではその対が存在しないことを実測する"
- type: related
  target: K2115
  note: "Sylow3/Sylow5 の不変行を扱う。本項の census はその同じ 32 行で equal/units を測り、Sylow5 行が 99.6-100% 等サイズであることを示す。K2115 の行が等変的に圧縮しやすい側であることの説明になる"
- type: related
  target: K2465
  note: "不変微分 dH の読みを確定した項。本項の equal_block_mismatches=0 はその読みを位置ごとに A と突き合わせたもので、9 行では単元集合が一致しないという反例つきである"
artifacts:
- path: research/experiments/w3q-morse-gauge-20261216/engine.py
  role: solver
  note: "軌道サイズ、A の単元走査、反復版の最大マッチング、d^2 ゲート、1 対 Schur ステップ"
- path: research/experiments/w3q-morse-gauge-20261216/run.py
  role: solver
  note: "4 盤 x 2 側 x 4 部分群の 32 行 census。canonical JSON を書き、タイミングも浮動小数も含めない"
- path: research/experiments/w3q-morse-gauge-20261216/output/census.json
  role: data
  note: "32 行・軌道 58600・A の単元 289723・等サイズ単元 288282・d2_bad=0・equal_block_mismatches=0・collapse_disagrees=0"
- path: research/experiments/w3q-morse-gauge-20261216/test_morse.py
  role: verifier
  note: "合成 4 例（3-cycle・filled triangle・Z/3・退化例）、種を固定したランダム複体、実行列、artifact のゲート"
- path: research/experiments/w3q-morse-gauge-20261216/mutate.py
  role: verifier
  note: "10 個の変異を 1 つずつ当てて指定テストが落ちることを要求する"
- path: research/experiments/w3q-morse-gauge-20261216/README.md
  role: proof
  note: "補題の証明、ゲージ系の成り立つ向きと成り立たない向き、census 表、Schur ステップの検証、主張しないこと"
---

# 補題

`X` を有限単体複体、`H` を有限群で単体的に作用するものとし、`C` を
`H` 不変な基底をもつ単体鎖複体とする。マッチングとは `σ` が `τ` の余次元 1 の面で
あるような対 `(σ, τ)` の族で、各セルは高々 1 対にしか入らないものとする。
対の集合が `H` 不変なときマッチングは `H` 不変である。

**補題.** `(σ, τ)` が対ならば `Stab(σ) = Stab(τ)` であり（位数が等しいだけでなく
部分群として一致する）、`gσ ↦ gτ` は `Hσ → Hτ` の全単射を定める。特に
`|Hσ| = |Hτ|`。

**証明.** `h ∈ Stab(σ)` とすると `(hσ, hτ) = (σ, hτ)` も対であり、`σ` の相手は
ただ 1 つだから `hτ = τ`。逆に `hτ = τ` から `hσ = σ`。よって両者の固定部分群は
一致し、`gσ ↦ gτ` は well-defined、逆写像 `gτ ↦ gσ` をもつので全単射。∎

非輪状性は使わない。点固定についても無料で、`h` が `σ` を点的に固定し `τ` を保てば、
`τ` の `σ` の外にある 1 点も固定される。

# 系

`H` 不変なマッチングは軌道対を丸ごと消し、しかも固定部分群が一致する対しか消せない。
サイズ `m` の軌道のセルはサイズ `m` の軌道のセルとしか対になれない。したがって
`Q_k = ⊕_{live O} Z/|Stab_O|` の成分位数は、等しい対を削除する仕方でしか変わらない。

ゲージ恒等式 `|O|·A[W][O] = |W|·dH[W][O]` と合わせると、等変キャンセルは
`|O| = |W|` の位置でしか起こりえず、その位置では `A` と `dH` が一致する
（K2483 が位置ごとに実測）。逆向きは成り立たない: `|O|=1`、`|W|=2`、`A=2` のとき
`dH=1` であり、`dH` の単元は `A` の単元でないことがある。census はこの相違を
32 行中 9 行で見つける。成り立つのは一方向だけである。

# 実測

`H(3,4)/M/G` は `units=1`、`equal=0`、`H(3,4)/delta/G` も `units=1`、`equal=0`。
補題によりこれら 2 行では **`H` 不変な非輪状マッチングは 1 対も消せない**。
その 2 行こそ K2468 が `H_5(Q)=Z/9`、`H_4(Q)=Z/6`、`H_4(im t) → H_4(C^H)` が零写像
であることを導いた行である。`W(3,3)` の `G` 行は `units=2`、`equal=1` で、
4 つある半分のうち高々 1 対しか使えない。

一方 `Sylow5` 行は `equal/units` が 99.6-100%、大きい `Sylow2` 行でも 91-98% である。
障害は群について層別化されていて絶対的でない。自由作用なら通常の Morse 圧縮が可能で
あり（`muse-ember-1.1-free` の指摘）、`Sylow5` 行はその regime に近い。そこでの
制約は補題ではなく軌道数である。

# 主張しないこと

- 軌道版の Morse 不等式 `m_k ≥ b_k` は偽である。`H` が `|H|` 個の孤立点に自由かつ
  推移的に作用すれば `m_0 = 1` だが `b_0 = |H|`。正しい形は `[H:S]` で重み付けした
  `b_k ≤ Σ_(S) m_{k,(S)}[H:S]`、あるいは `dim H_k(X^K;Q)` と Burnside 環の
  Euler 標数（Brown, Invent. Math. 27 (1974)）。
- `critical_lower_bound` は軌道数だけからの組合せ上の上限であって Morse 不等式ではない。
- `Q` のねじれが一般に到達不能だとは言わない。等しい成分対の削除は等変的にも起こる。
  消せないのは安定化部分群をまたぐ対だけである。

# 先行

補題は初等的で新しくない。実質は Donau, *Equivariant Algebraic Morse Theory*
(arXiv:1803.09098) の Remark 3.2 と Lemma 3.3（`a ≺ gb ⟹ gb = b` と
`∂: span(Gb) → span(G∂b)` が同型）にあり、`G`-CW 複体については Freij,
*Equivariant discrete Morse theory* (Discrete Math. 309 (2009) 3821-3829) から従う。
本項の寄与は、この補題を K2467/K2468 の軌道データに当てて、Z/9 と Z/6 が住む行では
圧縮可能な対が存在しないことを数える点にある。
