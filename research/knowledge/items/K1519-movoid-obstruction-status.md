---
id: K1519
title: "m-ovoid の障害は「奇数 m」ではない — 奇数 m は (q+1)/2 で実在し、W(3,q) には rank 2 の非存在定理が一つも無い"
kind: proposition
status: computed
topics: [geometry, maximum-safe, provenance]
aliases:
- odd m is not the obstruction for m-ovoids
- (q+1)/2-ovoids exist for all odd q
- no rank-2 non-existence theorem for m-ovoids of W(3,q)
- Segre 1965 as the model for a W(3,q) constraint
relations:
- type: related
  target: K1516
  note: 数え上げ・線形では解けないことの証明。本項目は代数的障害の探索状況をまとめる
- type: related
  target: K1515
  note: m-ovoid の状況表（m=3,5 が未決）
- type: related
  target: K1597
  note: 3-ovoid 探索。q=5 の 605,800,000 個は「へミシステムの個数」として位置づけ直す
- type: related
  target: K1599
  note: W(3,5) の m-ovoid 完全国勢（3-ovoid の個数はここ）
artifacts:
- path: research/experiments/w37-k53-20261202/independent_lit_tight/lit_notes_algebraic_parity.md
  role: data
  note: BLP/CCEM/Thas/De Beule–Mannaert–Smaldore/Gavrilyuk–Metsch–Pavese/Segre の原文引用と帰結
- path: research/experiments/w37-k53-20261202/independent_lit_m3/NOTES.md
  role: data
  note: BLP Q9.1 の原文（OA 版から）と Q(4,q) との混同の罠
- path: research/experiments/w37-k53-20261202/independent_theory4/spectrum_report.json
  role: verifier
  note: ker(A) = −(q+1) 固有空間であること（q=3,5,7）と mod p の階数
scope: W(3,q)（q 奇数）の m-ovoid の存在条件についての文献状況と、考えられる代数的障害の所在。q=3,5,7 の具体値と、H(3,q²)・Q⁻(5,q) での先行する障害定理との比較。
evidence: 文献の原文確認（OA 版・出版社版）：(1) BLP 2009 の abstract は「q 奇数の W(3,q) で全ての偶数 m の m-ovoid を構成し、(q+1)/2-ovoid も構成する」。よって (q+1)/2 が奇数になる q ≡ 1 (mod 4) では奇数 m の m-ovoid が存在する（q=5→m=3、q=9→m=5、q=13→m=7）。「奇数 m が障害」という言い方は誤り。(2) Cossidente–Culbert–Ebert–Marino FFA 14 (2008) は「odd q の W_3(q) が指数的に多くの (q+1)/2-ovoid を持つ」ことを示す。したがって q=5 の 3-ovoid（本 repo の 605,800,000 個）は存在自体が既知で、我々が主張できるのは個数・完全分類のみ。(3) 一貫する予想の形は「m-ovoid が存在するのは m が偶数、または m = (q+1)/2、または（q 偶数の）m=1 の場合に限る」。q=7 では (q+1)/2 = 4 なので m=3 はこの形に入らず、非存在が予想される（BLP Q9.1 は「q>5 の奇素数冪で 3-ovoid は存在するか」）。(4) Thas 1981（Geom. Dedicata 10, 135–143）が W(2n+1,q) の 1-ovoid を n=1 かつ q 偶数のときに限ることを示す。m>1 への拡張を試みた文献は見つからない。(5) m-ovoid と i-tight set の交わりは mi 点（BLP Combinatorica 29 (2009) Theorem 4.3。JCTA 114 (2007) は同内容の再掲）。i-tight の i は直線パラメータではなく垂直パラメータである：|T| = i(q+1)、x ∈ T なら |T ∩ x^⊥| = q + i、x ∉ T なら |T ∩ x^⊥| = i（x^⊥ は x 自身を含む）。直線は 1-tight（|T| = q+1、x ∈ L で |L ∩ x^⊥| = q+1、x ∉ L で 1）、全点集合 Ω は (q²+1)-tight（|Ω| = i(q+1) = 50·8 = 400、x^⊥ との交わりは 57 = q + 50）。したがって Ω に対する恒等式は |S ∩ Ω| = m(q²+1) = 150 すなわちサイズそのものであり、m について線形な恒等式なので K1516 の ghost で満たされ、障害にならない。(6) rank 2 の非存在定理は存在しない：De Beule–Mannaert–Smaldore EJC 2024 Thm 1.1 は r ≥ 3 を仮定し Remark 1.3 で W(3,q) を退化場合として除外、Bamberg–Bishnoi–Ihringer–Ravi 2024 の Cor 1.2 は W(3,7) で m < 0.126 となり空虚、Bamberg–Lansdown の Krein パラメータ消失は位数 (s,s²) を要し W(3,q) の (q,q) は対象外。よって W(3,q) の m-ovoid について published な非存在定理は Thas の m=1 以外に一つも無い。(7) 先行する rank 2 の算術的障害：H(3,q²) では Segre 1965 が q 奇数で m = (q+1)/2 を強制（unital を使う）、Q⁻(5,q) では Gavrilyuk–Metsch–Pavese 2021 が m についての modular equality を与える。W(3,q) についてはその種の等式は記録がない。W(3,7) の接続行列の rank は mod p（p ≤ 71）でも 225 のままで、mod p の障害も無い（spectrum_report.json）。
---

