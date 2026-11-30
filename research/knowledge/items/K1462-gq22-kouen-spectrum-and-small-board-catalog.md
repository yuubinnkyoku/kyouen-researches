---
id: K1462
title: "doily の Kyouen スペクトル（s=1 で 192 位置、s=2 で 7,945 位置・最大 Grundy 3）と 15 点以下の小盤カタログ"
kind: computation
status: computed
topics: [grundy, geometry, statistics, maximal-safe]
aliases:
- doily Kyouen spectrum
- GQ(2,2) s=2 game attains Grundy 3
- small board catalog for maximum Grundy
relations:
- type: related
  target: K1461
  note: 同じ盤の証明済み極値構造と s=1 の完全パリティ
- type: supports
  target: K1298
  note: 極大パリティ混在なら Grundy 2 以上が出るという定理の新しい実例
- type: supports
  target: K1365
  note: 補集合双対性を 91 個の極小ブロッキング集合で確認
- type: related
  target: K1358
  note: 既存の盤カタログとの比較
artifacts:
- path: research/experiments/gq22-spread-blocking-20261201/scripts/doily_game.py
  role: solver
  note: doily 盤の構成と s=1, s=2 の完全 Grundy 計算
- path: research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json
  role: data
  note: s=1 の 192 位置と s=2 の 7,945 位置のサイズ別 Grundy 分解
- path: research/experiments/gq22-spread-blocking-20261201/scripts/doily_identify.py
  role: verifier
  note: 極大安全集合の同定と極小ブロッキング集合のサイズ別全数
- path: research/experiments/gq22-spread-blocking-20261201/scripts/small_boards.py
  role: solver
  note: PG(2,2)、3x3 rook 盤、AG(2,3) の完全スペクトル
- path: research/experiments/gq22-spread-blocking-20261201/output/small_boards.json
  role: data
  note: 15 点以下の小盤 8 ケースの最大 Grundy
- path: research/experiments/gq22-spread-blocking-20261201/independent_s2/result.json
  role: certificate
  note: s=2 の独立実装による再計算（7,945 位置、Grundy 表が一致）
- path: research/experiments/gq22-spread-blocking-20261201/independent_grid33/result_s2.json
  role: certificate
  note: 3x3 rook 盤 s=2 の独立実装（265 位置、最大 Grundy 3）
- path: research/experiments/gq22-spread-blocking-20261201/independent_structure/result.json
  role: certificate
  note: 極小ブロッキング集合と極大安全集合の集合レベルの同定、双対性の全サイズ検査
- path: research/experiments/gq22-spread-blocking-20261201/independent_desc/result.json
  role: certificate
  note: 極大安全集合と極小ブロッキング集合の記述（三角形 2 個・星＋三角形・固定 2 元集合・E(K_5)・K_{3,3}）の集合一致検査
- path: research/experiments/gq22-spread-blocking-20261201/independent_kitem_audit/AUDIT.md
  role: verifier
  note: K1461–K1463 の数値主張 123 件の成果物照合（初回の食い違い 5 件は修正済み）
- path: research/experiments/gq22-spread-blocking-20261201/independent_scan/SCAN.md
  role: data
  note: リポジトリ全体の盤カタログ走査（最小 Grundy 2/3/4 盤と未記録の穴）
scope: doily 盤（15 点 15 直線、直線サイズ 3）の s=1 と s=2 の完全 Grundy スペクトル、極小ブロッキング集合のサイズ別全数、および 15 点以下の 4 盤 8 ケースの最大 Grundy 比較。
evidence: 2^15 部分集合の完全列挙。s=1 は 192 位置で Grundy は {0,1}、s=2 は 7,945 位置で {0,1,2,3}。s=2 の極大安全集合はサイズ 6 が 10、8 が 60、9 が 15、10 が 6 の計 91 個で、補集合は極小ブロッキング集合（サイズ 5 が 6、6 が 15、7 が 60、9 が 10）。s=2 の Grundy 3 はサイズ 6 の 960 個で初出する。独立実装 3 本（independent_s1、independent_s2、independent_grid33）がサイズ別 Grundy 表をすべて再現した。
---

# doily の Kyouen スペクトルと小盤カタログ

## 1. doily 盤の s=2 完全スペクトル

