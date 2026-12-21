---
id: K1820
title: "W(3,q) の 2 つの spread はちょうど 1 本または q+1 本を共有する（交差数は 2 種類だけ）: q=2,3,5,7 の全ペア完全計算で交差数のヒストグラムが 1 と q+1 に集中し、各 spread が 1 本だけ共有する相手は (q−1)(q²+1) 個。spread の個数は q²(q²−1)/2 で q=7 の 1176 を含む。機構は Q(4,q) の ovoid = 楕円超平面断面（q=3 で 36/121、q=5 で 300/781 を全数確認）であり、2 断面の交わりは接平面なら 1 点・円錐曲線なら q+1 点になる。「互いに素な 2 本は無い」自体は先行（q=3,5 は K1716 の全数、q=7 は K1717 が BGS を引用）で、本項の増分は交差数の値・個数公式・機構だけ"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "any two spreads of W(3,q) share exactly 1 or q+1 lines"
- "the spread intersection spectrum of W(3,q) has two values only"
- "W(3,q) has q^2(q^2-1)/2 spreads"
- "each spread has (q-1)(q^2+1) partners meeting it in exactly one line and (q^2(q-1)^2-2q)/2 meeting it in q+1 lines"
- "ovoids of Q(4,q) are exactly the elliptic hyperplane sections for q = 3, 5"
- "the hyperplane sections of Q(4,q) split as q^2(q^2-1)/2 elliptic, q^2(q^2+1)/2 hyperbolic and (q+1)(q^2+1) cones"
- "W(3,2) has 6 spreads and every pair meets in exactly one line"
relations:
- type: depends_on
  target: K1716
  note: "**先行**。K1716 (7) は q=3,5 で spread を全数列挙し「どの 2 つも互いに素でない（disjoint pair は 0 組）」を既に記録している。本項はその 0 を「交差数が 1 か q+1 の 2 値しかない」に精密化し、個数を出し、機構を与える。K1716 は交差数の値も個数公式も記録していない。また q=3 の直線側 census 36/324/36 も K1716 のもので、本項は独立実装で再現しただけ。"
- type: depends_on
  target: K1717
  note: "q=7 で「互いに素な 2 本も取れない」は K1717 が Ball–Govaerts–Storme を引用して述べている。本項はその引用を **1176 個の spread・690900 ペアの全数検査で検証**した（引用の独立確認であって新しい定理ではない）。K1717 の明示 2-cover は H が非二部なので 2 本の spread に分解せず、この非存在と矛盾しない。"
- type: related
  target: K1663
  note: "BGS (Des. Codes Cryptogr. 38 (2006) 131–145) の「Q(4,p) の点を ovoid に分割できない」を記録している。本項は分割 (q+1 個) より弱い 2 個の場合も不可能であることを q=7 で全数確認し、さらに 2 個なら交差数がちょうど 1 か q+1 になることを示す。"
- type: related
  target: K1692
  note: "W(3,q) と Q(4,q) の双対辞書（m-cover ↔ m-ovoid）を m=3 の実物で両方向検証した項目。本項は同じ辞書を m=1 で使い、spread の個数と Q 側 ovoid の個数が q=2,3,5 で一致することを独立模型で確認した。"
- type: related
  target: K1821
  note: "本項の「交差数は 1 か q+1」から直ちに従う構造: 「ちょうど 1 本共有する」を隣接とすると spread 全体が強正則グラフ SRG(q²(q²−1)/2, (q−1)(q²+1), (q−1)(q+2), 2q(q−1)) になる（q=3,5,7 で全数検証）。本項は交差数の分布までで、グラフの構造は K1821 が持つ。"
- type: related
  target: K1513
  note: "q=7 の spread の個数 1176 を独立に記録している。本項の完全列挙も 1176 を返し、これが本項の列挙器の較正になっている。"
