---
id: K2139
title: "捻れの位数は指数で書けば厳密：v_2|tor H_k(C_H)| = Ω_k − r_k + c_k。Ω_k は H_k(L) の捻れの 2-指数和、r_k は 2-捻れ部分加群への δ の像の次元であり、因子の個数 t_k と群全体での rank δ_k で書いた系は 108 次数中 14 次数（exact な 90 次数では 12）で誤る"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "δ_k は H_(k-1)(D) に落ち、そこは F_2 ベクトル空間なので 2δ_k(x) = δ_k(2x) = 0。よって 2H_k(L) ⊂ ker δ_k"
- "T_k^(2) を H_k(L) の捻れの 2-部分とする。ker δ_k ∩ T_k^(2) は T_k^(2) → T_k^(2)/2T_k^(2) による ker(δ̄) の引き戻しなので位数は |2T_k^(2)| · 2^(t_k − r_k) = 2^(Ω_k − r_k)。Ω_k = v_2|T_k^(2)|、t_k = dim T_k/2T_k、r_k = dim δ_k(T_k^(2))"
- "2-部分に限るのは必須：捻れに奇数部分があると |T_k/2T_k| = 2^(t_k)·|odd| となり |2T_k| = 2^(Ω_k − t_k) は崩れる（W(3,3)/delta/G 次数 2 の T_2 = Z/12 で |2T| = 6、右辺は 2）"
- "系：v_2|tor H_k(C_H)| = (Ω_k − r_k) + c_k、c_k = dim H_k(D;F_2) − rank δ_(k+1)。蛇の 0 → coker δ_(k+1) → H_k(C_H) → ker δ_k → 0 で coker は有限なので捻れに制限でき、coker は初等アーベル群 H_k(D) の商なので dim が v_2 を与える"
- "H_k(C_H) は 90 次数中 25 次数で自由部分を持つ。蛇から位数の式を出すには捻れに落とす必要があり、そこが round 96 の記述の抜けだった"
- "round 95 の (t_k − rank δ_k) + c_k が誤る理由は独立に二つ。t_k は因子の個数で v_2|T_k^(2)| ではない（差 e_k = Ω_k − t_k が指数超過、不変因子 4 以上で非零）。rank δ_k は自由加群 Z^(β_k) の像を含むが式が必要とするのは r_k だけ"
- "両者が一致するのは (Ω_k − t_k) + (rank δ_k − r_k) = 0 のとき、つまり指数超過が消え、かつ δ の自由部分への寄与が消えるとき。2-part が初等というだけでは足りない（W(3,3)/M/Sylow2 次数 2 は Ω = t = 8 だが rank δ = 9、r = 8 で食い違う）"
- "指数和であって因子の個数ではない"
relations:
- type: depends_on
  target: K2138
  note: "錐の分解、δ_k = H_k(B_k)、蛇の完全列をそのまま使う"
- type: extends
  target: K2138
  note: "K2138 の系の (t_k − rank δ_k) を (Ω_k − r_k) に置き換える。主張そのものではなく系の訂正"
- type: depends_on
  target: K2132
  note: "奇数部分が H_k(L) に等しいという主張と合わせると、全素数の位数が H_k(L) と mod 2 データで決まる"
- type: refutes
  target: K2136
  note: "位数が拡大類に残るという主張は K2138 の段階で否定済み。本項はその訂正の最終形"
artifacts:
- path: research/experiments/w3q-small-complex-order-20261211/orders.py
  role: solver
  note: "lattice_data() が A_k の Smith 分解から H_k(L) の生成元と位数を取り、δ_k を捻れ生成元で評価する。analyse() が Ω_k, r_k, c_k, rank δ_k を返す。round 97 の監査で 2 件の欠陥を修正（Vinv の転置スライス、偶数因子の数え方）"
- path: research/experiments/w3q-small-complex-order-20261211/run.py
  role: verifier
  note: "round 89 の exact torsion（90 次数）と round 93 の live_torsion/hit/predicted_order（108 次数）に対して式を検定する。12 行 76 次数で Ω, r, c, rank δ を再計算。ただし predicted 18/18 は定義から恒真で検定ではない（round 97 の監査）"
- path: research/experiments/w3q-small-complex-order-20261211/output/orders.json
  role: data
  note: "digest f0e3a59c（limit 60 実行）。formula 90/90、impl 76/76、lower 90/90、訂正 14 次数"
- path: research/experiments/w3q-torsion-type-20261211/run.py
  role: verifier
  note: "round 97。各次数で型を直接計算し、同じ 108 次数で位数の式を独立に再検定する"
---

## 主張

`C_H,k = Z^live_k ⊕ (Z/2)^dead_k`、live-then-dead 基底で `d_k = [[A_k, 0],[B_k, E_k]]`、
右上（dead → live）ブロックは 0（K2138）。よって `D_k = 0 ⊕ (Z/2)^dead_k` は部分複体、
`L_k = Z^live_k` は自由、`0 → D → C_H → L → 0` は完全で `δ_k = H_k(B_k)`。

`T_k` を `H_k(L)` の捻れ部分加群、`T_k^(2)` をその 2-部分とし

    Ω_k = v_2 |T_k^(2)|        （指数和。因子の個数ではない）
    t_k = dim T_k/2T_k         （因子の個数。T_k/2T_k = T_k^(2)/2T_k^(2)）
    r_k = dim δ_k(T_k^(2))     （2-捻れ部分加群での像。H_k(L) 全体での像ではない）
    c_k = dim H_k(D; F_2) − rank δ_(k+1)

