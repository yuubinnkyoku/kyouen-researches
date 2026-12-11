---
id: K2139
title: "捻れの位数は指数で書けば厳密：v_2|tor H_k(C_H)| = Ω_k − r_k + c_k。Ω_k は H_k(L) の 2-part の指数和、r_k は捻れ部分加群への δ の像の次元であり、因子の個数 t_k と群全体での rank δ_k で書いた系は 108 次数中 4 次数で誤る"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "δ_k は H_(k-1)(D) に落ち、そこは F_2 ベクトル空間なので 2δ_k(x) = δ_k(2x) = 0。よって 2H_k(L) ⊂ ker δ_k"
- "ker δ_k ∩ T_k は T_k → T_k/2T_k による ker(δ̄) の引き戻しなので、位数は |2T_k| · 2^(t_k − r_k) = 2^(Ω_k − r_k)。Ω_k = v_2|T_k|、t_k = dim T_k/2T_k、r_k = dim δ_k(T_k)"
- "系：v_2|tor H_k(C_H)| = (Ω_k − r_k) + c_k、c_k = dim H_k(D;F_2) − rank δ_(k+1)。蛇の短完全列 0 → coker δ_(k+1) → H_k(C_H) → ker δ_k → 0 は位数を掛け、coker は初等アーベル群 H_k(D) の商"
- "round 95 の (t_k − rank δ_k) + c_k が誤る理由は独立に二つ。t_k は因子の個数で v_2|T_k| ではない（差 e_k = Ω_k − t_k が指数超過、不変因子 4 以上で非零）。rank δ_k は自由加群 Z^(β_k) の像を含むが式が必要とするのは r_k だけ"
- "両者が一致するのは H_k(L) の 2-part が初等アーベル群のときで、それは round 94 が型の障害として特定した仮定と同じ"
- "位数も型も同じ仮定で止まる"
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
artifacts:
- path: research/experiments/w3q-small-complex-order-20261211/orders.py
  role: solver
  note: "lattice_data() が A_k の Smith 分解から H_k(L) の生成元と位数を取り、δ_k を捻れ生成元で評価する。analyse() が Ω_k, r_k, c_k, rank δ_k を返す"
- path: research/experiments/w3q-small-complex-order-20261211/run.py
  role: verifier
  note: "round 89 の exact torsion（90 次数）と round 93 の live_torsion/hit/predicted_order（108 次数）に対して式を検定する。12 行 76 次数で Ω, r, c, rank δ を独立に再計算"
- path: research/experiments/w3q-small-complex-order-20261211/output/orders.json
  role: data
  note: "digest f0e3a59c（limit 60 実行）。formula 90/90、predicted 18/18、impl 76/76、lower 90/90、訂正 14 次数"
---

## 主張

`C_H,k = Z^live_k ⊕ (Z/2)^dead_k`、live-then-dead 基底で `d_k = [[A_k, 0],[B_k, E_k]]`、
右上（dead → live）ブロックは 0（K2138）。よって `D_k = 0 ⊕ (Z/2)^dead_k` は部分複体、
`L_k = Z^live_k` は自由、`0 → D → C_H → L → 0` は完全で `δ_k = H_k(B_k)`。

`T_k` を `H_k(L)` の捻れ部分加群とし

    Ω_k = v_2 |T_k|            （指数和。因子の個数ではない）
    r_k = dim δ_k(T_k)         （捻れ部分加群での像。H_k(L) 全体での像ではない）
    c_k = dim H_k(D; F_2) − rank δ_(k+1)

とおくと、すべての `k` で

    v_2 |tor H_k(C_H)| = Ω_k − r_k + c_k.

証明。`H_(k-1)(D)` は F_2 ベクトル空間なので `2 δ_k(x) = δ_k(2x) = 0`、したがって
`2 H_k(L) ⊂ ker δ_k`。`ker δ_k ∩ T_k` は `T_k → T_k/2T_k` による `ker δ̄_k` の引き戻しで、

    |ker δ_k ∩ T_k| = |2T_k| · 2^(t_k − r_k) = 2^(Ω_k − t_k) · 2^(t_k − r_k) = 2^(Ω_k − r_k).

蛇の補題は `0 → coker δ_(k+1) → H_k(C_H) → ker δ_k → 0` を与え、`coker δ_(k+1)` は
初等アーベル群 `H_k(D)` の商なので位数は積になる。よって上の式。∎

## round 95 の系との差

K2138 の系は `(t_k − rank δ_k) + c_k` と書いていた。誤りは独立に二つある。

1. `t_k` は**偶数不変因子の個数**で、`dim T_k/2T_k` に等しい。`v_2|T_k|` ではない。
   両者が一致するのは 2-part が初等アーベル群のときだけ。差 `e_k = Ω_k − t_k` は
   指数超過で、不変因子に 4 以上があるときに非零。
2. `rank δ_k` は `H_k(L)` 全体での像の次元で、自由加群 `Z^(β_k)` の像を含む。式が
   必要とするのは `r_k` だけ。`δ` が `2H_k(L)` を殺すので、自由部分は `rank δ_k` に
   `dim δ(F_2^(β_k))` を足すが `r_k` には何も足さない。

round 95 は (2) を `free_hit` として認識し、(1) を `max(0, …)` で潰した。その clamp が
「下界」に見えた理由である。

## 検証

- round 89 の exact torsion がある 90 次数すべてで `Ω_k − hit_k + coker_k` が
  `v_2(actual_torsion)` に一致（90/90）。
- exact torsion のない `H(3,4)` Sylow-2 の 2 行 18 次数で、round 93 の `predicted_order`
  と一致（18/18）。`H(3,4)/delta/Sylow2` 次数 4 は `4 − 0 + 13 = 17` で `2^17` に戻る。
- `orders.py` が `Ω, r, c, rank δ` をブロックから再計算した 12 行 76 次数で、round 93 の
  `live_torsion`, `hit`, `coker_dimension`, `delta_rank` と全一致（76/76）。保存値が式の
  要求する量であることの確認。
- `2^(c_k)` が exact torsion を割る（90/90）。
- 統制 8 件（`Z/12`、`Z/4`、coker 項が 1 の複体を含む）。

## 限界

**型**は決まらない。round 94 の障害（`Tor_1(C_k, F_2) ≠ 0`）はそのままで、本項は位数だけを
与える。`H(3,4)` Sylow-2 の 18 次数には直接の Smith 計算がなく、`2^17` は依然として
「一つの計算＋同じ位数のもう一つの導出」である。位数が `Ω_k` を必要とする以上、`H_k(L)` の
2-part の指数は避けられず、そこだけは Smith 分解（`live` 幅 ≤ 282）を使う。