artifacts:
- path: research/experiments/w37-2covers-20261209/w37geo.py
  role: source
  note: "W(3,q) の自己完結模型。点 = PG(3,q) の全点（W(3,q) では全点が等方）、直線 = 全等方 2 空間。点と直線の個数 (q+1)(q²+1)、各点の次数 q+1、各直線のサイズ q+1 を assert。"
- path: research/experiments/w37-2covers-20261209/cover_search.py
  role: solver
  note: "多重度つき完全 DFS。残需要 0 で禁止・残需要 = 候補数で強制、候補数の最小な点で include/exclude 分枝（重複なし）。ノード上限つきで、打ち切りは capped として報告する。"
- path: research/experiments/w37-2covers-20261209/q4geo.py
  role: source
  note: "Q(4,q)（x0x1+x2x3+x4²）の模型と汎用 exact-cover 数え上げ。分枝は「最初の未被覆要素を含む未使用ブロック全部」で完全。"
- path: research/experiments/w37-2covers-20261209/spread_census.py
  role: verifier
  note: "spread の完全列挙と全ペアの交差数ヒストグラム。q=7 で 690900 ペアを検査。"
- path: research/experiments/w37-2covers-20261209/tabu_covers.py
  role: solver
  note: "k-cover の tabu 探索。解の発見は証明、失敗は証拠にすぎない。q=3,m=2 の対照では解を発見し全点で検証した。"
- path: research/experiments/w37-2covers-20261209/run_all.py
  role: solver
  note: "記録した全出力を決定的に再生成する。2 回実行して sha256 が一致。"
- path: research/experiments/w37-2covers-20261209/output/spreads_q7.json
  role: data
  note: "q=7 の完全 census: num_spreads 1176、num_points/num_lines 400、pairs 690900、disjoint_pairs 0、intersection_sizes [1,8]、histogram {1:176400, 8:514500}、partners_per_spread {1:300, 8:875}。"
- path: research/experiments/w37-2covers-20261209/output/spreads_q5.json
  role: data
  note: "q=5: 300 spread、44850 ペア、disjoint 0、値を [1,6]、histogram {1:15600, 6:29250}、相手 {1:104, 6:195}。"
- path: research/experiments/w37-2covers-20261209/output/spreads_q3.json
  role: data
  note: "q=3: 36 spread、630 ペア、disjoint 0、値を [1,4]、histogram {1:360, 4:270}、相手 {1:20, 4:15}。"
- path: research/experiments/w37-2covers-20261209/output/spreads_q2.json
  role: data
  note: "q=2: 6 spread、15 ペア、全ペアがちょうど 1 本を共有（q+1=3 の値は現れない）、disjoint 0。"
- path: research/experiments/w37-2covers-20261209/output/sections_q3.json
  role: data
  note: "q=3 の超平面断面の全数: 121 超平面 = 楕円 36（10 点 0 直線）+ 錐 40（13 点 4 直線）+ 双曲 45（16 点 8 直線）。楕円断面 36 が ovoid 36 と一致。"
- path: research/experiments/w37-2covers-20261209/output/sections_q5.json
  role: data
  note: "q=5: 781 超平面 = 楕円 300（26 点 0 直線）+ 錐 156（31 点 6 直線）+ 双曲 325（36 点 12 直線）。楕円断面 300 が ovoid 300 と一致。"
- path: research/experiments/w37-2covers-20261209/output/q4ovoids_q5.json
  role: data
  note: "Q(4,5) の ovoid を独立模型で全数: 300（W(3,5) の spread 300 と一致）。q=3 は 36、q=2 は 6。"
