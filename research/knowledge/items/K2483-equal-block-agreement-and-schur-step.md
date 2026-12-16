---
id: K2483
title: "等サイズの軌道対では A と dH が位置ごとに一致する（32 行の測定で mismatch 0）が、単元の集合は一致しない（9 行で相違、|O|=1・|W|=2・A=2 なら dH=1）— 軌道行列の 1 対 Schur ステップはホモロジーを保ち、746 個のランダム複体と 17 個の実行列で不一致 0、29 行で 7653 対を消して 15306 セルを削る"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the coinvariant and invariant differentials agree on equal-size orbit pairs
- unit positions of A and dH differ
- the one-pair Schur step on the orbit matrix is homology preserving
- 等サイズブロックで A = dH
- 軌道行列の Schur ステップの検証
relations:
- type: extends
  target: K2467
  note: "ゲージ恒等式 |O|*A[W][O] = |W|*dH[W][O] を、位置ごとの等式（等サイズ）と、単元集合が一致しないという反例（9 行）に分解する。K2467 は係数を 291440 位置で測ったが、本項は『どの位置で両者が同じ行列になるか』と『単元が一致しないこと』を分けて記録する"
- type: depends_on
  target: K2468
  note: "五複体の同定と Q_k = ⊕Z/|Stab_O| を使う。本項のステップは K2468 の C_H/L の行列に対して行い、17 行で完全な Smith 標準形と一致することを確認する"
- type: related
  target: K2482
  note: "等変マッチングが等サイズ対しか消せないという補題の、行列側の対応物。補題が『消せる対』を制限し、本項は『消す操作そのものは非等変なら常に合法』であることを検証する"
- type: related
  target: K2115
  note: "Sylow3/Sylow5 の不変行。本項の census は同じ 32 行で units と等サイズ単元の比を測り、Sylow5 行が 99.6-100% であることを記録する"
artifacts:
- path: research/experiments/w3q-morse-gauge-20261216/output/census.json
  role: data
  note: "32 行。軌道 58600、A の単元 289723、等サイズ単元 288282、equal_block_mismatches=0、rows_inv_units_differ_from_equal=9、d2_bad=0、collapse_rows=29、collapse_verified=17、collapse_disagrees=0、collapse_steps=7653"
- path: research/experiments/w3q-morse-gauge-20261216/engine.py
  role: solver
  note: "Schur ステップは『ピボット列を他の列から引く → 上の行列から τ 行を落とす → 下の行列から σ 列を落とす』の 3 手。落とし忘れが過去のバグで、テストが pin している"
- path: research/experiments/w3q-morse-gauge-20261216/run.py
  role: solver
  note: "census ドライバ。dH は軌道和の境界を代表セルで読む定義から作り、ゲージ恒等式を仮定しない"
- path: research/experiments/w3q-morse-gauge-20261216/test_morse.py
  role: verifier
  note: "3-cycle・filled triangle・Z/3・退化例、種固定のランダム複体 80 例、実行列、artifact のゲート"
- path: research/experiments/w3q-morse-gauge-20261216/mutate.py
  role: verifier
  note: "10 変異で 9 が捕捉、1 は等価（A の単元位置に下次数側の軌道が大きいものが無い）として理由つきで保存。うち 2 つは今回見つかったバグ（次数の取り違え、上の行列の τ 行の落とし忘れ）を再現する。同幅の変異が __pycache__ で生き残る問題も修正済み"
---

# 等式の成り立つ範囲

ゲージ恒等式（K2467）は `|O|·A[W][O] = |W|·dH[W][O]`、すなわち
`dH[W][O] = (|O|/|W|)·A[W][O]` である。ここから 3 つが出る。

1. `|O| = |W|` なら因子は 1 で `dH[W][O] = A[W][O]`。`dH` を軌道和の境界から
   定義どおりに作り、等サイズの位置ごとに `A` と突き合わせた結果は
   `equal_block_mismatches = 0`。両者が同じ行列になるのはこのブロックだけである。
2. `A[W][O] ∈ {±1}` かつ `|O| ≠ |W|` なら `dH[W][O] ∉ {±1}`。K2482 により等変
   キャンセルは等サイズ対でしか起こらないので、この位置は等変的には使えない。
3. **逆向きは成り立たない.** `|O| = 1`、`|W| = 2`、`A[W][O] = 2` のとき
   `dH[W][O] = 1` で、`dH` の単元が `A` の単元でない。census は 32 行中 9 行で
   `inv_units ≠ equal_units` を観測する。したがって「単元の位置が一致する」は偽で
   あり、本項は主張しない。成り立つのは「等サイズで `A` が単元なら `dH` も単元で
   両者は等しい」という一方向だけである。

# 1 対 Schur ステップ

自由 `Z` 加群の複体で `τ ∈ C_k`、`σ ∈ C_{k-1}`、`ε = ⟨σ, dτ⟩ = ±1` とする。

```
d'x = π_{≠σ}(dx - ε^{-1}⟨σ, dx⟩ dτ)      (x ∈ C_k, x ≠ τ)
d'y = dy から τ 成分を落としたもの        (y ∈ C_{k+1})
d_{k-1} は σ 列を削除、他の微分はそのまま
```

その後 `σ, τ` を落とす。基底変換と可縮な対の削除なので `H_*` は変わらない。
これは等変マッチングではない: セルの対に対応するのは `|O_σ| = |O_τ|` のときだけ
（K2482）。

正当性は仮定せず測る。

- ランダム複体 746 個（`d^2=0` を構成で保証、成分は `{±1, ±2}`、行列 2 枚と 3 枚）で
  前後の `H_*` の不一致 0。
- 合成 4 例: 3-cycle は `H_1 = Z` を保ち、filled triangle は 3 手で 1 点に落ち、
  `Z --3--> Z` は `Z/3` を保って 1 手も消さず、退化した 2 点の例も扱える。
- **実行列 17 行**を完全な Smith 標準形と比較して不一致 0
  （`collapse_verified = 17`、`collapse_disagrees = 0`）。走らせた 29 行で
  7653 手、15306 セルを削除。

# 途中で見つかった 2 つのバグ

どちらもこちら側の誤りで、テストが pin している。

1. 生存ラベルを 1 つ下の次数に記録すべきところを上の次数に記録していた。filled
   triangle に余分な `H_1 = Z` が出る形で発覚した。
2. 消したセルの行を上の行列から落としていなかった。落とさないと、消えたセルを指す
   参照が残る。

さらに「このステップはホモロジーを保たない」という主張を一度書いたが、これは誤り
だった。私が手で計算したのは Schur 補正を入れない単純削除であり、ステップそのもの
ではなかった。`muse-ember-1.1-free` が両方の読みを再計算して私の版を却下し、
本項のデータにも反例は無い。

# 主張しないこと

- 軌道版 Morse 不等式。`m_k ≥ b_k` は臨界軌道を数えると偽（自由推移作用と孤立点）。
  正しい形は `[H:S]` 重み付きか `dim H_k(X^K;Q)` 経由（Brown 1974）。
- `critical_lower_bound` は組合せ上の上限 `orbits − 2·min(Σ_deg match, ⌊orbits/2⌋)`
  であって Morse 不等式ではない。`min` が要るのは 1 つの軌道が 2 つの次数対で使われ
  うるからで、外すと負になる（この誤りはそれで発覚した）。
- 予算外だった行の計算。`Sylow5` 行は削減後も広すぎ、今回の時間では完全な SNF に
  到達していない。
