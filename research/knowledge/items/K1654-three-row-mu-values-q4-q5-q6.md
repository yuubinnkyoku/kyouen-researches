---
id: K1654
title: "3×m・q点版の極大安全配置最小サイズ μ(3,m) は (q≥3, m≥1) で完全確定 — q=4: 3,4,5×6,6,7×11,8×2,9(tail)。q=5: 3,6,9,8,8,8,9,10,10,10,11,12(tail)。q=6: 3,6,9,10,11,13,13,14,15,15(tail)。q≥7: 3·min(m,q−1)。q=4 m=19..23 は第三系統で完答 (7,7,7,8,8)"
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
  note: "q=4 の tail μ=9（m≥24）は M_{3,4}=24（全極大が行満杯 9 石）からの系。q=4 m=19..23 の完答（本項第2実験）は M_{3,4}=24 の下界側（m=23 まで不足行極大が実在）と整合"
- type: verifies
  target: K1183
  note: "q=4 m=4..8 の全極大合計 182/674/1724/4671/12518 が K1183 の第三独立系（brute34.py 欠損合計 182/674/1724/4607/11542 + 満容量 64/976）と厳密一致（独立交差）"
- type: related
  target: K1641
  note: "4×m・q=5 の μ(4,m) に対応する 3 行版。手法は列 DFS+円カタログで同型だが実装は独立"
- type: related
  target: K1662
  note: "4×m・q=6/q=7 版。q=2w 境界（q=4,6,8）の行構造の対比に本項の完答値が材料を供給"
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
- path: research/experiments/three-row-q4-m19-m23-20261204/README.md
  role: proof
  note: "第2実験（2026-12-04 第2セッション）: q=4 m=19..23 の第三独立系統（プロファイル標的列挙）による完答。μ=7,7,7,8,8 の確定と全カウント交叉検証・witness 全件独立検証"
- path: research/experiments/three-row-q4-m19-m23-20261204/scripts/run_m.js
  role: verifier
  note: "第三系統列挙器（プロファイル標的・generic 交叉検証モード付き）"
- path: research/experiments/three-row-q4-m19-m23-20261204/scripts/verify.py
  role: verifier
  note: "独立検証器: 収集 witness 全 36,178 件（m=19..23 は全 876 件）の安全性・極大性・行容量を lifted 行列式で再検証・全件 PASS"
- path: research/experiments/three-row-q4-m19-m23-20261204/output/counts_m1_m23.json
  role: data
  note: "第三系統の m=1..23 全カウント・catalog・defect・プロファイル内訳（既存2系統と完全一致 + m=19..23 新規）"
- path: research/experiments/three-row-q4-m19-m23-20261204/output/witnesses_m19_m23.json
  role: data
  note: "m=19..23 の極大安全配置 全 876 件（7石 14 + 8石 862）"
- path: research/experiments/three-row-q4-m19-m23-20261204/output/witness_samples_m1_m18.json
  role: data
  note: "m=1..18 の witness サンプル（サイズ別先頭10件）"
- path: research/experiments/three-row-mu-band-reenum-20261209/README.md
  role: verifier
  note: "2026-12-09 cap=8 再列挙: 公表 enum_mu3m.js 不改変で m=19 {7:8, 8:578} を再現、m=11..13 の8石 64200/68896/54344 と一致、m=18 cap=7 較正ランは nodes 155,940,459 まで完全一致"
status: computed
---

# 3×m・q点版 μ(3,m)：q=4,5,6 の決定と tail 系による全 q≥3 の俯瞰（完答）

## 主張

3×m 標準整数格子・q点版（安全 ⟺ 同一円・直線上に q 石が無い）における
極大安全配置の最小サイズ μ(3,m)：

| q \ m | 1 | 2 | 3 | 4..9 | 10 | 11..21 | 22,23 | tail |
|---|---|---|---|---|---|---|---|---|
| 4 | 3 | 4 | 5 | 5 | 6 | 7 | **8** | **9** (m≥24) |
| 5 | 3 | 6 | 9 | 8,8,8,9,10,10 | 10 | 11 | — | **12** (m≥12) |
| 6 | 3 | 6 | 9 | 10,11,13,13,14,15 | — | — | — | **15** (m≥9) |
| ≥7 | 3 | 6 | 9 | 12 | … | | | **3(q−1)** (m≥q−1) |

- m=1..23（q=4）・m=1..11（q=5）・m=1..9（q=6）は有限完全列挙。
  q=4 m=1..18 は第1実験、**q=4 m=19..23 は第2実験（第三独立系統）で完答**:
  μ(3,19)=μ(3,20)=μ(3,21)=7、μ(3,22)=μ(3,23)=8。
  m≤q−1 かつ違反曲線不在の小盤（q=5,6 の m≤3 など）は満杯 3m が
  唯一の極大であることも列挙で確認。