scope: "q ≤ 7 の素数 q（模型が素体限定）。交差数の 2 値性と個数公式は q=2,3,5,7 の完全計算。q=3,5 の「ovoid = 楕円断面」は全数確認。一般の奇数 q の主張は楕円断面の特徴づけに依存し、本項は証明しない。**ただし素数 q については Ball–Govaerts–Storme (Des. Codes Cryptogr. 38 (2006) 131–145, Cor. 1)「q が素数なら Q(4,q) の ovoid はすべて楕円二次曲面」が使えるので、2 値性と『互いに素な 2 本の spread は無い』は全ての奇素数 q に拡張できる（下の「楕円断面の特徴づけの射程」を参照）。奇数非素数 q ではこの特徴づけは偽（Kantor, Tits, Thas–Payne, Penttila–Williams の非古典的 ovoid）なので、そちらは未解決のまま。** Q9.1（W(3,7) の点側 m=3）については何も主張しない。"
---

## 主張

**(1) 交差数は 2 値だけ（完全計算）.** `W(3,q)` の spread を完全列挙し全ペアの交差数を数えた。

| q | spread 数 | `q²(q²−1)/2` | 交差数の値 | ヒストグラム | 互いに素 | 1 本だけ共有する相手（各 spread） |
|---|---|---|---|---|---|---|
| 2 | 6 | 6 | {1} | 1: 15 | 0 | 5 |
| 3 | 36 | 36 | {1,4} | 1: 360, 4: 270 | 0 | 20 |
| 5 | 300 | 300 | {1,6} | 1: 15600, 6: 29250 | 0 | 104 |
| 7 | 1176 | 1176 | {1,8} | 1: 176400, 8: 514500 | 0 | 300 |

`q=7` は 690900 ペア。`(q=2 の 15, q=3 の 630, q=5 の 44850, q=7 の 690900)` はすべて全数。
交差数の値はつねに `1` か `q+1` で、中間値は現れない。1 本だけ共有する相手の個数は
`(q−1)(q²+1)`（5, 20, 104, 300）で 4 点すべて一致する。`q+1` 本共有する相手の個数も
`(q²(q−1)²−2q)/2`（0, 15, 195, 875）で 4 点すべて一致し、両者の和は
`(q−1)(q²+1) + (q²(q−1)²−2q)/2 = q²(q²−1)/2 − 1`（= 相手の総数）になる。
`q=2` では `q+1` の値が現れない（公式も 0 を与える）。

**(2) spread の個数.** `q²(q²−1)/2` が q=2,3,5,7 で一致（6, 36, 300, 1176）。
`q=7` の 1176 は K1513 の独立記録と一致する。

**(3) 機構（Q(4,q) 側）.** 双対 `W(3,q)^D = Q(4,q)` で spread ↔ ovoid なので、ovoid を数えた。
`Q(4,q)` の超平面断面を全数分類すると

| q | 超平面 | 楕円 `(q²+1, 0)` | 錐（接超平面） | 双曲 | ovoid 数 |
|---|---|---|---|---|---|
| 3 | 121 | **36** | 40 | 45 | 36 |
| 5 | 781 | **300** | 156 | 325 | 300 |

となり、**ovoid の集合は楕円断面の集合と完全に一致する**（q=3,5 で集合として一致）。
個数の恒等式 `q²(q²−1)/2 + q²(q²+1)/2 + (q+1)(q²+1) = (q⁵−1)/(q−1)` も成立する。
2 つの楕円断面は `Q ∩ (H₁∩H₂)`（平面断面）で交わるので、交差数は
接平面なら 1 点、円錐曲線なら `q+1` 点に限られる。直線を含む平面は起きない
（楕円 3 次元quadric は直線を持たないため）。これが (1) の 2 値性の理由である。

**(4) q=2 は退化.** `W(3,2) ≅ Q(4,2)`（doily、自己双対）では 6 spread・15 ペアすべてが
ちょうど 1 本を共有し、`q+1=3` の値は現れない。自己双対なので ovoid 側も 6 で一致する。

## 先行（新規性の所在）

