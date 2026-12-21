---
id: K2461
title: "Sylow5 の予算外4行（W(3,3) と H(3,4) の Δ/M）を普遍係数で完成: t_k = dim H_k(C_H;F_q) − rank_k − t_{k−1}。torsion は (Z/5)^t（t は exact、指数は予想）— H(3,4)/M は次数1に Z/5、H(3,4)/Δ は次数1,3、W(3,3) の2行は次数1に Z/5 と次数3に (Z/5)^2"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the four Sylow5 coinvariant rows left out of budget by round 101 (W(3,3) and H(3,4), delta and M) are determined by universal coefficients: the number of p-power invariant factors in degree k is t_k = dim H_k(C_P;F_p) - rank_k - t_(k-1)"
- "because q = 101 divides no group order in the roster, dim H_*(C_P;F_101) is the free rank, so the ranks of rows whose Smith form is out of budget are still known"
- "the census is valid only on rows with no dead orbit: a dead orbit gives C_H,k a Z/2 summand and universal coefficients needs degreewise free groups; the 16 non-free rows disagree with their exact types on 55 of 540 degrees"
- "predicted types: H(3,4)/M/Sylow5 has Z/5 in degree 1; H(3,4)/delta/Sylow5 has Z/5 in degrees 1 and 3; W(3,3)/M/Sylow5 and W(3,3)/delta/Sylow5 have Z/5 in degree 1 and (Z/5)^2 in degree 3"
- "conjecture: for a cyclic group of prime order the torsion of the coinvariant complex is elementary, so the four completed types are exact; 1770 torsion-free equivariant complexes gave no p^2 factor while the detector fires on constructed witnesses"
- Sylow5 の4行を普遍係数で完成
- 予算外の行も階数と torsion の個数は決まる
- 指数だけが予想
relations:
- type: related
  target: K2460
  note: "K2460 は余不変複体が torsion を持ちうることを2人の証人で示す（2項分解は撤回済み）。本項はその存在に依拠せず、普遍係数（自由複体に対する標準的な等式）だけで個数を出す。指数の細部が本項の予想の側"
- type: depends_on
  target: K2421
  note: "rank H_*(C^H) = rank H_*(C_H)（定理）を、余不変側の rank の代わりに使う。本項の negatives ゲートはこの定理の独立な検査になっている（階数が1でもずれると負の個数が出る）"
- type: related
  target: K2115
  note: "round 86 の不変側の行が rank の供給元。数値は書き換えない"
- type: related
  target: K2462
  note: "round 103 の還元。複体の指数は係数格子の余不変の指数で決まる。本項の4行の指数予想は格子補題に帰着するが、補題は未証明なので本項の status は動かさない"
- type: related
  target: K2463
  note: "round 103 の測定。本項の根拠だった 4328 件の探索に d^2 検査が無かったことと、10群2435複体・公開64行で反例0であることを記録する"
- type: related
  target: K2420
  note: "round 99 が2つの表を突き合わせた。本項は余不変側に新しい12行ではなく、予算外だった4行の型を与える"
artifacts:
- role: source
  path: research/experiments/w3q-prime-order-coinvariants-20261216/census.py
  note: "counts_from_betti, type_counts, betti_from_type"
- role: data
  path: research/experiments/w3q-prime-order-coinvariants-20261216/output/census.json
  note: "32行すべての mod 2/3/5/7/101 次元と復元した個数、4行の完成形。digest bacbed60"
- role: verifier
  path: research/experiments/w3q-prime-order-coinvariants-20261216/run.py
  note: "inside 76/76, uct 76/76, outside 304/304, rank101 216/216, negatives 0, 対照 42/76 が不一致"
- role: verifier
  path: research/experiments/w3q-prime-order-coinvariants-20261216/exponent.py
  note: "p^2 探索 4328試行（torsion-free 1770）で 0 件、検出器は対照で発火"
---

# K2461 Sylow5 の予算外4行の完成

## 何をしたか

round 101 は `Sylow5`（位数 5）の余不変行のうち12行76次数を exact に計算し、
`W(3,3)` と `H(3,4)` の `delta`/`M` の4行は「widest 2768 / 6844 で窓 Smith が届かない」
として型を `None` のまま残した。本項はその4行を、Smith 形を取らずに決める。

`P` は位数 5 の巡回群なので、`H_k(C_P)` の torsion の素数は 5 のみ（K2421 の系）。
`C_P` は自由アーベル群の複体なので、普遍係数から

```
dim H_k(C_P ; F_q) = rank_k + t_k + t_(k−1),   t_(−1) = 0
```