- **tail 行は系**（本項では計算していない）: (i) q≥7 は K0025 から
  μ=3·min(m,q−1)。m≤q−1 では行は m<q セル・円は 3 行と ≤6<q 点しか
  共有せず違反が存在しないため唯一の極大は満杯 3m 石、m≥q−1 では
  K0025 の終局サイズ w·min(m,q−1) より全極大が行満杯 3(q−1) 石。
  (ii) q=6 m≥9・q=5 m≥12・q=4 m≥24 は K0070・K0071・K0302 の
  「閾値以降は全極大が行容量まで埋まる」から μ=3(q−1)。
- q=3 は 1 行証明: 任意の 3 点は共線または共円（3 非共線点は同一円上）なので
  安全配置は高々 2 石、μ(3,m)=2（全 m≥1）。
- **(q≥3, m≥1) の μ 表は完全確定**（未確定幅ゼロ）。
  q=4 m=19..23 のサイズ別極大個数は
  7石 {8,4,2,0,0}・8石 {578,188,68,20,8}（m=19..23、全 876 件を
  witness として公開）。m=23 の 8 件は水平・垂直反射でちょうど
  2 軌道×4 に閉じ、q34 レポート公表の 2 構成を含む。
  また **m=11 の 8 石極大個数 = 64200**（第2実験で新規確定）。

各幅のサイズ別極大個数の完全ヒストグラムと最小 witness（計 2,624 +
876 件）も確定・公開済み（artifacts 参照）。例: q=5 m=7 は
{9:42, 10:846, 11:2728, 12:8288}、q=6 m=9 は {15:1525607} のみ
（欠損極大 0・K0070 の M_{3,6}=9 と独立一致）。

## 根拠（有限完全列挙・多系統検証）

- 簡約: 水平行以外の直線は 3 行と ≤3 点で交わるため行キャップ q−1 が
  唯一直線制約。違反円・攻撃円はいずれも盤上 ≥q 点を通るため
  3 非共線盤点から完全生成した円カタログで安全性・極大性とも完全。
- 第1実験: 列 DFS（8^m 探索）+ 円石数増分更新 + 葉 O(1) 極大判定
  （attackCount・unattackedEmpty）+ admissible な hope 枝刈り。
  cap=3(q−1) のランは全極大の完全列挙。それ未満の cap（q=5 m=8..11 は 11・
  q=4 m=11..18 は 7）はサイズ ≤cap の極大の完全列挙で μ 判定に十分
  （該当幅で μ≤cap を確認済み）。
- 第2実験（m=19..23 完答）: 不足行プロファイル (k0,k1,k2) ごとの
  標的列挙 + 円 lifted determinant マスク。不足行を持つ極大は行容量から
  自動的にサイズ ≤8 であり、サイズ ≤6 の極大は m≥11 で全て 0 件
  （既知）なので、7石・8石の完全列挙で μ が確定する。
  m=19..23 の全カウントが q34 レポート（10月、Z/G-graph C++）の
  終局表と完全一致、m=1..18 の全カウント・catalog が第1実験と
  完全一致、generic モード（プロファイル分解なし）が m=11,12 で
  optimized と完全一致。収集 witness 全 36,178 件が独立 Python 検証器
  （カタログ不使用・lifted 4×4 整数行列式）で安全・極大・行容量
  全件 PASS。m=23 再実行は数学的内容 byte-identical（決定性）。
- 検証: (i) Python 全数ブルートフォース（Fraction・カタログ不使用）が
  q=4 m=1..5・q=5 m=1..5・q=6 m=4,5 の 12 case で μ・ヒストグラム完全一致、
  (ii) 全 2,624 witness が独立検証器（全 C(s,q) 共円共線 + 全空セル×C(s,q−1)）で
  安全・極大・サイズ 0 不一致、(iii) K1183 の第三独立系（q=4 m=4..8）と
  欠損+満容量分解で厳密一致、(iv) q=6 m=9 が K0070・q=5 m=11 の 11 石極大
  64 件が K0071 の下界根拠と整合（正の対照）、(v) 決定論的再現、
  (vi) cap=8 再列挙（2026-12-09・three-row-mu-band-reenum-20261209）:
  m=19 の 7石8・8石578 が公表スクリプト不改変の再実行（714,370,665節点）で
  再現され、最小 witness 8件が独立検証器で全件 PASS。

## 範囲と限界

有限機械列挙は上記の m 範囲のみ（q=4 は m=1..23、第2実験で閉域）。
cap<3(q−1) の幅のヒストグラムはサイズ ≤cap の範囲が完全でそれ以上は
未収録（q=5 m=8..11 の 12 石極大の個数など。ただし q=4 m=11 の
8 石 64200 は第2実験で補完済み）。μ は極大サイズの最小値の
量であり、勝敗・Grundy 値の主張を含まない。tail 行は系であり
本項の計算の一部ではない。