---
id: K1654
title: "3×m・q点版の極大安全配置最小サイズ μ(3,m) は q≥5 で全 m≥1、q=4 で m=19..23 を除き完全決定 — q=4: 3,4,5×6,6,7×8,9(tail)。q=5: 3,6,9,8,8,8,9,10,10,10,11,12(tail)。q=6: 3,6,9,10,11,13,13,14,15,15(tail)。q≥7: 3·min(m,q−1)"
kind: proposition
date: 2026-12-04
experiment: research/experiments/three-row-mu-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [mu three-row, 極大安全配置最小サイズ, 3行μ値]
relations:
- type: depends_on
  target: K0025
  note: "q≥7 の tail 行 μ(3,m)=3·min(m,q−1) は K0025（q>2w・全m≥1・全安全局面の分離証明・終局サイズ w·min(m,q−1)）からの系"
- type: depends_on
  target: K0071
  note: "q=5 の tail μ=12（m≥12）は M_{3,5}=12（全極大が行満杯 12 石）からの系"
- type: depends_on
  target: K0070
  note: "q=6 の tail μ=15（m≥9）は M_{3,6}=9（全極大が行満杯 15 石）からの系"
- type: depends_on
  target: K0302
  note: "q=4 の tail μ=9（m≥24）は M_{3,4}=24（全極大が行満杯 9 石）からの系"
- type: verifies
  target: K1183
  note: "q=4 m=4..8 の全極大合計 182/674/1724/4671/12518 が K1183 の第三独立系（brute34.py 欠損合計 182/674/1724/4607/11542 + 満容量 64/976）と厳密一致（独立交差）"
- type: related
  target: K1641
  note: "4×m・q=5 の μ(4,m) に対応する 3 行版。手法は列 DFS+円カタログで同型だが実装は独立"
artifacts:
- path: research/experiments/three-row-mu-20261204/README.md
  role: proof
  note: "主張・定式化（行キャップ・円カタログの完全性）・手法・多系統検証・再現コマンド・範囲と限界"
- path: research/experiments/three-row-mu-20261204/output/mu3m_results_20261204.json
  role: data
  note: "38 ラン（q=4: m=1..18・q=5: m=1..11・q=6: m=1..9）の μ・完全ヒストグラム・cap・ノード数"
- path: research/experiments/three-row-mu-20261204/output/min_witnesses_q4.json
  role: data
  note: "q=4 最小 witness 1,713 件（列優先形式）"
- path: research/experiments/three-row-mu-20261204/output/min_witnesses_q5.json
  role: data
  note: "q=5 最小 witness 309 件"
- path: research/experiments/three-row-mu-20261204/output/min_witnesses_q6.json
  role: data
  note: "q=6 最小 witness 602 件"
- path: research/experiments/three-row-mu-20261204/scripts/enum_mu3m.js
  role: verifier
  note: "JS 列挙器（列 DFS・円カタログ・増分極大追跡・hope 枝刈り）"
- path: research/experiments/three-row-mu-20261204/scripts/brute_mu3m.py
  role: verifier
  note: "独立全数ブルートフォース（Fraction 円方程式・カタログ不使用）q=4 m=1..5・q=5 m=1..5・q=6 m=4,5 で完全一致"
- path: research/experiments/three-row-mu-20261204/scripts/verify_witness.py
  role: verifier
  note: "独立 witness 検証器: 全 2,624 件について安全+極大+サイズを Fraction 幾何で直接確認・0 不一致"
status: computed
---

# 3×m・q点版 μ(3,m)：q=4,5,6 の決定と tail 系による全 q≥4 の俯瞰

## 主張

3×m 標準整数格子・q点版（安全 ⟺ 同一円・直線上に q 石が無い）における
極大安全配置の最小サイズ μ(3,m)：