# 障害は「奇数 m」ではない

## 1. 奇数 m は実在する

- **BLP 2009 の abstract（原文）**: q 奇数の `W(3,q)` で全ての偶数 `m` の m-ovoid を構成し、
  **`(q+1)/2`-ovoid も構成する**。
- `(q+1)/2` が奇数になるのは `q ≡ 1 (mod 4)` のとき。したがって

| q | (q+1)/2 | 奇数 m の m-ovoid |
|---:|---:|---|
| 5 | 3 | **存在**（本 repo の 605,800,000 個） |
| 9 | 5 | 存在（BLP / CCEM） |
| 13 | 7 | 存在（BLP / CCEM） |

**「奇数 m が障害」という言い方は誤り。** 我々の q=5 の 3-ovoid（605,800,000 個）も
存在自体は Cossidente–Culbert–Ebert–Marino (FFA 14 (2008)) が「指数的に多く存在」として既知で、
我々が主張できるのは**個数・完全分類**だけである。

## 2. 一貫する予想の形

```
m-ovoid of W(3,q) が存在するのは
   m が偶数、または m = (q+1)/2、または（q 偶数の）m = 1 の場合に限る
```

- `q=7` では `(q+1)/2 = 4`（偶数）なので `m=3` はこの形に入らず、非存在が予想される
  （BLP の Question 9.1「q>5 の奇素数冪で 3-ovoid は存在するか」）。
- `q=5` は `m=3 = (q+1)/2` なので存在してよい ✓。`q=9` は `m=5 = (q+1)/2` ✓、`m=3` は ✗ の予想。
- この形は「**3-ovoid が存在するのは q=5 だけ**」という状況証拠とも整合する。

## 3. rank 2 の非存在定理は一つも無い

| 文献 | 何を排除するか | W(3,q) への適用 |
|---|---|---|
| Thas 1981 | `m=1`（ovoid）は `n=1` かつ `q` 偶数のみ | ✓ 効く（これだけ） |
| De Beule–Mannaert–Smaldore EJC 2024 | `m` の下界 | ✗ `r ≥ 3` を仮定（Remark 1.3 で W(3,q) を除外） |
| Bamberg–Bishnoi–Ihringer–Ravi 2024 | p-rank/Ramsey | ✗ W(3,7) で `m < 0.126` となり空虚 |
| Bamberg–Lansdown（Krein パラメータ） | 位数 `(s,s²)` | ✗ W(3,q) は `(q,q)` |

**W(3,q) の m-ovoid について published な非存在定理は Thas の `m=1` 以外に存在しない。**

