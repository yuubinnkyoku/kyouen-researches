---
id: K2462
title: "余不変複体の torsion 指数は |H|·(係数格子の余不変の指数) を割る — 置換格子が projective なので超 homology スペクトル列で『複体の質問』が『格子1個の質問』に落ちる。|H| それ自体は未証明で、norm 複体が境界を達成する"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "if C is a complex of (untwisted) permutation lattices with torsion-free homology, then exp(tor H_k(C_H)) divides |H| * exp(tor((H_k(C))_H))"
- "permutation lattices are direct summands of free ZH-modules, so the corpus's complexes carry a hyperhomology spectral sequence E^2_{p,q} = H_p(H; H_q(C)) => H_{p+q}(C_H)"
- "every row p >= 1 of that spectral sequence is |H|-torsion and the p = 0 row is (H_q(C))_H, so the exponent of coinvariant torsion is controlled by the coefficient lattice alone"
- "the norm complex C = (ZH --N--> ZH) has torsion-free homology and C_H = (Z --|H|--> Z), so |H| is attained inside the hypothesis and cannot be lowered"
- "the containment |H|*H_k(C_H) <= im(H_k(C) -> H_k(C_H)) is true but bounds nothing: the image can be Z/p (norm complex over C_3)"
- 複体の指数問題は格子の指数問題に還元される
- norm 複体が指数 |H| を達成する
- 像が自由という推論は偽
relations:
- type: related
  target: K2112
  note: "同項の定理 B は不変側の support（|G|-primary）を局所化で出した。本項は同じ事実を余不変側のスペクトル列の p >= 1 行として説明し、support より強い指数の形へ落とす"
- type: related
  target: K2420
  note: "round 101 の局所化定理は |H| の外で両側が一致することを言う。本項は |H| の内側で、余不変側の torsion の指数が係数格子の余不変だけで決まることを言う。rank の主張は繰り返さない"
- type: related
  target: K2421
  note: "12行76次数の Sylow3/5 表。本項の gate D はその 32行と K2115 の 32行を再検査し、違反0を得た。数値は書き換えない"
- type: related
  target: K2461
  note: "同項の4行の指数予想は、本項の系の格子補題が解ければ exact になる。本項は予想を証明していないので、K2461 の status と数値は動かさない"
- type: related
  target: K2460
  note: "round 102 の撤回と同じ形の誤り（自由群の像を自由と見なす）を本項も一度踏み、最小証人で棄却した。同じ教訓を2度記録しないための参照"
- type: related
  target: K2126
  note: "8 複体が torsion-free であることの出所。本項の gate D はその事実を仮定として使う"
artifacts:
- role: verifier
  path: research/experiments/w3q-coinvariant-exponent-bound-20261216/bound.py
  note: "type_of（Smith 形式から rank と不変因子）、gate A/B/C/D/E、control。digest 16b8b210、failures 0"
- role: source
  path: research/experiments/w3q-coinvariant-exponent-bound-20261216/groups.py
  note: "置換生成元からの有限群、正則表現のブロック、自由複体と余不変複体、d^2 = 0 の検査"
- role: verifier
  path: research/experiments/w3q-coinvariant-exponent-bound-20261216/test_bound.py
  note: "17 テスト。Q8 の指数4（位数8）、Smith 形式と対角成分の取り違えの回帰、driver と同じ control を読むこと、公開表の再検査"
---

# K2462 余不変 torsion の指数の還元

## 何を言うか

`H` を有限群、`C` を `ZH`-加群の複体で

- 各次数で有限生成、
- 各次数の加群が**置換格子**（`H` のある集合への作用による `Z[X_k]`、符号なし）、
- `H_k(C)` が各次数で torsion-free、

とする。このとき各 `k` について

```
exp( tor H_k(C_H) )   は   |H| · exp( tor (H_k(C))_H )   を割る。
```

ここで `C_H = C ⊗_{ZH} Z`、`M_H = M/IM`（`I` は augmentation ideal）。

**系.** `(H_k(C))_H` が torsion-free なら `exp(tor H_k(C_H))` は `|H|` を割る。

## 証明

`Z[H/H_σ]` は `ZH` の直和因子だから射影的である。よって各次数が射影的な複体 `C` に対し
`C_H = C ⊗_{ZH} Z` は `H` の（複体を係数とする）超 homology を計算し、スペクトル列

```
E^2_{p,q} = H_p(H ; H_q(C))   =>   H_{p+q}(C_H)
```

がある。`p >= 1` の行は `|H|`-torsion である：任意の `ZH`-加群 `M` と `p >= 1` に対し
`|H| · H_p(H; M) = 0`（移送）。`p = 0` の行は

