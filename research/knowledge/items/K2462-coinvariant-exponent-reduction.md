---
id: K2462
title: "格子の余不変 torsion の指数は |H| を割る（N が IM を消すことからの3行証明、I/I² = G^ab で鋭い）。複体への還元は偽だった: 置換格子は射影的でなく、C2 の1点複体が反例。条件つき（不変側も torsion-free）の複体定理だけが残る"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "for a finitely generated torsion-free ZH-lattice M, exp(tor M_H) divides |H|: N = sum_g g kills IM, so N induces M_H -> M^H, and a finite-order class has Nm = 0, whence |H|m = Nm + sum_g (m - gm) lies in IM"
- "sharp: M = I = ker(aug) gives M_H = I/I^2 = H_1(H;Z) = H^ab, so a cyclic group attains |H|"
- "the reduction of a complex to one lattice is FALSE: a transitive permutation lattice Z[H/K] has Q-rank [H:K] while a projective ZH-lattice has Q-rank a multiple of |H|, so the corpus's chain groups are not projective"
- "counterexample to the reduction: H = C2 with C = (Z in degree 0, trivial action) has torsion-free homology and C_H = Z, but H_1(C2;Z) = Z/2, so H_*(C_H) is not the hyperhomology of H"
- "conditional complex theorem: if H_*(C) and H_*(C^H) are both torsion-free then exp(tor H_k(C_H)) divides |H|, via the chain map C_H -> C^H given by multiplication by N"
- "the norm complex attains |H| but its H_0 carries a nontrivial action with (H_0 C)_H = Z/|H|, so it does not witness sharpness of any bound involving that factor"
- 格子の余不変の指数は |H| を割る
- 複体への還元は偽
- 置換格子は射影的でない
- norm 複体は鋭さの証人ではない
relations:
- type: related
  target: K2461
  note: "同項の4行の指数予想は、本項の条件つき複体定理では解けない（8複体の不変側は torsion を持つ）。予想と status は動かさない"
- type: related
  target: K2112
  note: "同項の定理 B（不変側の support が |G|-primary）と本項の格子補題は別の対象。本項の条件つき定理は不変側の torsion-free 性を仮定に使う"
- type: related
  target: K2421
  note: "余不変側 32 行の出所。本項は数値を書き換えない"
- type: related
  target: K2463
  note: "本項の測定。10群2435複体と公開64行で |H| 指数界の違反0。ただし本項の還元が偽なので、その測定は複体側の予想の証拠であって証明ではない"
- type: related
  target: K2460
  note: "round 102 の撤回。本項も同じ型の誤り（射影性の確認を飛ばす）を一度公開しかけ、独立レビューで棄却した"
artifacts:
- role: verifier
  path: research/experiments/w3q-coinvariant-exponent-bound-20261216/bound.py
  note: "type_of、gate A-E、control。digest 16b8b210、failures 0"
- role: source
  path: research/experiments/w3q-coinvariant-exponent-bound-20261216/groups.py
  note: "有限群、正則表現のブロック、自由複体と余不変複体、d^2 = 0 の検査"
- role: verifier
  path: research/experiments/w3q-coinvariant-exponent-bound-20261216/test_bound.py
  note: "17 テスト。Q8 の指数4、Smith 形式と対角成分の取り違えの回帰、公開表の再検査"
---

# K2462 格子の指数と、複体への還元の撤回

## 定理 A（格子、証明済み）

`M` を有限生成 torsion-free な `ZH`-格子（`H` 有限群）とする。`I = ker(aug)`、
`M_H = M/IM` とすると

```
exp( tor M_H )   は   |H|   を割る。
```

**証明.** `N = Σ_{g∈H} g` は `N(gm) = (Ng)m = Nm` だから `IM` を消す。よって
`N̄: M_H → M^H`、`[m] ↦ Nm` が well-defined。`x = [m]` を位数 `n` の torsion 元とすると
`nm ∈ IM` だから `n N̄(x) = N(nm) = 0`。`M^H ⊆ M` は torsion-free なので `Nm = 0`。
そこで

```
|H| m  =  Nm + Σ_{g∈H} (m − gm)  =  0 + (IM の元) .
```

したがって `|H| x = 0`。∎

3行で、複体もスペクトル列も要らない。**指数の源は `N` が `IM` を消すことだけ。**

**鋭さ.** `M = I` とすると `M_H = I/I² = H_1(H;Z) = H^ab`。巡回群 `C_n` では `Z/n` なので
指数 `n = |H|` が達成される。

