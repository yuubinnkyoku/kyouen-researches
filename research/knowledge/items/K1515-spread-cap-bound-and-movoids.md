---
id: K1515
title: "spread キャップ境界（k_L ≤ K − q²、E ∈ [24,48]）と W(3,7) の m-ovoid 状況（m=3,5 だけが未決、Q9.1 は未解決）"
kind: proposition
status: proved
topics: [geometry, maximum-safe, search-methods]
aliases:
- spread cap bound
- E is between 24 and 48 for a 53-point blocking set of W(3,7)
- m-ovoid status of W(3,7)
- BLP Question 9.1 is open
relations:
- type: extends
  target: K1514
  note: E の下限 17 を blocking から 24 に改善し、上限もキャップ補正で与える
- type: related
  target: K1513
  note: W(3,7) の τ と K(1) の現状
- type: related
  target: K1597
  note: W(3,7) の 3-ovoid 探索。今回は spread CSP と ILP で独立に追試
- type: related
  target: K1599
  note: W(3,5) の m-ovoid 完全国勢（605,800,000 個の 3-ovoid）
artifacts:
- path: research/experiments/w37-k53-20261202/independent_theory2/PROOF2.md
  role: proof
  note: spread キャップ境界・profile 剛性・第 1 モーメントのトートロジー性・閉じない路線の整理
- path: research/experiments/w37-k53-20261202/independent_theory2/verify2.json
  role: verifier
  note: q=3,5,7 での検証（spread の一様性、境界の sharp 性）
- path: research/experiments/w37-k53-20261202/independent_m3/SUMMARY.md
  role: data
  note: W(3,7) の m=3 の spread CSP（711 万ムーブで未発見、最良 F=14）、LP ギャップ 0 の証明
- path: research/experiments/w37-k53-20261202/independent_lit_m3/NOTES.md
  role: data
  note: BLP Q9.1 の原文、引用の訂正（1–17 ページ）、Q(4,7) との混同の罠
- path: research/experiments/w37-k53-20261202/independent_census55/SUMMARY.md
  role: data
  note: 二重鉛筆型 55 点集合の全数 1,274,000 個（3 型、重複度 1 と 8）と SHA-256
- path: research/experiments/w37-k53-20261202/independent_k1_clique/SUMMARY.md
  role: data
  note: K(1) の最大クリーク分枝限定、252 点への新しい対称簡約（α(H) = max(6, 2 + α(H''))）、1.9×10⁹ ノード
- path: research/experiments/w37-k53-20261202/two_double_planes_q7.json
  role: data
  note: 二重平面 2 つの合併でも最小 55（q=5 は 29）
scope: W(3,q)（q ≥ 2、検証は q=3,5,7）の点集合 C（K 点）に対する直線交差の上限と、その系としての共線対数 E の範囲。および W(3,7) の m-ovoid（各直線とちょうど m 点で交わる集合）の存在状況と、m=3 の探索結果。
evidence: 定理（spread キャップ境界、全 q）：直線 L を通る spread（q²+1 本の互いに交わらない直線で全点を分割）を取ると Σ_{M∈S}(|C∩M| − 1) = K − (q²+1) で各項非負なので |C∩L| ≤ K − q²。系として (i) ブロッキング集合では各直線高々 K − q² 点、(ii) q=7, K=53 では各直線 4 点以下で j_L = k_L − 1 ∈ {0,1,2,3}、(iii) 24 = X ≤ E ≤ (c+1)X/2 = 48（c = K − q² − 1 = 3）、(iv) 2 点以上を持つ直線は高々 24 本（376 本はちょうど 1 点）。既知の最適値 11 / 29 / 55 はいずれも上限を達成（最大 k_L = 2 / 4 / 6 = K − q²）。さらに profile 剛性：任意の spread に対し {k_L − 1} は c の分割で、q=7 K=53 では各 spread が (4), (3,2), (2,2,2) のいずれか。第 1 モーメントの spread 二重数え上げはトートロジー（blocking でない集合でも成り立つ）なので、spread の線形結合では何も矛盾しない。m-ovoid：q=7 では m = 0,1,2,4,6,7,8 が確定（奇数 m は m=1 が無い古典的事実、偶数は BLT 系 5.2、m=7 は 50 点 ovoid の補集合 350 点）、未決は m=3 と m=5 のみで補集合で同値。BLP 2009 の Question 9.1「q>5 の奇素数冪で 3-ovoid は存在するか」は 2026 年時点で未解決で、同論文は存在しないことを予想している。spread CSP（50 変数、各類 C(8,3)=56 通り、350 本の「ちょうど 3 点」制約）を 711 万ムーブ回して未発見、最良は F=14（386/400 本がちょうど 3 点、7 本が 4 点、7 本が 2 点）で、その形は「1 つの spread 類だけが誤り、14 本の不良直線はその類の 2 点を通る 14 本」という剛直なもの。同じコードが m=2 と m=4 では既知の対象を 46〜86 秒で発見するので、m=3 の困難は探索の弱さではない。LP 緩和は目標値でちょうど実行可能（一様 y=1/56 で各直線 8·21/56 = 3）なので、LP では 3-ovoid を排除できない（ギャップ 0）。
---