s=2 は「どの直線も 3 点すべてを含まない」ゲームで、K1365 の補集合双対性により
安全集合の補集合はブロッキング集合、極大安全集合の補集合は極小ブロッキング集合である。

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `N_k` | 1 | 15 | 105 | 440 | 1,185 | 2,058 | 2,215 | 1,380 | 465 | 75 | 6 |
| g=0 | 1 | 0 | 105 | 0 | 1,185 | 0 | 1,075 | 300 | 330 | 15 | 6 |
| g=1 | 0 | 15 | 0 | 440 | 0 | 1,338 | 180 | 840 | 135 | 60 | 0 |
| g=2 | 0 | 0 | 0 | 0 | 0 | 720 | 0 | 240 | 0 | 0 | 0 |
| g=3 | 0 | 0 | 0 | 0 | 0 | 0 | 960 | 0 | 0 | 0 | 0 |

- 安全位置の総数は 7,945（全 32,768 部分集合の 24.2%）。
- Grundy の総数は g=0 が 3,017、g=1 が 3,008、g=2 が 960、g=3 が 960。
- **最大 Grundy は 3** で、サイズ 5–7 で現れる。g=2 と g=3 の個数が等しいのは偶然ではない
  （g=3 の 960 個はいずれもサイズ 6、g=2 はサイズ 5 が 720・サイズ 7 が 240）。
- k ≤ 4 では各サイズ層の Grundy が単一値（0, 1, 0, 1, 0 の順）。k = 5 から 9 までは
  同一サイズ内に複数の Grundy 値が混在し、極大集合しかない k = 10 で再び単一値（0）に戻る。
  極大サイズが 6, 8, 10（偶数）と 9（奇数）で混在するため、K1298 の定理は
  「Grundy 2 以上が存在する」ことしか保証せず、値は 3 まで上がる。
  なお k=0–3 では `E(S)` 自体がパリティ混在なので、単一値であることはパリティ一様性の
  帰結ではなく mex の結果である（拡大サイズ分布は `output/doily_signature.json`）。
- 極大安全集合は計 91 個。サイズ 6 が 10、8 が 60、9 が 15、10 が 6。
  サイズ 10 の 6 個はちょうど ovoid の補集合（K1461 系 1a）。

### 極小ブロッキング集合のカタログ

| サイズ | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|
| 個数 | 6 | 15 | 60 | 0 | 10 |

- サイズ 5 は ovoid（1 頂点を共有する 5 辺）で、K1461 命題 1 の等号ケース。
- サイズ 6 は 4 元集合上の全 6 辺（`K_4`）で、`C(6,4) = 15` 個。
  実際 `{1,...,6}` の 3 個の 2 元集合への分割は、固定した 4 元集合 `A` の内部に必ず 1 辺を持つ
  （3 辺すべてが `A` を横切ると `A` の外に 3 点必要だが外は 2 点しかない）。
- サイズ 7 は `K_5` の辺集合から三角形を除いたもの（孤立頂点 6 通り × 三角形 10 通り）。
- サイズ 9 は 3+3 分割の `K_{3,3}`（10 通り）。`K_6` の 1-因子は必ず 2 部を横切る辺を
  含む（各部 3 点は内部だけで完全マッチングを作れない）のでブロッキングになる。
- サイズ 8 は存在しない。合計 91 が極大安全集合の総数と一致（補集合双対性の確認）。

### 極大安全集合の構造（91 個の内訳）

| サイズ | 個数 | 記述 |
|---:|---:|---|
| 6 | 10 | 互いに辺素な 2 個の三角形の和（6 元集合の 3+3 分割 10 通り） |
| 8 | 60 | 星 `star_v` と残り 5 点のうち 3 点の三角形の和 |
| 9 | 15 | 固定した 2 元集合 `{u,v}` と交わる全辺（`K_{2,4}` に `uv` を加えたもの） |
| 10 | 6 | 5 元集合上の全辺 `E(K_5)`（ovoid の補集合） |

- 6 個の ovoid は互いにちょうど 1 点で交わり、各点は 2 個に含まれ、
  **非共線な 60 対をちょうど 1 回ずつ覆う**（`6 × C(5,2) = 60`）。
  共線対はどの ovoid にも含まれない（ovoid は非共線集合だから）。


## 2. 15 点以下の小盤カタログ

