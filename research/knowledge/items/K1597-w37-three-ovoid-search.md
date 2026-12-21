---
id: K1597
title: "W(3,7) の 3-ovoid は見つからない — F = 32 の局所極小とスペクトル恒等式 F = (16/25)(|S|−150)² + 56‖w₆‖²"
kind: computation
status: computed
topics: [geometry, search-methods, statistics, certificates]
aliases:
- no 3-ovoid of W(3,7) found
- spectral identity for the m-ovoid penalty
- localised near-misses for a hypothetical 3-ovoid
relations:
- type: depends_on
  target: K1596
  note: CIS の枠組み（m-ovoid の存在問題）と rank/余階数の公式
- type: related
  target: K1473
  note: 同じ手法で作った W(3,5) の 2-ovoid と W(3,7) の 2-ovoid
- type: related
  target: K1470
  note: GQ の天井補題（m(q²+1) 点というサイズの強制）
artifacts:
- path: research/experiments/m-ovoid-moment-sieve-20261201/independent_w39/result.json
  role: data
  note: W(3,9) の m=3 探索（128 シード・768M ステップ、F=0 なし、最良 F=80）と m=5/m=4 の対照
- path: research/experiments/w35-2ovoid-class-20261201/independent_w37_m3/result.json
  role: data
  note: 272 シードの m=3 探索（全 F=32）、近接解 282 個の構造、スペクトル恒等式
- path: research/experiments/w35-2ovoid-class-20261201/independent_w37_m3/search.c
  role: solver
  note: z = 2x−1 上のタブー探索（増分更新、tenure 8–24、aspiration、kick）
- path: research/experiments/w35-2ovoid-class-20261201/independent_w37_m3/SUMMARY.md
  role: data
  note: 手法・近接解の分類・副次の完全 DFS の結果
- path: research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json
  role: certificate
  note: W(3,7) の 2-ovoid（100 点）の明示証明書（既知存在の再構成）
scope: W(3,7) = GQ(7,7)（400 点、400 直線、各直線 8 点）における 3-ovoid（150 点、全直線とちょうど 3 点）の探索と、その失敗の構造解析。あわせて 2-ovoid（100 点）と 4-ovoid（200 点）の明示構成。
evidence: z = 2x−1（±1 ベクトル）に置くと「各直線ちょうど m 点」は s_L = 2m−8 になり、ペナルティ F = Σ_L (s_L − (2m−8))² の最小化として探索できる。m=3 で 272 シード・851M ステップ、m=5（補集合）で 64 シード・134M ステップを走らせ、すべてが F=32 で停止した（F=0 は 0 回）。近接解 282 個はいずれも 392 直線が正しく、残り 8 本が 1 点 p を通る直線に集中し、|S| = 151（8 本が 4 点）か 149（8 本が 2 点）で、単一 flip の最小増分は +24 の厳密な局所極小だった。F のスペクトル分解 F = (16/25)(|S|−150)² + 56‖w₆‖²（w₆ は共線グラフの 6-固有空間への射影）を数値的に確認し、F=0 が |S| = 150 と w₆ = 0 を強制することを示した。対照として m=2 と m=4 は同じ手法で容易に構成でき（それぞれ 128 シード中 93、8/8 成功）、3-ovoid だけが到達不能だった。
---

# W(3,7) の 3-ovoid 探索

## 問いの位置づけ

Bamberg–Law–Penttila (Combinatorica 29(1) (2009) **1–17**、DOI 10.1007/s00493-009-2179-x、OA 版は Bamberg のページ) は

- 「larger characteristic では `W(3,q)` の 3-ovoid は存在しない」と**予想**し、
- **問い 9.1**「`q > 5` の奇素数べきに対して `W(3,q)` の 3-ovoid は存在するか」を挙げている。

