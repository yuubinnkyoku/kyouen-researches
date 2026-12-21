---
id: K2138
title: "錐の連結写像は微分の非対角ブロック B_k そのものである：δ_k = H_k(B_k)。よって |tor H_k(C_H)| = |coker δ_(k+1)| · |tor ker δ_k| が格子計算なしで出て、H(3,4)/delta/Sylow2 次数 4 の 2^17 が第二の独立計算で確認される"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "C_H の鎖加群は Z^live ⊕ (Z/2)^dead、微分は [[A,0],[B,E]]。死んだ生成元 e（2e=0）は位数 2 の元にしか写れず、C_(k-1)[2] = 0 ⊕ (Z/2)^dead に live 成分は無いので右上（dead → live）ブロックが 0。左下は B_k で、それこそ δ の中身"
- "live 輪体 x（A_k x = 0）の持ち上げは (x,0) でよく、d_k(x,0) = (0, B_k x) は既に D_(k-1) に入る。補正項が要らないのは右上（dead → live）ブロックが 0 だから"
- "系：短完全列は位数を掛けるので |tor H_k| = |coker δ_(k+1)| · |tor ker δ_k|。2-part は v_2|tor H_k| = (Ω_k - r_k) + c_k（round 96 で訂正、K2139）。c_k = dim H_k(D;F_2) - rank δ_(k+1)"
- "H(3,4)/delta/Sylow2 次数 4：β=1, t=4, rank δ_4=0, dim H_4(D;F_2)=16, rank δ_5=3, c_4=13 なので v_2 = 4-0+13 = 17。rank δ_4=0 なので自由部分に当たらず下限ではなく等式"
- "同じ次数で round 94 は solve が 20 分を超えて終わらなかった。ここでは構築 3.8 秒・解析 25.6 秒"
- "round 92 と 93 は δ を ker/coker の商基底から作った。round 93 の構成は転置の誤りで作り直しを要した。微分のブロックを読むだけでよかった"
- "連結写像は微分のブロック"
- "位数は拡大の問題ではない"
- "2^17 の第二計算"
relations:
- type: depends_on
  target: K2133
  note: "錐の短完全列と蛇の補題、D が初等アーベル 2 群であることを前提にする"
- type: extends
  target: K2132
  note: "型（Z/4 か (Z/2)^2 か）は拡大類の中に残るが、位数は蛇から出る。両者を分けた"
- type: refutes
  target: K2136
  note: "round 94 の「係数の道は原理的に閉じた」は C_H 自身については正しいが、位数については閉じていない"
artifacts:
- path: research/experiments/w3q-connecting-block-20261211/connecting.py
  role: solver
  note: "analyse() が次数ごとに rank δ_k, t_k, c_k を返す。blocks() が (A,B,E) を切り出す"
- path: research/experiments/w3q-connecting-block-20261211/run.py
  role: verifier
  note: "16 行 108 次数で rank δ_k を round 93 の delta_rank と、c_k を round 89 の 2-part と突き合わせる"
- path: research/experiments/w3q-connecting-block-20261211/output/connecting.json
  role: data
  note: "digest 525832ac。rank 108/108、coker 90/90、等式 78/90。containment 16/16 と block 16/16 は d² = 0 の言い換えで反証不能（round 96 の log がそう記録している）"
---

## 主張

`C_H,k = Z^live ⊕ (Z/2)^dead` で、live-then-dead 基底で `d_k = [[A_k, 0],[B_k, E_k]]` と書く。
右上（dead → live）ブロックは 0 でなければならない（左下は `B_k` で、それこそ δ の中身）：`2e = 0` なる生成元 `e` に対し `2 d(e) = 0` なので
`d(e)` は 2-torsion、`C_(k-1)[2] = 0 ⊕ (Z/2)^dead` に live 成分は無い。したがって
`D_k = 0 ⊕ (Z/2)^dead` は部分複体で `L_k = C_H,k/D_k` は自由、`0 → D → C_H → L → 0` は完全。
蛇の補題の連結写像は、live 輪体 `x` の持ち上げ `(x,0)` が
`d_k(x,0) = (0, B_k x) ∈ D_(k-1)` を満たすことから

    δ_k = H_k(B_k).

証明は一行である。持ち上げに補正が要らないのは右上（dead → live）ブロックが 0 だからで、これは
`coinvariant_complex`（round 87）が非零のとき例外を投げている条件と同じものである。

## 系

短完全列は位数を掛けるので、すべての `k` について

    |tor H_k(C_H)| = |coker δ_(k+1)| · |tor ker δ_k|,
    v_2 |tor H_k| = (Ω_k - r_k) + c_k,
    c_k = dim H_k(D; F_2) - rank δ_(k+1).