で `t_k`（次数 `k` の 5-冪不変因子の個数）が再帰的に出る。`rank_k` は round 86 の
**不変側**の階数（K2421 の定理で余不変側と一致）。`dim H_k(;F_q)` は round 101 が
すでに全行で保存している（`mod5`）。さらに `q = 101` はどの群位数も割らないので
`dim H_k(;F_101)` がそのまま自由階数になる — 予算外の行でも階数は既知だった。

## 結果

| board | side | ranks | 5-torsion |
|---|---|---|---|
| `H(3,4)` | `M` | `[1,0,0,360,0,0,0,0,0]` | 次数1 に `Z/5` |
| `H(3,4)` | `delta` | `[1,0,0,0,79,4,1,0,0]` | 次数1・3 に `Z/5` |
| `W(3,3)` | `M` | `[1,0,1,0,1,0,1]` | 次数1 に `Z/5`、次数3 に `(Z/5)^2` |
| `W(3,3)` | `delta` | `[1,0,0,17,1,0,1]` | 次数1 に `Z/5`、次数3 に `(Z/5)^2` |

4行すべてで次数1に `Z/5` が出る。`H(3,4)/M` 以外は次数3にも出る。

## ゲート

| gate | 内容 | 結果 |
|---|---|---|
| inside | `q | |H|` で復元した個数が exact 型の個数と一致 | 76/76（うち28次数は期待値が非零。12行のうち4行は寄与0） |
| uct | exact 型から `dim H_*(;F_q)` を再計算して一致 | 76/76 |
| outside | `q ∤ |H|` で個数がすべて 0 | 304/304 |
| rank101 | `dim H_*(;F_101)` が round 86 の階数と一致 | 216/216 |
| negatives | 復元した個数が負にならない | 0 |
| 対照 | 階数を一律 +1 して同じ検査をすると 42/76 次数で不一致 | 検出力あり |
| 適用範囲 | 自由行のみ有効 | 自由16行 0 違反、非自由16行は 540 次数中 55 不一致 |

## 適用範囲（重要）

`C_H,k` に `Z/2` 直和因子が入る行（dead orbit を持つ行）では普遍係数が使えない。
「次数ごとに自由」が必要で、実際に非自由16行では exact 型と 55/540 で食い違う。
これは欠陥ではなく**境界**で、round 101 が chain-rank ゲートを自由行に限ったのと
同じ種類の制限。本項の4行はいずれも dead orbit 0 で条件を満たす。

## 予想（指数）

個数は exact だが指数は普遍係数では見えない（`Z/5` と `Z/25` は同じ `t_k`）。
本項の4行は `(Z/5)^t` と書いた。根拠:

- 保存済みの exact な `Sylow5` 余不変行4行の5-因子は4個で、すべて `5` そのもの。不変側の8行を加えても全因子が `5`（`Z/25` は一度も出ていない）。
- `|P|` が素数でない行では `Z/4`（`Sylow2`）と `Z/9`（`Sylow3`）が実在する。
- `Z[x]/(x^p−1)` 上の等変複体 4328 例（整係数ホモロジーが torsion-free なもの 1770 例）
  で `p^2` は 0 件。検出器は生きている（全体で3回発火、構成した証人
  `[[N,0],[1,N]]` の余不変 cokernel は `Z/9`）。
  ただし round 103 の監査で、この探索は `d² = 0` を検査しておらず、3項形状の描画の大半は
  複体ではなかったことが分かった（`K2463`）。件数は根拠にならないので、上の2点
  （保存済み行の因子がすべて `5`、`Z/4`・`Z/9` が素数位数でない行に実在）を主たる根拠とし、
  4328 の件数は補助に格下げする。
- round 103 は格子側だけを片づけた：有限生成 torsion-free な `ZH`-格子 `M` に対し
  `exp(tor M_H) | |H|` が3行で証明できる（`K2462` 定理 A、`N` が `IM` を消すことから）。
  ただし本項の `C_H` は格子の余不変ではなく複体の余不変で、格子補題から直接は出ない
  （round 103 が試みた『複体→格子』の還元は偽だった：置換格子は射影的でない）。
  本項の4行の指数は**引き続き予想**。10群2435複体と公開64行では反例0（`K2463`）。

したがって4行の型は予想を条件に exact。予想が崩れると個数だけが残る。
本項の status は `computed` のままで、指数は予想の側にある（round 103 は status を動かさない）。

## 開いていること

- 指数を直接決めるには `Z/25` 係数のホモロジー次元（`F_5` の消去ではなく `Z/25` 上の
  消去）が必要。
- `Sylow3` の `Z/9` は位数 81（素数位数でない）ので本項の支持 `{p}` の議論の外側。