**系（条件つき複体定理）.** `C` を `ZH`-加群の複体で、`H_*(C)` と `H_*(C^H)` がともに
torsion-free とする。このとき `exp(tor H_k(C_H))` は `|H|` を割る。

証明は上の写像を鎖に持ち上げるだけ：`N̄: C_H → C^H`（`[c] ↦ Nc`）は鎖写像（`N` は
`IC` を各次数で消す）。`x = [c]` が位数 `n` なら `n N̄_*(x) = 0`、`H_k(C^H)` が
torsion-free なので `N̄_*(x) = 0`、つまり `Nc = d(y)`（`y ∈ C^H_{k+1}`）。よって

```
|H| c = Nc + Σ_g (c − gc) = d(y) + (IC の元)
```

で `|H|x = 0`。∎

## 撤回：複体への還元は偽

最初に公開した主張は強かった：

> `C` の各次数が置換格子なら射影的なので `C_H` は超 homology を計算し、
> `E²_{p,q} = H_p(H; H_q(C)) ⇒ H_{p+q}(C_H)` から
> `exp(tor H_k(C_H)) | |H|·exp(tor (H_k(C))_H)`。

**射影性の段が偽。** 射影的 `ZH`-格子 `P` は `QH^m` の直和因子だから
`dim_Q(P ⊗ Q)` は `|H|` の倍数。ところが推移的置換格子 `Z[H/K]` の `Q` 次元は `[H:K]` で、
`K ≠ 1` なら倍数でない。最小例は `H = C_2` の自明加群 `Z`：`ZH → Z` の分裂は
`(t+1)x = 0` から `x = a(1−t)`、`aug(x) = 2a` で奇数を出せず、存在しない。

**したがってスペクトル列は使えない。** 反例：`H = C_2`、`C` を 0 次に `Z`（自明作用）
だけ置いた複体とすると、`C` は各次数で置換格子、`H_*(C) = Z` で torsion-free、
`C_H = Z`。もし `C_H` が超 homology を計算するなら `H_1(C_2;Z) = 0` が必要だが、
実際は `Z/2`。つまり `H_*(C_H)` は超 homology ではない。

さらに、仮に射影的だったとしても議論は回らない：`C` が各次数自由なら
`C = ZH ⊗ C_H` で、スペクトル列の abutment は `H_*(C_H)` 自身になり循環する。
 filtration の段の数え方も `|H|` ではなく `|H|^n` を与える（次数 `n` の段は `n+1` 個）。

**残るもの**：定理 A（格子）と系（条件つき複体）。**失うもの**：複体一般の指数界。
corpus の 8 複体は符号なしでも置換格子（`K2126`）で射影的でないから、定理 A も系も
そのままでは適用できない（系は不変側の torsion-free 性を要求し、`K2115` は Sylow-2 の
8 行すべてが 0 次に torsion を持つと記録している）。**corpus の指数界は未証明のまま。**

## 鋭さについての訂正

norm 複体 `C = (ZH --N--> ZH)` は `H_*(C)` が自由で `C_H = (Z --|H|--> Z)`、
`H_0(C_H) = Z/|H|` だから「`|H|` を達成する」と書いた。前半は正しいが、
`H_0(C)` への作用は自明でなく、右完全性から `(H_0 C)_H = H_0(C_H) = Z/|H|`。
つまりこの例では係数側の因子が `|H|` 自身なので、`|H|·(係数因子)` 型の界の鋭さは
何も示さない（`|H|²` の界に対して左辺 `|H|`）。**定理 A の鋭さは `I/I² = G^ab` で示す。**

## 検証

`bound.py`（digest `16b8b210`、failures 0）は本項の定理を直接は試していない。
試しているのは複体側の予想（`K2463`）と、公開表の整除（`K2463` gate D）。

- 定理 A は証明なので計算を要しないが、`I/I² = G^ab` の `Z/n`（`C_n`）は
  `K2463` の census とは独立な既知事実。
- 系の仮定が corpus で満たされないことは `K2115` の 8 行（Sylow-2 の 0 次 torsion）で確認できる。

## 独立レビューで見つかった3点（記録）

1. 置換格子 ⇒ 射影的 は偽（`Q` 次元が `|H|` の倍数にならない）。反例は上記。
2. `|H|·exp(tor (H_k C)_H)` の導出は段の数え方が誤り（`|H|^n` になる）。
3. norm 複体の `H_0` は自明作用でないので鋭さの証人にならない。

3点とも自分で再計算して確認した上で本項を書き換えた。公開した `status: proved` の
「還元」は撤回し、定理 A と系に置き換える。