## スコープの警告（2026-12-02 の文献調査で判明、重要）

**`Q(4,7)` には 3-ovoid が存在する**（BLP 2009, Example 5 の原文:
"For q = 7, let Q^- be a 3-dimensional elliptic quadric embedded in Q(4,7) ...
The union of a particular choice of orbits on points of this subgroup of lengths 6, 24, 24, 48, 48
is a 3-ovoid of Q(4,7)."）。BLP の Table 1 は q=7 で Known m = {1,3,4,5,7}, Unknown {2,6}。

`W(3,q)` の m-ovoid は `Q(4,q)` の m-cover と双対なので、
**`W(3,7)` には published な 3-cover（150 本の直線が各点とちょうど 3 回交わる）が存在する**。
したがって主張は必ず「`W(3,7)` の**点集合**としての 3-ovoid」に限定すること。
「order 7 の GQ に 3-object が無い」「GQ(7,7) に 3-ovoid が無い」という言い方は**偽**で、
双対を混同した誤りとして即座に指摘される。

- `W(3,5)` の 3-ovoid 8192 個（`2^13`、polarity-paired spreads から）は CCEM 2008 が既に報告している。
  我々の 605,800,000 は「その族を含む完全列挙」として提示する（初構成ではない）。
- BLP の Q9.1（"Is there a 3-ovoid of W(3,q) for q an odd prime power greater than 5?"）と
  「larger characteristic では存在しない」という予想を、我々が答えようとしている問題として引用する。
- 未読の重要文献: Bamberg–Kelly–Law–Penttila, JCTA 114 (2007) 1293–1314（tight sets と m-ovoids、
  field reduction 構成）。CCEM 2008 と Kelly DCC 43 (2007) は abstract までしか読めていない。

## 4. 代数的障害の先行例（rank 2）

- **`H(3,q²)`（Segre 1965）**: q 奇数で `m = (q+1)/2` を強制（unital を使う）。
  **これが我々の目標の雛形**: 同じ結論（`m = (q+1)/2` しか許さない）が `W(3,q)` で出れば
  「`W(3,7)` の 3-ovoid は存在しない」が証明でき、同時に q=5 で 3 が許される理由も説明できる。
- **`Q⁻(5,q)`（Gavrilyuk–Metsch–Pavese 2021）**: `m` についての modular equality（固有値重複度の
  整数性から来る）で多くの `m` を排除。**`W(3,q)` 版は記録がない** — 最も見込みのある未開拓の枠。
- **tight set との交わり**（BLP JCTA 2007: m-ovoid と i-tight set は `mi` 点で交わる）は
  `m` について線形な恒等式なので、K1516 の ghost が満たしてしまう。障害にならない。

## 5. 我々の側の障害（再掲）

- K1516: 数え上げ・LP・階数・スペクトルは原理的に不可（ghost が全条件を満たし、m=0 は偶奇依存）。
- `W(3,7)` の接続行列の rank は mod `p`（`p ≤ 71`）でも 225 のままなので **mod p の障害も無い**
  （`spectrum_report.json`）。`ker A` はちょうど `−(q+1)` 固有空間（q=3,5,7 で確認）。

## 6. 結論

証明に必要なのは「**整数性から来る算術的等式**」または「**Segre 型の構造的強制**」であって、
数え上げでも線形代数でもない。`W(3,q)` にはその種の結果が一つも無く、
Segre の `H(3,q²)` の議論の symplectic analogue は**閉じた**（K1603）: 奇数標数では交代形式に
二次形式の精密化が存在せず、`q` 奇数では `PG(3,q)` の全点が等方なので外部点の層も無い。
代わりに K1603 の極性対の恒等式 `|S∩L| + |S∩L^⊥| = 2m` と算術的盲目性（定理 B）が得られた。
残るのは「非等方直線上の `n_j` の分布の形」か「`S` 自身に付随するパリティ構造」で、
後者は環境の二次形式ではあり得ないことが示されている。