`q = 7` では既知の `m` は偶数（0,2,4,6,8）と `m=1,7` の非存在だけで、
**`m=3,5` だけが未解決**（`q+1 = 8` の補集合対）。本項はその `q=7, m=3` を計算で攻めた。

## 手法

`x ∈ {0,1}^{400}` を `z = 2x − 1 ∈ {±1}^{400}` に置くと、「各直線 `L` がちょうど `m` 点」は
`Σ_{p∈L} z_p = 2m − 8` になる。そこで

```
F(z) = Σ_L ( Σ_{p∈L} z_p − (2m−8) )²
```

をタブー探索で最小化する（増分更新、tenure 8–24、aspiration、停滞時の kick）。
`F = 0` がちょうど `m`-ovoid である。

## 結果（m = 3）

- **272 シード・851,004,608 ステップ（m=3）＋ 64 シード・134,120,704 ステップ（m=5）の計 985,125,312 ステップ、すべて `F = 32` で停止。`F = 0` は 0 回。**
- `m = 5`（補集合、`z → −z`）でも 64 シード・134M ステップすべて `F = 32`。
- 対照: 同じ実装で `m = 2` は 128 シード中 93 成功、`m = 4` は 8/8 成功。
  **偶数 `m` は容易に作れるのに、`m = 3` だけが到達できない。**

## 失敗の構造（近接解 282 個）

- 392 本の直線はちょうど 3 点を含み、**残り 8 本がすべて 1 点 `p` を通る直線**に集中する。
- 256 個は `|S| = 151` で 8 本が 4 点（`p ∉ S`、`p^⊥` の点数 32）。
- 26 個は `|S| = 149` で 8 本が 2 点（`p ∈ S`、`p^⊥` の点数 9）。
- すべて**厳密な局所極小**（単一 flip の最小増分 `+24`、2-flip の最小 `+48`、3-flip で `+72`。
  `+52` は貪欲な 2 連続 flip の値）。さらに p を含む 57 点の鉛筆（8 直線の和）内の
  **任意の部分集合**の flip に対して `ΔF = 24r + 28a ≥ 0` が構造的に成り立ち、
  p を通らない 343 平面はすべて正しい値（17 か 24）、p を通る 57 平面はすべて外れる。
  鉛筆内の flip は `|S|` と `|S ∩ p^⊥|` を同じだけ動かすので、鉛筆の外で一致する任意の
  `S'` は `|S' ∩ p^⊥| = 31`（A 型）または `10`（B 型）になり、3-ovoid に必要な 17 か 24 に
  ならない。**近接解は鉛筆内では絶対に修復できず、任意の 3-ovoid は近接解と 15 点以上異なる。**

## スペクトル恒等式（証明ではないが強い制約）

共線グラフ `A`（srg(400,56,6,8)、固有値 `56¹, 6²²⁴, (−8)¹⁷⁵`）の固有空間への射影を
`E₁, E₆, E₋₈` とすると、数値的に

```
F = (16/25)(|S| − 150)² + 56‖w₆‖²,      w₆ = E₆ x
```

が確認できる。`F = 0` は `|S| = 150` と `w₆ = 0` を同時に要求する。
近接解は `‖w₆‖² = 14/25` に位置する。
仮に 3-ovoid が存在すれば、その平面交差は 2 値 `{17, 24}`（17 が 150 面、24 が 250 面、
`150·17 + 250·24 = 8,550 = 150·57`）になる。

## W(3,9) への拡張（同じ結論）

同じタブー探索を `W(3,9)`（820 点、820 直線、各直線 10 点）の `m=3` に適用した:
128 シード × 6,000,000 ステップ = 768,000,000 ステップで **F=0 は 0 回**、
最良は **F=80**（6 シード）。対照は `m=5`（hemisystem）が 8/8、`m=4` が 8/8 で成功し、
`m=1` は F=576 で停止した。

