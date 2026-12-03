---
id: K1605
title: "W(3,q) の m-ovoid は field reduction では作れない（W(3,7) は 8-ovoid のみ）— A7/A6 の tight set が 3-ovoid に強制する交点数 45/105/15/90"
kind: proposition
status: proved
topics: [geometry, maximum-safe, provenance]
aliases:
- field reduction cannot produce 3-ovoids of W(3,7)
- tight set intersection numbers force 45/105/15/90
- 1-tight sets of W(3,q) are exactly the lines
relations:
- type: extends
  target: K1519
  note: m-ovoid の構成側の全射程（何が作れて何が作れないか）
- type: related
  target: K1520
  note: tight set のレバーが空虚であることの正確な理由（1-tight = 直線）
- type: related
  target: K1474
  note: 3-ovoid 探索の枝刈り条件
- type: related
  target: K1516
  note: 数え上げ・線形の盲目性
artifacts:
- path: research/experiments/w37-k53-20261202/independent_lit_bklp/FINDINGS.md
  role: data
  note: BKLP JCTA 114 (2007) と BLP Combinatorica 29 (2009) の原文（field reduction の表、A7/A6 の軌道、Thm 4.3/4.10、Q9.1）
scope: 有限極空間の m-ovoid の構成法（m-system、hyperplane section、field reduction、hemisystem）と、W(3,q) の tight set の構造。特に W(3,7) の A7/A6 から来る tight set と 3-ovoid の強制的な交点数。
evidence: field reduction（BKLP JCTA 114 (2007) §5.3 の表の原文 "W(2r−1, q^e) → W(2er−1, q)  m-ovoid  →  m(q^e−1)/(q−1)-ovoid"）を W(3,7) に適用すると 2er−1 = 3 から er = 2、したがって (e,r) = (2,1) のみで倍率は (7²−1)/(7−1) = 8。H(2r,q^{2e}) → W(2e(r+1)−1,q) でも e(r+1) = 2 で倍率 8。よって **field reduction は W(3,7) の 8-ovoid しか作れず、3-ovoid は作れない**。hyperplane section（補集合が ovoid）は W(3,q) に外部点が無いため使えない。m-system も rank 2 では自明。したがって BKLP の構成法は全て W(3,7) の 3-ovoid を作らない。非存在側も空虚：Thm 13 の下界は r=2, q=7 で 0.94、Thm 14 は r>2、Thm 15 は 2 < i < √q で q=7 では空。**tight set の訂正**：「W(3,q) に 1-tight set は無い」は誤りで、1-tight set はちょうど直線（BKLP §3、Drudge Thm 9.1、BLP 2009 §1）。したがって i=1 の交わり定理 |S∩T| = mi は定義そのもの。A7 の W(3,7) への作用は 2 軌道（15-tight と 35-tight）、A6 は 4 軌道（40, 120, 120, 120 で 40 が 5-tight、120 の 1 つが 15-tight、残り 2 つの和が 30 直線の partial spread の被覆）。よって 3-ovoid O は |O∩T| = 15（40 点軌道）、45（120 点軌道）、90（240 点の partial spread）、105（280 点軌道）を強制される（BLP Thm 4.3 "O and T intersect in mi points"）。また BLP Thm 4.10 は「全ての i-tight set との交わりが mi なら m-ovoid」という認定条件を与える。q=7 では m=3 と m=5 だけが未決で、5 = 8−3 なので相補（片方が決まれば他方も決まる）。3-ovoid は 2-ovoid も 1-ovoid も含めない（差が 1-ovoid になるため）ので既約。
---

# m-ovoid の構成側の全射程と、tight set が強制する交点数

## 1. field reduction は W(3,7) の 3-ovoid を作らない（証明）

BKLP JCTA 114 (2007) §5.3 の表（原文）:

```
W(2r−1, q^e)  →  W(2er−1, q)      m-ovoid  →  m(q^e−1)/(q−1)-ovoid
```

`W(3,7)` では `2er−1 = 3` から `er = 2`、したがって `(e,r) = (2,1)`（倍率 8）と
自明な `(1,2)`（倍率 1、恒等写像）で、非自明なのは前者だけで倍率は

```
(7²−1)/(7−1) = 8 .
```

`H(2r, q^{2e}) → W(2e(r+1)−1, q)` でも `e(r+1) = 2` で倍率 8。
**field reduction が作るのは 8-ovoid だけ**（= 全点集合、自明）。

- hyperplane section（補集合が ovoid）は `W(3,q)` に**外部点が無い**（q 奇数では `PG(3,q)` の
  全点が等方）ため使えない。
- m-system は rank 2 では自明。
- 非存在側も空虚: Thm 13 の下界は `r=2, q=7` で `0.94`、Thm 14 は `r>2`、
  Thm 15 は `2 < i < √q` で `q=7` では空。

**したがって BKLP の構成法・非存在定理はどれも `W(3,7)` の 3-ovoid に触れない。**

**追記（K1524)**: この tight set の交点数 `|O∩T| = 3i` は線形系 `(A+8)x = 24·1` の**帰結**で
あることが証明された（`T` の行を足すと `i|x| + 14Σ_{P∈T}x_P = 192i`、`|x| = 150` から
`Σ_{P∈T}x_P = 3i`）。よって LP/perp 定式化が保つ候補を枝刈りできない — **探索のフィルタとしては
使えない**（盲目性の証明が付いた）。

