---
id: K2156
title: "2 次捻れの型は拡大類 κ の階数で決まる — Ext¹ は線形写像 κ: ker δ_k → coker δ_(k+1) で、H_k(C_H) の 2-part は (Z/4)^rank κ ⊕ (Z/2)^(dim coker δ_(k+1) − r + dim ker δ_k − r)。108 次数すべてで round 97 の型と一致"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "両端が初等 2 群のとき Ext¹_Z(K, C) = Hom_Z(K, C) = Hom_(F_2)(K, C)。よって拡大類は群ではなく線形写像で、κ(x) = [B_(k+1) x']（A_(k+1) x' = 2x）と書ける。x は位数 2 の ker δ_k の元、z はその持ち上げ"
- "κ は (z, y) の半減を妨げる類：2(z, y) = d_(k+1)(x', 0) − (0, B_(k+1) x') で、死んだ座標の巡回 (0, B_(k+1) x') の類が coker δ_(k+1) に写る。κ = 0 なら両端が F_2 加群なので中央も初等"
- "型の公式：tor_2 H_k(C_H) ≅ (Z/4)^r ⊕ (Z/2)^((dim coker δ_(k+1) − r) + (dim ker δ_k − r))、r = rank κ。位数 2 因子の個数が dim coker + dim ker − r になるので、r が 0 でなければ型は初等でない"
- "108 次数で κ が決まり、round 97 の精密な型（別のエンジン、剰余加群の Smith）と 108/108 一致。κ ≠ 0 は 3 次数だけ：W(3,3) の両側 Sylow2 次数 3 が rank κ = 2、H(3,4)/delta/Sylow2 次数 4 が rank κ = 1。Z/4 の個数は 2, 2, 1 で rank κ と一致"
- "round 94 は分割判定を大きな複体で切断解いて決めた（2 行が予算超過）。κ は A_(k+1) の Smith 1 回と死んだ座標の mod 2 線形代数だけで決まる。最大の 2^17 もこれで判定できた"
- "仮説は自動ではない：ker δ_k が位数 4 の生成元を持つ次数では型は κ と無関係に非初等で、その次数は beyond として判定を拒否する。今回の 108 次数では beyond は 0 件"
relations:
- type: depends_on
  target: K2139
  note: "位数の式。本項は位数ではなく型を与える"
- type: depends_on
  target: K2138
  note: "δ_k が微分の非対角ブロックであること、B が鎖写像であることを使う"
- type: extends
  target: K2142
  note: "round 97 が型を計算した。本項は型を 3 つの階数から与え、拡大類を同定する"
- type: extends
  target: K2136
  note: "位数 4 は拡大が作る、という round 94 の主張の定量的な形"
artifacts:
- path: research/experiments/w3q-extension-class-20261211/klass.py
  role: solver
  note: "extension_class() が κ を、rref/kernel_basis/quotient_basis/coordinates が F_2 線形代数を担う。型の公式は本文"
- path: research/experiments/w3q-extension-class-20261211/test_klass.py
  role: verifier
  note: "統制 8 件。非分裂の錐（B_2 = 1 で H_1 = Z/4、κ = 1）と分裂の錐（B_2 = 0 で (Z/2)^2、κ = 0）を手計算と round 89 の剰余エンジンの両方で確認。beyond の拒否と F_2 の核・商・座標"
- path: research/experiments/w3q-extension-class-20261211/run.py
  role: verifier
  note: "16 行 108 次数。分割ゲート 108/108（round 97 の型）、過剰ゲート 108/108（κ ≠ 0 の次数は必ず 4 以上の因子を持つ）"
- path: research/experiments/w3q-extension-class-20261211/output/extension.json
  role: data
  note: "全 108 次数の κ の階数、dim ker、dim coker、κ の行、round 97 の型"
- path: research/experiments/w3q-extension-class-20261211/ambiguity.py
  role: verifier
  note: "round 97 の「mod 2 で区別できない 3 次数」の訂正。不変因子鎖を数え上げると 4 次数（K2142 を訂正）"
- path: research/experiments/w3q-extension-class-20261211/regress96.py
  role: verifier
  note: "round 96 の generator 向きの修正が公開済みの数値を動かさないことの確認"
---

## 主張

1. **拡大類は線形写像**。蛇の列 `0 → coker δ_(k+1) → H_k(C_H) → ker δ_k → 0` の両端は
   初等 2 群（round 94）なので `Ext¹_Z(K, C) = Hom_Z(K, C) = Hom_(F_2)(K, C)`。類は群の元では
   なく `κ: ker δ_k → coker δ_(k+1)` という線形写像である。
2. **公式**。`x ∈ ker δ_k` を位数 2、`z` をその `L_k` の巡回持ち上げ、`A_(k+1) x' = 2z` とする。
   `κ(x) = [B_(k+1) x']`。`(z, y)` が `C_H` の巡回になるのは `E_k y = B_k z` のときで、
   `2(z, y) = d_(k+1)(x', 0) − (0, B_(k+1) x')`。死んだ座標の巡回 `(0, B_(k+1) x')` の類が
   `coker δ_(k+1)` に落ちる。よって `κ(x)` は「半減の障害」である。