最良近接解の構造: 800 直線がちょうど 3 点、**20 直線が 4 点**（不足なし）。
その 20 本は**共点でなく**、`S` の外にある非共線な 2 点（130 と 519）を通る
2 本の 10 直線束の合併にちょうど一致する。単一 flip の最小増分 `+24` の厳密局所極小で、
3 つの独立的な近接解が同じ形をとるので**構造的な床**と考えられる。

`q = 7` と `q = 9` の両方で同じ結論（見つからない）が得られたことは
Bamberg–Law–Penttila の予想を支持するが、証明ではない。

## 限界

- **これは証明ではない。** 985M ステップの失敗は BLP の予想を支持する強い経験的証拠に
  すぎない。完全 DFS（伝播つき）は 7.5M ノード/60 秒で上限に達し、決着しなかった。
- 決着には「`|S| = 150` の 0/1 ベクトルで `w₆ ≠ 0`」を厳密に示すか、`F ≥ 32` を
  SDP・ILP・数え上げで証明する必要がある。
- `W(3,7)` の 2-ovoid（100 点）と 4-ovoid（200 点）は同じ手法で構成・検証済み
  （いずれも BLP により存在は既知）。


## 文献の現況（2026-12-02 の独立調査で確定）

- BLP 2009 の Section 9（"Open problems and conjectures"）原文:
  "We conjecture that 3-ovoids of W(3, q) do not exist in larger characteristic."
  および "**Question 9.1.** Is there a 3-ovoid of W(3, q) for q an odd prime power greater than 5?"
- **Q9.1 は 2026 年時点で未解決**（arXiv 全 "m-ovoid" 18 件、BLT の被引用 52 件
  2009–2027、De Beule–Mannaert–Smaldore EJC 2024（rank ≥ 3 のみで W(3,q) は対象外）、
  Smaldore の 2024 博士論文（"3-ovoid" の出現 0）を確認）。
- **罠**: BLP の Table 1 は `Q(4,q)` の表で、`Q(4,7)` には 3-ovoid が存在する。
  `Q(4,q)` は `W(3,q)` の双対なので、これは `W(3,7)` の 3-ovoid ではない
  （`W(3,q)` 側の同種の表は文献に存在しない）。
- `q=3` の「3-ovoid 無し」は**計算不要**（補集合が 1-ovoid = ovoid になり、奇 q に ovoid は無い）。
  したがって q=3 は q=7 の証拠にならない。
- `q=7` では奇数 m の問いは **m=3 のみ**に還元される（m=5 は補集合で同値、m=7 は ovoid で不可能）。
  m=2,4,6 は存在（BLT 系 5.2、4-ovoid は spread あたり 2^25 個: Cossidente–Culbert–Ebert–Marino,
  FFA 14 (2008) 667–673）。
- `W(3,5)` の 3-ovoid の個数 605,800,000 は文献に記録がない（同値な「`Q(4,5)` の直線へミシステムの個数」
  としても見つからない）。

## 位置づけの訂正（K1519）

- **q=5 の 3-ovoid 605,800,000 個の「存在」は我々の発見ではない**:
  q=5 では `3 = (q+1)/2` で、`(q+1)/2`-ovoid の存在は BLP 2009 と
  Cossidente–Culbert–Ebert–Marino (FFA 14 (2008)) が示している。我々の寄与は個数・完全分類。
- **障害は「奇数 m」ではない**: `(q+1)/2` が奇数になる `q ≡ 1 (mod 4)` では奇数 m の m-ovoid が実在する
  （q=5→3, q=9→5, q=13→7）。予想の正しい形は「m が偶数、または `m = (q+1)/2`、または（q 偶数の）m=1」。
- W(3,q) には rank 2 の非存在定理が一つも無い（De Beule–Mannaert–Smaldore は r ≥ 3、
  Bamberg–Bishnoi–Ihringer–Ravi は W(3,7) で空虚、Bamberg–Lansdown は位数 (s,s²) を要する）。
  詳しくは K1519。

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