とおくと、すべての `k` で

    v_2 |tor H_k(C_H)| = Ω_k − r_k + c_k.

証明。`H_(k-1)(D)` は F_2 ベクトル空間なので `2 δ_k(x) = δ_k(2x) = 0`、したがって
`2 H_k(L) ⊂ ker δ_k`。よって `ker δ_k = π^(-1)(W)`、`W = ker δ̄_k ⊂ H_k(L)/2H_k(L)`。
`T_k/2T_k → H_k(L)/2H_k(L)` は単射（`H_k(L)/2H_k(L) = T_k/2T_k ⊕ (F_2)^(β_k)`）なので
`W_T = W ∩ T_k/2T_k = ker δ̄_k|_{T_k/2T_k}`、`dim W_T = t_k − r_k`。したがって

    ker δ_k ∩ T_k^(2) = π^(-1)(W_T),   |ker δ_k ∩ T_k^(2)| = |2T_k^(2)| · 2^(t_k − r_k).

ここで `|2T_k^(2)| = |T_k^(2)| / |T_k^(2)/2T_k^(2)| = 2^(Ω_k − t_k)` なので
`2^(Ω_k − r_k)`。

蛇の補題は `0 → coker δ_(k+1) → H_k(C_H) → ker δ_k → 0` を与える。`coker δ_(k+1)` は
初等アーベル群 `H_k(D)` の商なので有限、よって捻れに制限して
`0 → coker δ_(k+1) → tor H_k(C_H) → tor ker δ_k → 0` が完全で位数は積になる。
`coker` の 2-部分の次元が `c_k` だから、上の式。∎

## どこで 2-部分に限るか

初版は `|2T_k| = 2^(Ω_k − t_k)` と書いていた。これは `T_k` が 2-群のときだけ正しい。
捻れに奇数部分があると `T_k/2T_k` は奇数部分をそのまま含むので
`|T_k/2T_k| = 2^(t_k)·|T_k^{odd}|`、`|2T_k| = |T_k^{odd}|·2^(Ω_k − t_k)` になる。本項の
データに反例がある：`W(3,3)/delta/G` 次数 2 は `T_2 = Z/12` で `|2T| = 6`、右辺は 2。
`H(3,4)/delta/G` 次数 4 の `T_4 = Z/18`（両辺 6 と 2）、`H(3,4)/M/G` 次数 4 の
`T_4 = Z/9`（9 と 1）。v_2 の式は生き残るが、表示した等式は誤りだった。

同じ段落の「位数は積になる」も、`H_k(C_H)` が 90 次数中 25 次数で自由部分を持つ以上、
捻れに落としてからでないと使えない。

## round 95 の系との差

K2138 の系は `(t_k − rank δ_k) + c_k` と書いていた。誤りは独立に二つある。

1. `t_k` は**偶数不変因子の個数**で `dim T_k/2T_k` に等しい。`v_2|T_k^(2)|` ではない。
   差 `e_k = Ω_k − t_k` は指数超過で、不変因子に 4 以上があるときに非零。
2. `rank δ_k` は `H_k(L)` 全体での像の次元で、自由加群 `Z^(β_k)` の像との**和集合の**
   次元 `dim(δ(F_2^(β_k)) + δ(T_k/2T_k))` である。和 `r_k + dim δ(F_2^(β_k))` ではない
   （両者が同じ直和成分に落ちれば重なる）。式が必要とするのは `r_k` だけ。

二つの式が一致する条件は `(Ω_k − t_k) + (rank δ_k − r_k) = 0` であって、「2-part が
初等」ではない。初等なら `Ω_k = t_k` で第 1 項だけが消える。`W(3,3)/M/Sylow2` 次数 2 は
`Ω = t = 8` かつ `rank δ = 9`, `r = 8` で、初等なのに食い違う。

## 検証

- round 89 の exact torsion がある 90 次数すべてで `Ω_k − hit_k + coker_k` が
  `v_2(actual_torsion)` に一致（90/90）。
- `2^(c_k)` が exact torsion を割る（90/90）。
- `orders.py` が `Ω, r, c, rank δ` をブロックから再計算した 12 行 76 次数で、round 93 の
  `live_torsion`, `hit`, `coker_dimension`, `delta_rank` と全一致（76/76）。ただしこれは
  同じ Smith 実装と同じブロック構成を使うので「独立」ではない。確認しているのは保存値が
  式の要求する量であることまでである。
- 統制 8 件。うち「`Ω_k` が因子の個数を上回る」は不変量ではなく（`Z/9` で破れる）、
  round 97 の監査で外した。
- **空虚な検定が一つある**：exact torsion のない 18 次数に対する「predicted 18/18」は
  `predicted_order = 2^(coker)·(∏ live_torsion)/2^(hit)` と式が同じ量を別経路で書いた
  だけなので、原理的に外れない。round 97 がこの 18 次数を直接計算して置き換えた。

## 限界

本項は位数だけを与え、**型**（`Z/4` か `(Z/2)^2` か）は与えない。型は round 97 が
次数ごとの直接計算で求めた（K2140）。位数の式が `Ω_k` を必要とする以上、`H_k(L)` の
2-指数は避けられず、そこだけは Smith 分解（`live` 幅 ≤ 282）を使う。
