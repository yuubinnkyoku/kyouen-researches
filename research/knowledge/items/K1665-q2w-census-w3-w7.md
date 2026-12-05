---
id: K1665
title: "q=2w 境界 census — w=3 は 118 タイプ(C ≤ 250・3順序一致・C=24 に偶数パリティ初)、w=4 B=10⁵ は K0317 と完全一致、w=5,6,7 は C ≤ 10⁵ で 0 タイプ(3順序一致)・prefix route で C ≤ 10⁸ まで空、10/12/14 点円は m ≤ 10⁸+1 で存在しない"
kind: computation
date: 2026-12-04
experiment: research/experiments/q2w-boundary-census-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [q2w census, 2w点円census, w5w6w7空census, prefix route]
relations:
- type: depends_on
  target: K1664
  note: "census の理論的基盤(コードタプル パラメータ化)"
- type: depends_on
  target: K0317
  note: "prefix route は w=4 の完全分類(15タイプ・C ≤ 10⁸)に依存。全15タイプの隣接3項 −8 条件も再検証"
- type: verifies
  target: K0317
  note: "w=4 B=10⁵ で 5 タイプを独立再導出し既存分類と完全一致"
- type: supports
  target: K1666
  note: "w=5,6,7 の空性(C ≤ 10⁸)が K1666 の前提"
- type: supports
  target: K1667
  note: "w=3 タイプリスト(C ≤ 250・118タイプ)が 3×m q=6 の円カタログ(m ≤ 251 で完全)"
- type: related
  target: K1678
  note: "w=5,6,7 の偶パリティ空性が全 C に昇格(mod 4 交代 + mod 8 矛盾による定理)。5平方問題は奇パリティケースのみに帰着し、奇ケースは 2進・奇素数とも可解で大域的未解決"
artifacts:
- path: research/experiments/q2w-boundary-census-20261204/README.md
  role: source
  note: "census 方法・結果表・検証スタック・範囲限界・未解決問題"
- path: research/experiments/q2w-boundary-census-20261204/scripts/census.js
  role: verifier
  note: "3独立反復順序(A/B/C)のタイプリスト生成器。毎回 agree=true を要求"
- path: research/experiments/q2w-boundary-census-20261204/scripts/prefix_route.js
  role: verifier
  note: "w=4 完全分類の 4-prefix から c_4 を強制し w=5 タイプの C ≤ 10⁸ 非存在を導く"
- path: research/experiments/q2w-boundary-census-20261204/scripts/verify_geometry_q2w.js
  role: verifier
  note: "from-scratch 幾何検証器(全三点組円・BigInt 有理数)"
- path: research/experiments/q2w-boundary-census-20261204/output/census_w3_B250.json
  role: data
  note: "w=3 完全タイプリスト(118タイプ・3順序一致)"
- path: research/experiments/q2w-boundary-census-20261204/output/census_w5_B100000.json
  role: data
  note: "w=5 B=10⁵: 0タイプ(6/7 も同内容)"
- path: research/experiments/q2w-boundary-census-20261204/output/prefix_route_w5.json
  role: data
  note: "全15 w=4 タイプの c_4² 値(負または非平方)・w5_count=0"
- path: research/experiments/q2w-boundary-census-20261204/output/geometry_verification.json
  role: data
  note: "53 実行の幾何検証(w=3 m=
4..16・w=4 m=4..16・w=5,6,7 m=4..12)全一致"
status: computed
---

# q=2w 境界 census(w=3..7)

## 主張(有限計算の範囲)

1. **w=3**: 最大コード C ≤ 250 の完全タイプリストは **118 タイプ**
   (3独立反復順序で一致)。C ≤ 15 は既知6タイプ((3,3,1),(1,3,3),(9,7,3),
   (3,7,9),(15,11,3),(3,11,15))のみ。新ファミリー到着順:
   C=19 → m=20、C=21 → m=22、**C=24(偶数パリティ初)→ m=25**、C=33 → m=34。
   タイプ密度は T(B) ≈ 0.47B(28/60, 48/100, 118/250)と線形。
2. **w=4**: B=10⁵ で 5 タイプ((1,3,3,1),(35,51,63,73),(73,63,51,35),
   (1331,1935,2391,2773),(2773,2391,1935,1331))。K0317/K0446 の
   15タイプのうち C ≤ 10⁵ のものと完全一致(独立再導出)。
3. **w=5,6,7**: B=10⁵ で **0 タイプ**(各3順序一致)。
4. **prefix route**: w=5 タイプの 4-prefix は w=4 タイプでなければならず、
   c_4² = 2c_3²−c_2²−8 が強制される。K0317/K0446 の全15タイプ(C ≤ 10⁸)で
   c_4² は負または非平方(例: (1,3,3,1) → −15、(35,51,63,73) → 6681、
   (50543,73479,90795,105301) → 13,932,869,169 = 非平方)。
   **よって C ≤ 10⁸ に w=5 タイプは存在しない。w=6, w=7 も prefix カスケードで空。**

結論: **10/12/14 点円は 5×m / 6×m / 7×m 上に m ≤ 10⁸+1 で存在しない**
(直接 census は m ≤ 10⁵+1、prefix で 10⁸+1 まで)。

## 根拠と検証

- census.js は連続2コードを円錐内走査し残りを平方条件で確定。
  3独立反復順序(A: (c_1,c_2)、B: (c_{w−2},c_{w−1})、C: (c_0,c_1)、
  w=3 の C は非連続 (c_0,c_2))が同一リストを返すことを毎回要求。
- 幾何検証(独立系): 全三点組 → 円 → BigInt 有理数でグリッド点計数。
  w=3 m=4..16(公開カタログ 2,4,...,42 と一致)、w=4 m=4..16(m−3)、
  w=5,6,7 m=4..12(全て 0)の 53 実行がタイプ公式と全一致。
- 集合レベル検証: タイプ再構成円集合 = 総当たり円集合
  (w=3 m=10,16 / w=4 m=12,16)。
- prefix_route.js は全15タイプについて隣接3項の −8 条件も検証(データ検証)。

## 範囲と限界

- w=5,6,7 の空性は **C ≤ 10⁸ まで**(直接は C ≤ 10⁵)。全 C に対する
  不可能性は未解決: 「5個の平方数 s_0..s_4 が2階差 −8(放物線
  s_y = s_0+δy−4y²)に乗る」ことはないか。これが証明できれば K1666 が
  全 m に昇格する。Faltings により解は有限個と期待されるが空性は非自明。
- **2026-12-04 更新(K1678)**: 上記5平方問題の**偶パリティケースは全 C で閉鎖**
  (mod 4 交代補題 + mod 8 矛盾・全称証明)。w ≥ 4 の弦タプルはすべて全奇。
  残る奇パリティケースは 2進(解集合はちょうど s_0 ≡ 1, δ ≡ 4 mod 8)・
  奇素数(p ≤ 200 全て)とも可解で局所障害がなく、空性証明は大域的議論を要する。
- w=3 タイプリストは C ≤ 250 で完全(m ≤ 251 のカタログ計算に十分)。
- 11×11 レーン: w=11, C ≤ 10 の census は本枠組みで即実行可能(未実施)。
  w ≥ 5 で C ≤ 10⁵ まで空という観測は、小コードの 2w 点円が w ≥ 5 で
  構造的に稀なことを示唆する(観測として)。