## 2. tight set の訂正（重要）

**「`W(3,q)` に 1-tight set は無い」は誤り。1-tight set はちょうど直線**（BKLP §3、
Drudge Thm 9.1、BLP 2009 §1）。したがって `i = 1` の交わり定理 `|S∩T| = mi` は
`|S ∩ line| = m` という定義そのもので、空虚なのは「1-tight が無いから」ではなく
「`i=1` が自明だから」である。

サイズ: `m`-ovoid は `m(q²+1)` 点、`i`-tight set は `i(q+1)` 点。

## 3. A7/A6 が強制する交点数（探索の強い枝刈り）

`W(3,7)` の tight set（BLP §7.1 の原文）:

| 群 | 軌道 | サイズ | tight index `i` |
|---|---|---|---|
| A7 | 2 軌道 | 120 / 280 | `i = 15 / 35`（サイズは `8i`） |
| A6 | 4 軌道 | 40 / 120 / 120 / 120 | `i = 5 / 15 / 15 / 15`（120+120 の和 = 30 直線の partial spread の被覆、`i = 30`） |

（監査の指摘: `15/35` は tight の**指数** `i` でありサイズではない。サイズは `i(q+1) = 8i`。
強制される交点数 `45/105` は正しい。また A7/A6 の軌道は文献（BLP §7.1）からの引用で、
本 repo では再構成していない。）

`O` を 3-ovoid とすると BLP Thm 4.3（"`O` and `T` intersect in `mi` points"）から

```
|O ∩ T| = 15（40 点）, 45（120 点）, 90（240 点 = partial spread）, 105（280 点）
```

が**強制される**。これは探索の枝刈り・検証条件としてそのまま使える（証明ではない）。

## 4. 認定条件（BLP Thm 4.10）

「`S` の全ての `i`-tight set `T` について `|B' ∩ T| = mi` なら `B'` は `m`-ovoid」。
`B'` のサイズが `m(st+1)` であることも要る。これは「探索で見つけた候補の認定」に使える。

## 5. q=7 の残りは 1 個の yes/no

`m`-ovoid のサイズは `50m`、全体は 8-ovoid、奇数 q に 1-ovoid は無いので
`m = 1,7` は不可能、`m = 0,2,4,6,8` は存在（2-ovoid 分割と `(q+1)/2 = 4`）。
**未決は `m = 3` と `m = 5` だけで、`5 = 8−3` なので相補**（片方が決まれば他方も決まる）。

さらに 3-ovoid は 2-ovoid も 1-ovoid も含めない（差が 1-ovoid になってしまう）ので**既約**。

## 6. 文献の負の結果

- Thas, arXiv:2606.13836 (2026) は「generalized ovoid」= `PG(4n−1,q)` の `(n−1)`-空間の族
  （pseudo-ovoid / egg）についてで、`W(3,q)` の m-ovoid（点集合）とは別物。**無関係**。
- Q9.1 は JCTA 論文ではなく Combinatorica 版（BLP 2009）§9 にあり、原文を確認済み。

## 7. 双対の向きの精密化（重要、2026-12-02 の追試）

Plücker 埋め込みで明示的に検証した（`independent_cover3/verify_cover.py`）:
直線 `U = span(u,v)` を `[u∧v]` に写すと Klein 関係 `x01x23 − x02x13 + x03x12 = 0` と
`H: x02 + x13 = 0` を満たす `Q(4,7) = Q⁺(5,7) ∩ H` の点になり、点 `P` は「`P` を通る 8 本の直線」
が作る `Q(4,7)` の直線 `l_P` に対応する。入射は保たれ（`P ∈ U ⟺ Plücker 点が l_P 上`）、
spread は `Q(4,7)` の ovoid に写る。

```
3-cover of W(3,7)  =  3-ovoid of Q(4,7)     （BLP が構成するもの）
3-ovoid of W(3,7)  =  3-cover of Q(4,7)     （別の空間）
```

**したがって 3-cover の存在は `W(3,7)` の 3-ovoid に何の影響も与えない**（向きを混同しないこと）。

BLP 2009 Example 5 の原文（著者 PDF から）: 部分群の位数は **96**（64 ではない）、
点軌道は `{2, 6, 8, 24⁴, 48⁶}`、直線軌道は `{16, 48, 48, 96, 96, 96}`、
3-ovoid は点軌道 `6, 24, 24, 48, 48` の合併。

追試で分かった negative: (a) 見つけた spread の補集合には点分割が存在しない（完全な exact-cover
探索で木を閉じた、94,269 ノード）ので「3 つの互いに素な spread の合併」路線は死んでいる。
(b) BLP の位数 96 の群は Levi 因子の中には無く、放物型 `Stab(⟨p0⟩)` の unipotent radical（位数 343）の
**補群**である（`|P| = 691,488 = 343 · 2016`）。これが難しさの構造的な理由。
(c) 3-cover は構成できなかった（MILP 240 秒で実行可能解なし、タブー探索の最良コスト 24）。
次の具体的な手は「位数 96 の群を unipotent radical の補群として構成し、直線軌道
`{16,48,48,96,96,96}` のクラスで `6,24,24,48,48` の合併を取る」こと。