```
E^2_{0,q} = H_0(H ; H_q(C)) = (H_q(C))_H .
```

abutment `H_n(C_H)` は有限 filtration をもち、その各段の商は `E^∞_{p,q}` である。
`p >= 1` の段はすべて `|H|`-torsion（torsion 加群の部分商だから）、`p = 0` の段は
`(H_q(C))_H` の部分商だから、その torsion の指数は `exp(tor (H_q(C))_H)` を割る。
有限 filtration の torsion 指数は各段の指数の積を割るので、主張を得る。∎

証明で使うのは「置換格子が射影的」の1点だけで、複体の幾何（胞体の貼り合わせ）は入らない。
そこがこの還元の内容である：**複体の指数問題は格子1個の指数問題に落ちる。**

## 鋭さ（境界は仮定の内側で達成される）

`N = Σ_{g∈H} g` とし、norm 複体 `C = (ZH --N--> ZH)` を取る。`H_0(C) = ZH/N·ZH` は
階数 `|H| − 1` の自由加群で `H_1(C) = ker N` も自由（10 群で計算、`bound.py` gate C）。
`H_0(C)` への作用は自明だから `(H_0(C))_H = H_0(C)` は torsion-free で、系の仮定が満たされる。
一方

```
C_H = ( Z --|H|--> Z ),     H_0(C_H) = Z/|H| .
```

つまり **`|H|` は系の仮定を満たしたまま達成される**。`Q8`（位数8、指数4）でも達成されるので、
この界を群の指数 `exp(H)` に置き換えることはできない。

## 証明していないこと（格子補題）

> `M` を有限生成 torsion-free な `ZH`-格子とするとき `exp(tor M_H)` は `|H|` を割るか。

これが成り立てば系から全複体の指数が `|H|` を割る。本項はこれを証明していない。
`bound.py` gate A は自由格子（`H_k(C)` が自由な場合）で 1011 行の torsion-free 行の
全因子が `|H|` を割ることを、gate D は公開 64 行で同じことを見るが、どちらも証明ではない。
`K2461` の4行の指数は**予想のまま**で、status も数値も動かさない。

## 一度踏んだ誤り（記録）

最初の「証明」は次の2段だった：

1. `|H| · H_k(C_H) ⊆ im( H_k(C) → H_k(C_H) )`。
2. その像は自由アーベル群の商だから torsion-free。

1 は正しい（`N − |H| ∈ I` と `N·I = 0` から、巡回元 `c` に対し `|H|[c] = [Nc]`）。
2 が偽である。`Z` の商は `Z/2` になりうる。最小証人は norm 複体 over `C_3` で、
`H_0(C) = Z^2`、`H_0(C_H) = Z/3`、像は `Z/3`（torsion）。したがって 1 は何も縛らない。
round 102 の撤回（`K2460`）と同じ形の誤りで、同じ「自由に見える対象への包含は界ではない」を
2 度記録しないためにここへ残す。

## 適用範囲の境界

- **符号つき作用には適用しない。** 符号つき置換加群は射影的でないことがある。最小例は
  `Z[C_2]` の符号加群 `Z_ε`：`ZH → Z_ε` の分裂は `(t+1)x = 0` から `x = a(1−t)`、
  像は `2a` で奇数を出せず、`Z_ε` は `ZH` の直和因子でない。`K2112` の固定部分複体は
  この側なので、本項の還元はそこには及ばない。
- **8 複体は符号なしで torsion-free**（`K2126`）なので、公開行には適用できる。
- 有限生成でない複体、下有界でない複体は除く。

## 検証

`bound.py`（digest `16b8b210`、failures 0）:

| gate | 内容 | 結果 |
|---|---|---|
| A | census の torsion-free 行で余不変の全因子が `|H|` を割る | 違反 0（torsion-free 行 1011） |
| B | 全行で因子が `|H|·exp(tor H_k(C))` を割る | 違反 0 |
| C | 10 群の norm 複体が自由な `H_*(C)` と指数 `|H|` をもつ | 10/10 |
| D | 公開 32 行（不変）と 32 行（余不変）で全因子が `|H|` を割る | 違反 0 |
| E | round 102 の control `[[N,0],[1,N]]` over `C_3` が `Z/9` を出す | 発火 |

gate D で `|H|` を達成する行は不変側 6 行・余不変側 2 行で、すべて `|H| = 5` の
`Sylow5`。公開されている `Z/9` は `|Sylow3| = 81` の行にあり、界の内側（9 倍の余裕）。