| 盤 | 点数 | 直線数 | s | 安全位置 | 極大サイズ（個数） | 最大 Grundy |
|---|---:|---:|---:|---:|---|---:|
| PG(2,2) | 7 | 7 | 1 | 8 | 1 (7) | 1 |
| PG(2,2) | 7 | 7 | 2 | 64 | 4 (7) | 1 |
| 3x3 rook | 9 | 6 | 1 | 34 | 3 (6) | 1 |
| 3x3 rook | 9 | 6 | 2 | 265 | 5 (9), 6 (6) | **3** |
| AG(2,3) | 9 | 12 | 1 | 10 | 1 (9) | 1 |
| AG(2,3) | 9 | 12 | 2 | 172 | 4 (54) | 1 |
| doily | 15 | 15 | 1 | 192 | 3 (20), 5 (6) | 1 |
| doily | 15 | 15 | 2 | 7,945 | 6 (10), 8 (60), 9 (15), 10 (6) | **3** |

3x3 rook 盤は 9 セル上に 3 行と 3 列の 6 直線を置いた盤（1 点 2 直線、共線対 18＝行 9 + 列 9）。

このカタログは**点と直線からなる幾何盤**（ブロックサイズ一様な線形空間）だけを扱う。
整数格子盤（直線と円をブロックにする古典 Kyouen 盤）は別族で、8 点盤が Grundy 2、
15 点盤（3×5、q=5）が **Grundy 7** に達する（`independent_scan/SCAN.md`）。

- 7 点の Fano 盤は s=1, s=2 とも極大サイズが一様で、最大 Grundy は 1。
- 9 点では直線族の選び方で結果が変わる。AG(2,3)（4 方向 12 直線）は極大 4 一様で最大 1、
  3x3 rook 盤（行と列の 6 直線）は極大 5（奇数）と 6（偶数）が混在し **最大 Grundy 3**。
  同じ 9 点でも「どの 5 点も直線を含む」かどうかが分岐点になっている。
- 幾何盤（点と直線）の範囲で Grundy 3 が現れる最小の盤は 9 点の 3x3 rook 盤（s=2）。
  7 点の Fano 盤では s を変えても 1 を超えない。ただし同サイズの整数格子盤は 15 点で 7 に達するので、
  doily の 3 は「15 点にしては大きい」値ではない。抽象残余ゲームでは 4–7 点で 3 が出る（K0437 など）。
- 15 点の doily は同一盤で s=1 が完全パリティ、s=2 が Grundy 3 という対照を与える。
  直線サイズ `L = 3` に対する `s = 1` と `s = L−1` の切り替えで、
  ゲームの性格が「偶奇だけ」から「読み合い」へ変わる。
- s=1 の 3x3 rook 盤の 34 位置は部分置換行列の個数
  `1 + 9 + 18 + 6 = 34` と一致し、極大は 6 個の置換行列（サイズ 3）。

## 3. 再現と独立検証

- `scripts/doily_game.py` が s=1, s=2 の完全スペクトル、`scripts/doily_signature.py` が
  極大拡大サイズの分布、`scripts/doily_identify.py` が極大集合の同定と補集合の極小性、
  `scripts/small_boards.py` が小盤カタログを出力する。
- 独立実装がすべてのサイズ別 Grundy 表を再現した。`independent_s1` と `independent_s2` が
  doily の s=1/s=2、`independent_grid33` が 3x3 rook 盤の s=1/s=2 を担当し、
  とくに s=2 は 7,945 位置・Grundy 総数・極大集合 91 個の同定まで一致した。
  極小ブロッキング集合と極大集合の構造表は `independent_structure` と `independent_desc` が
  集合一致で確認した。PG(2,2) と AG(2,3) の行は本実験の `scripts/small_boards.py` のみが出力する。
- 拡大サイズの uniformly-parity な 3,433 位置では K1298 の局所形
  `G(S) = (M − |S|) mod 2` が例外 0 で成立した（`output/doily_signature.json`）。

## 限界

- 「Grundy 3 の最小盤」は点と直線からなる幾何盤の範囲での比較であり、整数格子盤・
  抽象残余ゲームを含めた最小値ではない（前者は 8 点で 2、後者は 4 点で 3）。
  幾何盤でも 9x9 以上の格子、PG(2,q≥11)、W_22 の s=1/2 など最大値未記録の盤が残る。
- doily の s=2 で Grundy が 3 になる機構（どの子が g=0,1,2 を実現するか）は
  サイズ別の個数までで、位置の構造的特徴づけは未解決。