3. **型**。`r = rank κ` とすると
   `tor_2 H_k(C_H) ≅ (Z/4)^r ⊕ (Z/2)^((dim coker δ_(k+1) − r) + (dim ker δ_k − r))`。
   `κ(x) ≠ 0` の基底元の持ち上げは位数 4、`ker κ` と `coker` の残りは位数 2 で、これで
   2 群の型が尽きる。とくに **初等 ⟺ r = 0**、位数 4 の因子の個数は `r`。
4. **108/108**。κ は 16 行 108 次数すべてで決まり（`beyond` 0 件）、round 97 が
   別のエンジン（剰余加群の Smith）で出した型と 108/108 一致した。`κ ≠ 0` は 3 次数：
   `W(3,3)/delta/Sylow2` 次数 3（`r = 2`）、`W(3,3)/M/Sylow2` 次数 3（`r = 2`）、
   `H(3,4)/delta/Sylow2` 次数 4（`r = 1`）。`Z/4` の個数 2, 2, 1 は `r` と一致する。
5. **費用**。round 94 は分割を大きな複体で切断解いて決め、2 行が予算超過だった。κ は
   `A_(k+1)` の Smith 1 回（最大でも数百幅）と死んだ座標の mod 2 線形代数だけを要する。
   番組最大の `2^17` もこれで判定できる。

## 型の公式の検算

`dim ker δ_k` は **`ker δ_k` の 2 捻れ部分群の次元**であって、位数 2 の生成元の個数ではない。
`δ_k` は `2 H_k(L)` を殺す（`H_(k-1)(D)` が指数 2 だから）ので、位数 4 以上の生成元が
`δ_k` で非零に写っても、その 2 倍（位数 2）は核に入る。2 一次の巡回加群はどちら向きでも
ちょうど 1 次元寄与し、位数 4 以上の加群が**核に入る**ときだけ `Z/4` が生じて `beyond` になる。

最初の実装は位数 2 の生成元だけを数えていたため、`W(3,3)/delta/G` 次数 2（`H_2(L) = Z/12`）で
`dim ker δ_2 = 0` と誤り、公式が `Z/2` を落とした。108 次数中 5 次数がこれで外れ、
公式のゲートが実装の欠陥を見つけた。修正後は `ker δ_k[2]` を基底ごとに数える。

`extension.json` の `(kappa_rank, kernel_dim, coker_dim)` から公式で型を作り、round 97 の
`two_part`（精密な型）と全 108 次数で比べる。`dim coker` は 2 捻れが `ker δ_k` に無い次数でも
0 でないので、`klass.extension_class` は早期 return の前に必ず `coker_dim` を埋める（最初の
実装はここも飛ばしていた）。

| 行 | 次数 | `r` | `dim ker` | `dim coker` | 公式 | round 97 |
|---|---|---|---|---|---|---|
| `W(3,3)/delta/Sylow2` | 3 | 2 | 3 | 2 | `(Z/4)^2 ⊕ Z/2` | `[2,4,4]` |
| `W(3,3)/M/Sylow2` | 3 | 2 | 3 | 2 | `(Z/4)^2 ⊕ Z/2` | `[2,4,4]` |
| `H(3,4)/delta/Sylow2` | 4 | 1 | 4 | 13 | `Z/4 ⊕ (Z/2)^15` | `[2×15, 4]` |

位数も合う：`(Z/4)^2 ⊕ Z/2` は `2^5`、round 96 の `Ω − r + c = 3 + 2` と一致。
`Z/4 ⊕ (Z/2)^15` は `2^17`、`4 + 13` と一致。

## 統制

- **非分裂の錐**：`L` を `Z --0--> Z --2--> Z`（次数 2,1,0）、`D` を次数 1 の `Z/2`、
  `B_2 = 1` とすると `H_1(L) = Z/2`、`ker δ_1 = Z/2`、`coker δ_2 = Z/2`、
  `C_H,1 = (Z ⊕ Z/2)/<(2,1)> = Z/4`。`κ = 1`。手計算と round 89 の剰余エンジンの両方で一致。
- **分裂の錐**：同じで `B_2 = 0`。`C_H,1 = (Z/2)^2`、`κ = 0`。位数はどちらも 4 なので、
  位数では区別できず κ だけが区別する。
- **beyond の拒否**：`H_1(L) = Z/4` の模型では型は κ と無関係に非初等で、判定を拒否する。
- F_2 の核・商・座標の 3 件を手計算と照合。

## 限界

- `ker δ_k` が位数 4 の生成元を持つ次数は `beyond` として判定しない。今回の 108 次数では
  0 件だったが、定理ではない。その場合も型は `(Z/4)^r` の形から外れ得る。
- 奇数部分には何も言わない。`Z/9` は `H_k(L)` に既にある（round 97、K2142）。
- κ は `Ext¹` の類を**計算**する。類がどの幾何から来るかは言わない。