| 事実 | 先行 | 本項の増分 |
|---|---|---|
| 互いに素な 2 本の spread は無い（q=3,5） | **K1716 (7)** の全数 | 独立実装で再現しただけ |
| 互いに素な 2 本の spread は無い（q=7） | **K1717** が Ball–Govaerts–Storme を引用 | 1176 spread・690900 ペアの全数で引用を検証 |
| q=3 の直線側 census `36/324/36` | **K1716** | 独立実装で再現しただけ |
| 2-cover of W(3,7) が存在（= Q(4,7) の 2-ovoid） | **K1717** の明示構成 | 本項は何も足さない |
| 双対辞書 m-cover ↔ m-ovoid | **K1692**（m=3 で両方向検証） | m=1 で個数の一致を確認 |
| **交差数が 1 か q+1 の 2 値だけ** | なし | 本項 |
| **spread 数の公式 `q²(q²−1)/2`** | 個別値 1176 のみ K1513 | 本項（4 点） |
| **ovoid = 楕円超平面断面の全数一致と、それが 2 値性を与えること** | なし | 本項（q=3,5） |

## 方法と検証

- `W(3,q)` の模型は点 = `PG(3,q)` の全点、直線 = 全等方 2 空間（`W(3,q)` では全点が等方なので点集合は
  `PG(3,q)` 全体）。個数 `(q+1)(q²+1)`、次数 `q+1` を assert。
- spread の列挙は多重度つき完全 DFS（残需要 0 で禁止、残需要 = 候補数で強制、候補数最小の点で
  include/exclude 分枝）。`q=7` で 78486 ノード。
- `Q(4,q)` 側は別模型（`x0x1+x2x3+x4²`）・別アルゴリズム（汎用 exact-cover 数え上げ）で ovoid を数え、
  `W` 側の spread 数と一致することを確認した（6/36/300）。
- 較正: (a) `q=7` の 1176 が K1513 と一致、(b) doily で ovoid 6・spread 6 が総当たり
  （15 点の全 `C(15,5)=3003`）と一致、(c) `q=3` の直線側 census が K1716 と一致、
  (d) 楕円断面の個数が ovoid の個数と一致。
- 出力は `run_all.py` の 2 回実行で sha256 が一致（byte 安定）。

## 失敗と限界

- HiGHS の MILP は `k=1` を 7.2 秒で解くが `k=3` は 153 秒でタイムリミット（判定なし）。
  `k=2` の判定には使えない。
- tabu 探索は `q=5, k=2` で最良残差 26（0 にならず）。**解なしの証拠ではない。**
- 汎用 exact-cover の実装で「最初の未被覆要素で分枝」と「辞書順 `start` 下限」を併用するバグを
  自己検出した（doily の ovoid を 2 と数え、総当たりの 6 と食い違った）。修正後は 6。
  `cover_search.py` の include/exclude 分枝はこのバグを持たない。
- 模型は素体限定なので `q=4, 8, 9` は未計算。一般の奇数 q の 2 値性は「ovoid がすべて楕円断面」に
  依存し、本項は q=3,5 でその一致を確認しただけで証明はしない。
- 「ovoid = 楕円超平面断面」の帰属と射程: 素数 q での分類は **Ball–Govaerts–Storme, Des. Codes
  Cryptogr. 38 (2006) 131–145, Cor. 1**（`q ∈ {2,3,5,7}` はそれ以前から知られていた。同 Remark 2(1)）。
  個数 `q²(q²−1)/2` は**楕円断面の個数**であって ovoid の個数の一般公式ではない。非素数 q では分類は
  偽で、非古典的 ovoid が存在する（Kantor: 全ての奇数非素数 q、Tits: q 偶数かつ平方でない、
  Thas–Payne: `q = 3^h ≥ 27`、Penttila–Williams: `q = 3^5`。同 Remark 2(2)）。本項の q=3,5 の全数一致は
  この分類の q=3,5 での確認であり、機構（2 つの楕円断面は 1 点または `q+1` 点で交わる）による 2 値性の
  説明は**素数 q にのみ**及ぶ。
- Q9.1（`W(3,7)` の点側 m=3）には触れない。`m=2` の直線側も K1717 で決着済みなので本項の対象外。