# spread キャップ境界と W(3,7) の m-ovoid

## 定理（spread キャップ境界、全 q・証明つき）

`C` を `K` 点の点集合、`L` を任意の直線とする。`L` を通る spread `S`（`q²+1` 本）を取ると
`Σ_{M∈S}(|C∩M| − 1) = K − (q²+1)` で各項は `|C∩L| − 1 ≥ −1`。ブロッキング集合なら各項非負なので

```
|C ∩ L| ≤ K − q² .
```

系（q=7, K=53 のブロッキング集合）:

- 各直線は高々 4 点。`j_L = k_L − 1 ∈ {0,1,2,3}`。
- `X = 8K − 400 = 24` と `j_L ≤ 3` から **24 ≤ E ≤ 48**（`E = Σ C(k_L,2)`）。
- 2 点以上を持つ直線は高々 24 本で、**少なくとも 376 本はちょうど 1 点**
  （下界。8 本が 4 点・392 本が 1 点でも Σj = 24 を満たす）。
- 既知の最適値 11（q=3）/ 29（q=5）/ 55（q=7）はいずれも上限 `K − q²` を**達成**する
  （最大 `k_L` = 2 / 4 / 6）。

**spread ごとの分割恒等式**: 任意の spread に対し `Σ(k_L − 1) = K − (q²+1)` なので `{k_L − 1}` は `c = K − q² − 1` の分割になる（ただしこれは任意の点集合で成り立つ恒等式で、「剛性」ではない。ブロッキングだと各部分が非負になる点だけが情報）。
`q=7, K=53` では `c = 3` なので各 spread は `(4)`, `(3,2)`, `(2,2,2)`（`k_L` の言葉）のいずれか。

## 第 1 モーメントの spread 二重数え上げはトートロジー

spread を渡る和を取ると `B_L := Σ_{L'~L, L'≠L} j_{L'} = (q−1) j_L + c` が出るが、これは
**任意の点集合**で成り立つ（2 直線の二重数え上げ `Σ_{p∈L} e_p = 2q j_L + c` から従う）。
したがって spread の線形結合では点配置に矛盾を出せない。情報があるのは整数性・非負性の部分だけ。

## W(3,7) の m-ovoid

| m | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| 存在 | ✓ | ✗ | ✓ | **?** | ✓ | **?** | ✓ | ✗ | ✓ |

- `m = 0`（空集合）と `m = 8`（全点）は自明。
- **奇数 `m` は補集合で `8 − m` に移る**（`m`-ovoid の補集合は `(q+1−m)`-ovoid）。
  したがって `m = 1`（ovoid）が奇 `q` に存在しない古典的事実から **`m = 7` も存在しない**
  （350 点の補集合が 50 点 ovoid になってしまうため）。`m = 5` は `m = 3` と同値。
- 偶数 `m` は BLT 系 5.2（2-ovoid への分割）から。4-ovoid は spread あたり `2^25` 個（Cossidente–Culbert–Ebert–Marino）。
- **未決は m = 3 と m = 5 のみ**で、補集合で同値（8 − 3 = 5）。
- **注意（K1519）**: 障害は「奇数 m」ではない。`(q+1)/2`-ovoid は全ての奇数 q で存在し
  （q=5 で m=3、q=9 で m=5）、一貫する予想は「m が偶数、または `m = (q+1)/2`、または（q 偶数の）m=1」。
  q=7 では `(q+1)/2 = 4` なので m=3 は予想外。
- BLP 2009 Section 9 の原文: "We conjecture that 3-ovoids of W(3, q) do not exist in larger characteristic."
  **Question 9.1** "Is there a 3-ovoid of W(3, q) for q an odd prime power greater than 5?" は
  2026 年時点で未解決（arXiv 全 "m-ovoid" 18 件、BLT の被引用 52 件、De Beule–Mannaert–Smaldore EJC 2024
  は rank ≥ 3 のみ、Smaldore 2024 博士論文に "3-ovoid" の出現なし）。
