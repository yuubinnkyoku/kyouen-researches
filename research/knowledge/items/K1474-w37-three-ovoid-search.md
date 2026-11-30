---
id: K1474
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
  target: K1472
  note: CIS の枠組み（m-ovoid の存在問題）と rank/余階数の公式
- type: related
  target: K1473
  note: 同じ手法で作った W(3,5) の 2-ovoid と W(3,7) の 2-ovoid
- type: related
  target: K1470
  note: GQ の天井補題（m(q²+1) 点というサイズの強制）
artifacts:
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

Bamberg–Law–Penttila (Combinatorica 29 (2009)) は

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

- **272 シード・851,125,312 ステップ、すべて `F = 32` で停止。`F = 0` は 0 回。**
- `m = 5`（補集合、`z → −z`）でも 64 シード・134M ステップすべて `F = 32`。
- 対照: 同じ実装で `m = 2` は 128 シード中 93 成功、`m = 4` は 8/8 成功。
  **偶数 `m` は容易に作れるのに、`m = 3` だけが到達できない。**

## 失敗の構造（近接解 282 個）

- 392 本の直線はちょうど 3 点を含み、**残り 8 本がすべて 1 点 `p` を通る直線**に集中する。
- 256 個は `|S| = 151` で 8 本が 4 点（`p ∉ S`、`p^⊥` の点数 32）。
- 26 個は `|S| = 149` で 8 本が 2 点（`p ∈ S`、`p^⊥` の点数 9）。
- すべて**厳密な局所極小**（単一 flip の最小増分 `+24`、2-flip でも `+52`）。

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

## 限界

- **これは証明ではない。** 985M ステップの失敗は BLP の予想を支持する強い経験的証拠に
  すぎない。完全 DFS（伝播つき）は 7.5M ノード/60 秒で上限に達し、決着しなかった。
- 決着には「`|S| = 150` の 0/1 ベクトルで `w₆ ≠ 0`」を厳密に示すか、`F ≥ 32` を
  SDP・ILP・数え上げで証明する必要がある。
- `W(3,7)` の 2-ovoid（100 点）と 4-ovoid（200 点）は同じ手法で構成・検証済み
  （いずれも BLP により存在は既知）。