上の 2 行目は round 96 で訂正した（K2139）。`t_k` は偶数不変因子の**個数**で `v_2|T_k|` では
なく、`rank δ_k` は自由加群 `Z^(β_k)` の像を含む。指数和 `Ω_k = v_2|tor H_k(L)|` と
捻れの 2-部分での像 `r_k = dim δ_k(T_k^(2))` に置き換えると、全次数で成り立つ命題になる
（検証は round 97 まで 90 次数。残り 18 は round 97 が型ごと直接計算した。K2142）。

`t_k`（式には現れないが、`Ω_k` との差が指数超過 `e_k` を与える）は自由複体 `L` の係数完全列 `dim H_k(L;F_2) = β_k + t_k + t_(k-1)` を `t_(-1)=0`
から上向きに解いて得る。入力は `d` のブロックと mod 2 階数だけで、格子の座標変換は
一切要らない。整数計算は `A_k`（0/1 成分）の核基底のみ。

## 2^17

`H(3,4)/delta/Sylow2` 次数 4 で `β=1, t_4=4, rank δ_4=0, dim H_4(D;F_2)=16, rank δ_5=3`。
ここは 2-part が初等（`live_torsion = [2,2,2,2]`）なので `Ω_4 = t_4 = 4`、よって `c_4=13`、
`v_2 = 4-0+13 = 17`。`rank δ_4 = 0` なので自由部分に当たらず、下限ではなく
等式である。round 93 は自身の連結写像と指数評価から `2^17` を予言した。本項は別の構成
（ブロック行列と mod 2 階数）で同じ数を得る。これが round 93 の求めた第二計算である。

**型（round 97、K2142）**：この次数の捻れは `(Z/2)^15 ⊕ Z/4`、自由階数 1。位数 `2^17` は
本項の式と一致するが、初等アーベル群ではない。`ker δ_4 = (Z/2)^4`（`hit = 0`）と
`coker δ_5 = (Z/2)^13` から読む分解公式は `(Z/2)^17` を予言するので、この次数で
分解は分裂していない。因子数は 17 ではなく 16。

## 限界

型（`Z/4` か `(Z/2)^2` か）は拡大類に残り、本項はそれを決めない。`H_k(C_H)` は
`coker δ_(k+1)` を含むので `2^(c_k)` は 2-part を割る。この向きの下界は 90/90 で成り立つ。

**round 96/97 の訂正（K2139）**：当初ここに「等式 `v_2 = (t_k - rank δ_k) + c_k` は 78/90 で
成立し、外れる 12 次数はいずれも `rank δ_k > t_k` である」と書いたが、二点とも誤りだった。

- 外れる次数は 108 次数中 14（exact な 90 次数では 12）。内訳は 2 種類に分かれる。
  `rank δ_k = t_k` で指数超過 `Ω_k − t_k = 1` のものが 2 次数（`W(3,3)/delta/G` 次数 2 で
  `t=1, rank=1, Ω=2, c=0`、`W(3,3)/delta/Sylow2` 次数 2 で `t=9, rank=9, Ω=10, c=0`）。
  残り 10 次数は `rank δ_k ≠ r_k` の話で、9 次数が `t_k = 0, rank δ_k = 1`、1 次数が
  `W(3,3)/M/Sylow2` 次数 2 の `t=8, rank δ=9, r=8, Ω=8`（自由部分が 1 個効いている）。
  exact な 90 の外にあるのは `H(3,4)/{delta,M}/Sylow2` の次数 3 の 2 次数で、これを足すと
  108 中の 14 になる。`W(3,3)` の delta 側次数 2 は指数超過の側に入るので自由部分の例に
  数えてはいけないし、`H(3,4)/delta/Sylow2` の次数 2・6 は外れではない（round 98 の監査で
  数え直した）。つまり 12 のうち 10 は `t` 対 `Ω` の話ではなく `rank δ` 対 `r` の話で、
  「位数を個数に置き換えたことによる退行」という説明は 2 次数にしか当たらない。
- `max(0, t_k − rank δ_k) + c_k` という実装（round 95 のコード）は 108 次数中 4 次数で
  真値に一致しない（exact な 90 次数では 2）。clamp は `t < rank` の 10 次数でしか発火せず、
  指数超過の 2 次数には効かない。しかも `t − rank ≤ Ω − r` が常に成り立つので、
  clamp 付きの式は元から正しい下界であり、clamp が下界に見えた原因ではない。
- 「自由部分と捻れ部分を分けるには避けた格子座標変換が要る」も誤り。round 93 は
  `hit`（捻れ生成元での rank）、`live_torsion`、`kernel_order` を保存しており、
  `v_2(kernel_order) + coker_dimension` は 90/90 で真値に一致していた。

さらに `H(3,4)/M/Sylow2` 次数 3 は `t=8, Ω=8, rank δ=8, hit=5, c=1` で、自由部分が
`rank δ` に 3 次元寄与するため round 95 の式は 1 を与えるが、round 96 の式は 4 を与える。
この次数は round 89 の exact torsion がない 18 次数の側なので、round 96 の 4 は予測であって
計算ではなかった（round 97 が型ごと直接計算した。K2142）。