| q \ m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12..18 | tail |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 3 | 4 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 6 | 7 | 7 | **9** (m≥24) |
| 5 | 3 | 6 | 9 | 8 | 8 | 8 | 9 | 10 | 10 | 10 | 11 | — | **12** (m≥12) |
| 6 | 3 | 6 | 9 | 10 | 11 | 13 | 13 | 14 | 15 | — | — | — | **15** (m≥9) |
| ≥7 | 3 | 6 | 9 | 12 | … | | | | | | | | **3(q−1)** (m≥q−1) |

- m=1..18（q=4）・m=1..11（q=5）・m=1..9（q=6）は有限完全列挙（本項の
  計算）。m≤q−1 かつ違反曲線不在の小盤（q=5,6 の m≤3 など）は満杯 3m が
  唯一の極大であることも列挙で確認。
- **tail 行は系**（本項では計算していない）: (i) q≥7 は K0025 から
  μ=3·min(m,q−1)。m≤q−1 では行は m<q セル・円は 3 行と ≤6<q 点しか
  共有せず違反が存在しないため唯一の極大は満杯 3m 石、m≥q−1 では
  K0025 の終局サイズ w·min(m,q−1) より全極大が行満杯 3(q−1) 石。
  (ii) q=6 m≥9・q=5 m≥12・q=4 m≥24 は K0070・K0071・K0302 の
  「閾値以降は全極大が行容量まで埋まる」から μ=3(q−1)。
- q=3 は 1 行証明: 任意の 3 点は共線または共円（3 非共線点は同一円上）なので
  安全配置は高々 2 石、μ(3,m)=2（全 m≥1）。
- **全体として (q≥3, m≥1) の μ 表で未確定なのは q=4・m=19..23 の 5 幅のみ**
  （m=18 で μ=7・m≥24 で μ=9 にはさまれる）。

各幅のサイズ別極大個数の完全ヒストグラムと最小 witness 全件（計 2,624）も
確定・公開済み（artifacts 参照）。例: q=5 m=7 は {9:42, 10:846, 11:2728, 12:8288}、
q=6 m=9 は {15:1525607} のみ（欠損極大 0・K0070 の M_{3,6}=9 と独立一致）。

## 根拠（有限完全列挙・多系統検証）

- 簡約: 水平行以外の直線は 3 行と ≤3 点で交わるため行キャップ q−1 が
  唯一直線制約。違反円・攻撃円はいずれも盤上 ≥q 点を通るため
  3 非共線盤点から完全生成した円カタログで安全性・極大性とも完全。
- 列 DFS（8^m 探索）+ 円石数増分更新 + 葉 O(1) 極大判定
  （attackCount・unattackedEmpty）+ admissible な hope 枝刈り。
  cap=3(q−1) のランは全極大の完全列挙。それ未満の cap（q=5 m=8..11 は 11・
  q=4 m=11..18 は 7）はサイズ ≤cap の極大の完全列挙で μ 判定に十分
  （該当幅で μ≤cap を確認済み）。
- 検証: (i) Python 全数ブルートフォース（Fraction・カタログ不使用）が
  q=4 m=1..5・q=5 m=1..5・q=6 m=4,5 の 12 case で μ・ヒストグラム完全一致、
  (ii) 全 2,624 witness が独立検証器（全 C(s,q) 共円共線 + 全空セル×C(s,q−1)）
  で安全・極大・サイズ 0 不一致、(iii) K1183 の第三独立系（q=4 m=4..8）と
  欠損+満容量分解で厳密一致、(iv) q=6 m=9 が K0070・q=5 m=11 の 11 石極大
  64 件が K0071 の下界根拠と整合（正の対照）、(v) 決定論的再現。

## 範囲と限界

有限機械列挙は上記の m 範囲のみ。q=4 m=19..23 は open（cap=7 でも
ノード数が 1 コマンド実行上限を見込むため未実施）。cap<3(q−1) の幅の
ヒストグラムはサイズ ≤cap の範囲が完全でそれ以上は未収録
（q=5 m=8..11 の 12 石極大の個数など）。μ は極大サイズの最小値の
量であり、勝敗・Grundy 値の主張を含まない。tail 行は系であり
本項の計算の一部ではない。