- **罠**: BLP の Table 1 は `Q(4,q)` の表で、`Q(4,7)` には 3-ovoid が存在する。`Q(4,q)` は `W(3,q)` の双対なので
  これは `W(3,7)` の 3-ovoid ではない。`W(3,q)` 側の同種の表は文献にない。
  - 出典（2026-12-04 追加、著者 PDF で逐語確認）: BLP 2009 Example 5
    "The union of a particular choice of orbits on points of this subgroup of lengths 6, 24, 24, 48, 48
    is a 3-ovoid of Q(4, 7)."（6+24+24+48+48 = 150 = 3(7²+1)）。BLP の m-ovoid の定義は
    "sets of points meeting every line in exactly m points" なので、これは `Q(4,7)` の**点集合**である。
  - 移送できない理由の引用: Thas–Thas, *Subquadrangles of order s of generalized quadrangles of order (s, s²)*,
    Innov. Incidence Geom. 10 (2009) 133–145, p. 135:
    "the GQ Q(4, q) is isomorphic to the dual of W(q), and Q(4, q) (and then also W(q)) is self-dual
    if and only if q is even"。`q = 7` は奇数なので `W(3,7) ≇ Q(4,7)`、したがって双対は移送できない。
  - BLP は双対概念を明示している: "The dual concept is an m-cover, that is, a set of lines such that every
    point lies on exactly m lines of the set." よって `Q(4,7)` の 3-ovoid は `W(3,7)` の **3-cover**
    （150 本の line で各点がちょうど 3 本に載る）であって 3-ovoid ではない。
    `150 = 3·50` が両方に現れるのが混同の原因。
  - BLP の計算探索（Example 5）は `Q(4,q)`（`PGO(5,q)` の部分群軌道, q = 5,7,9,…）に対するもので、
    `W(3,7)` の m=3 を探索した記録は readable な範囲では見つからない。つまり
    「`W(3,7)` に 3-ovoid が知られていない」は**文書化された失敗ではなく未報告**である。
- 監査で独立に確認された存在・非存在（ILP と明示 witness）: q=3 は m=2 のみ（m=3 は infeasible）、
  q=5 は m=2,3,4（m=1,5 は infeasible）、q=7 は m=2,4,6（m=7 は ovoid の補集合なので非存在）。
  W(3,q) の 3-ovoid が存在するのは q=5 だけ、という状況証拠になる。
- `q=3` の「3-ovoid 無し」は**計算不要**（補集合が 1-ovoid になるが奇 q に ovoid は無い）。
- `W(3,5)` の 3-ovoid の個数 605,800,000 は文献に記録がない（`Q(4,5)` の直線へミシステムの個数としても）。

## m=3 の探索（q=7）

- spread CSP: 50 変数、各類 `C(8,3) = 56` 通り、350 本の「ちょうど 3 点」制約。
  tabu 711 万ムーブ・12 回の独立走行で**未発見**。
- 最良の近接解 `F = Σ|dev| = 14`（386/400 本がちょうど 3 点、7 本が 4 点、7 本が 2 点、`|S| = 150`）。
  7 走行が同じ形に到達: **1 つの spread 類だけが誤り、14 本の不良直線はその類の 2 点を通る 14 本**。
  その類の 56 通りを全評価しても改善なし（1 変数では直せない剛直な局所最小）。
- **較正**: 同じコードが m=2（100 点）を 47.7 秒、m=4（200 点）を 46.0 / 85.6 秒で発見する。
  したがって m=3 の困難は探索の弱さではなく対象の性質。
- **LP ギャップは 0**: 一様 `y = 1/56` で各直線 `8·21/56 = 3`（数値誤差 4.4e-16）。点定式化でも `x_p = 3/8` が
  実行可能。よって LP/カットでは 3-ovoid を排除できない。HiGHS（2800 変数、600 秒）は時間切れ。

## 二重鉛筆型 55 点集合の全数（q=7）

q=5 の 50,700 個（K1508）の q=7 版。11,200 個の共線対 × 126 = 1,411,200 組を重複除去すると
**1,274,000 個**（全て 400 直線と交わる）。

| ヒストグラム | 個数 | E | 重複度 |
|---|---:|---:|---:|
| A `{1:385,3:7,4:7,6:1}` | 784,000 | 78 | 1 |
| B `{1:385,2:7,5:7,6:1}` | 470,400 | 92 | 1 |
| C `{1:392,6:8}` | 19,600 | 120 | 8 |

重複度は `{1: 1,254,400, 8: 19,600}` で `1,254,400 + 8·19,600 = 1,411,200` がちょうど。
q=5 が 2 型（重複度 1 と 6）だったのに対し q=7 は 3 型で、重複度 `q+1` の族は
q=5 で 3,900 = 156·25、q=7 で 19,600 = 400·49 とスケールする。
タイプ C は 8 本の 6 点直線が `S` に含まれない 1 点 `p` で交わる形（全て検証）。
**範囲**: これは二重鉛筆型だけの全数で、他の型の 55 点ブロッキング集合の有無は不明。

## 二重平面 2 つの合併（K1509 の追記）

q=7 で 2 つの二重平面の合併（3 鉛筆の星 / ほぼ交わらない / 1 点共有）の最小ブロッキング数は
いずれも **55**（148〜155 点の合併で、1 つの二重平面より大きいのに下がらない）。q=5 では 29。
