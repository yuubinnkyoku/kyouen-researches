---
id: K1662
title: "4×m・q=6/q=7 盤の極大安全配置の最小サイズ μ(4,m) の新規確定: q=6 は μ(4,6)=12・μ(4,7)=13・μ(4,8)=14・μ(4,9)=16、q=7 は μ(4,7)=18・μ(4,8)=18・μ(4,9)=20、および計数下界定理 μ(4,m)≥18 (m=7..12)"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q6-q7-mu-20261204/
topics: [rectangles, maximal-safe, variants, counting]
aliases: [mu four-row q6 q7, 極大安全配置最小サイズ q6/q7, 4行 q6/q7 μ値]
relations:
- type: extends
  target: K1177
  note: "q=6/q=7 の SAT witness band(最小性未決)を有限完全列挙で確定。旧 witness q=6 m=6..9 = 14,15,18,19 → 12,13,14,16、q=7 m=7..9 = 19,20,23 → 18,18,20 に更新。K1177 witness は陽性対照として本項の幾何検証器を PASS"
- type: depends_on
  target: K0317
  note: "8点局部円カタログ(m−3 個)。本実験は m=6..15 を整数正規化の from-scratch 全列挙で独立再導出し一致(q=7 では 7点円不存在・各点 incidences ≤ 2 も機械確認)"
- type: related
  target: K1641
  note: "4×m q=5 の μ値。本実験の列挙 framework は q=5 m=4,5 で K1641 公表ヒストグラムと完全一致させたのち q=6,7 に適用(較正)"
- type: related
  target: K1657
  note: "4×m q=8 の μ値と E特徴づけ手法。本項は同型手法の独立実装を q=6,7 に適用したもの"
- type: related
  target: K1654
  note: "3行版 μ(3,m)。q=2w 境界(q=6,8)と q=2w+1 境界(q=5,7)の行構造の対比に本項の q=6/q=7 確定値が材料を供給"
- type: related
  target: K1182
  note: "q=7 は m≥13 で全極大が満容量 24 石 → μ=24(確定済み)。本項の計数定理 v(13..15)=19,20,21 はこれに及ばない(開示)。m=10..12 は本項で 18 ≤ μ ≤ 23 に狭めた"
- type: related
  target: K1196
  note: "q=7 ブロッキング計数(m ≥ 87 で行欠損極大不存在、M_{4,7}=13 の第二certificate)は異なる定理(閾値 vs 各 m の μ下界)。補題 L1-L3 の枠組みは同型"
artifacts:
- path: research/experiments/four-row-q6-q7-mu-20261204/README.md
  role: proof
  note: "主張・補題 L1-L5・q=7 計数下界定理の証明・手法・検証スタック・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m6_s13.json
  role: data
  note: "q=6 m=6 Σ≤13 完全列挙ヒストグラム {12:12, 13:1372}"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m7_s13.json
  role: data
  note: "q=6 m=7 Σ≤13 完全列挙 {13:52}"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s13.json
  role: data
  note: "q=6 m=8 Σ≤13 完全列挙・空"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m8_s14.json
  role: data
  note: "q=6 m=8 Σ≤14 完全列挙 {14:16}"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_partial.json
  role: data
  note: "q=6 m=9: Σ≤13 完全列挙・空(μ≥14)、Σ=14 は 66/80 プロファイル部分走査・0件。残りプロファイル明示"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m7_s18.json
  role: data
  note: "q=7 m=7 Σ≤18 完全列挙 {18:144}"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m8_s18.json
  role: data
  note: "q=7 m=8 Σ≤18 完全列挙 {18:6}"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s19.json
  role: data
  note: "q=7 m=9 Σ≤19 完全列挙・空(μ≥20)"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q7_m9_s20_minrow4.json
  role: data
  note: "q=7 m=9 Σ=20・34プロファイル(L5 で (5,5,5,5) 除外)完全列挙 {20:28}"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m6.jsonl
  role: data
  note: "μレベル witness 12 件(q=6 m=6)"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m7.jsonl
  role: data
  note: "μレベル witness 52 件(q=6 m=7)"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m8.jsonl
  role: data
  note: "μレベル witness 16 件(q=6 m=8)"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m7.jsonl
  role: data
  note: "μレベル witness 144 件(q=7 m=7)"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m8.jsonl
  role: data
  note: "μレベル witness 6 件(q=7 m=8)"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q7_m9.jsonl
  role: data
  note: "μレベル witness 28 件(q=7 m=9)"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_s14.json
  role: data
  note: "q=6 m=9 Σ=14 完走結果(残り14プロファイル含む・空)"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_s15.json
  role: data
  note: "q=6 m=9 Σ≤15 完全走査(1225プロファイル)・空 → μ(4,9)≥16"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/result_q6_m9_s16.json
  role: data
  note: "q=6 m=9 Σ=16 完全走査・hist {16:1386} → μ(4,9)=16"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/witnesses_mu_q6_m9.jsonl
  role: data
  note: "μレベル witness 1386 件(q=6 m=9・16石)"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/noprune_q6_m9_s15.json
  role: verifier
  note: "枝刈りなし Σ≤15 完全再走査・空(枝刈りが witness を隠していないことの確認)"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/verify_log_q6_m9.txt
  role: verifier
  note: "m=9 完走の検証log: 幾何検証 1386/1386 PASS・独立カタログ一致(46円)・決定性 md5・noprune 空"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/verify_log.txt
  role: verifier
  note: "幾何検証器(カタログ不使用・Fraction 厳密)の全出力: μレベル 258 件 + K1177 陽性対照 2 件 PASS"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/brute_log.txt
  role: verifier
  note: "構造独立 brute(DFS なし・枝刈りなし)が q=6 m=6,7,8 と q=7 m=7,8 で主系ヒストグラムと完全一致"
- path: research/experiments/four-row-q6-q7-mu-20261204/output/theorem_and_census_log.txt
  role: verifier
  note: "q=7 定理の構造チェック(カタログ=局部円のみ・incidences ≤ 2)と v(m) 全数値、q=6/q=7 カタログ census m=6..15"
- path: research/experiments/four-row-q6-q7-mu-20261204/scripts/enum_mu4m_q.js
  role: verifier
  note: "主列挙器(E特徴づけ・プロファイル別完全列挙・resume/noprune/profileFilter 付き)"
- path: research/experiments/four-row-q6-q7-mu-20261204/scripts/brute_js_q67.js
  role: verifier
  note: "独立全構造ブルートフォース(4重ループ・framework 不使用)"
- path: research/experiments/four-row-q6-q7-mu-20261204/scripts/verify_witness_q67.py
  role: verifier
  note: "幾何検証器(全三点組円・全2点組直線の from-scratch 再導出)"
- path: research/experiments/four-row-q6-q7-mu-20261204/scripts/catalog_q67.py
  role: verifier
  note: "カタログ独立全列挙(整数正規化)"
- path: research/experiments/four-row-q6-q7-mu-20261204/scripts/check_theorem_q7.py
  role: verifier
  note: "q=7 定理の構造入力と v(m) の機械検証"
status: computed
---

# 4×m・q=6/q=7 の μ(4,m): q=6 は 12,13,14,16 (m=6..9)、q=7 は 18,18,20 (m=7..9)、q=7 計数下界 μ≥18 (m=7..12)

## 主張

4×m 盤・q点版(q=6, q=7)における極大安全配置の最小サイズ μ(4,m):

| q | m=6 | m=7 | m=8 | m=9 | m=10..12 | m≥13 |
|---|-----|-----|-----|-----|----------|------|
| 6 | **12** | **13** | **14** | **16**(完走で確定) | ≤19(K1177 witness) | 未決 |
| 7 | (未決) | **18** | **18** | **20** | **∈[18,23]**(≥18 が新規) | 24(K1182) |

1. **q=6: μ(4,6)=12・μ(4,7)=13・μ(4,8)=14**(有限完全列挙 + 構造独立 brute の
   二重確定)。K1177 の旧 witness 14,15,18 を更新。
2. **q=7: μ(4,7)=18・μ(4,8)=18・μ(4,9)=20**(同上二重確定は m=7,8。
   m=9 は主系完全列挙 Σ≤19 空 + 補題 L5 + Σ=20 の 34 プロファイル列挙)。
   K1177 の旧 witness 19,20,23 を更新。
3. **計数下界定理(証明)**: q=7・m≥7 の極大安全 S は
   4m−Σ ≤ ⌊Σ/6⌋(m−6) + 2min(m−3, ⌊Σ/3⌋) を満たし、μ(4,m) ≥ v(m)、
   v(7..12)=18、v(13,14,15)=19,20,21。m=7,8 で tight(=18)。
   m=10..12 を 18 ≤ μ ≤ 23 に狭めた(旧: 下界なし)。
4. **q=6 m=9: μ(4,9) = 16**(完走・2026-12-04 第2セッション)。Σ≤15 完全列挙
   (1225 プロファイル)が空(主系に加え noprune 再走査でも空)、Σ=16 の 35
   プロファイル完全走査で 1386 件の witness(全件がカタログ不使用幾何検証器
   PASS・再実行 byte-identical)。初回セッションの Σ≤13 空(μ≥14)と
   Σ=14 部分走査(66/80・0件)から更新。上界 19(K1177)は 3 石余剰だった。
5. **カタログ census**: q=7 の危険円は 8 点局部円 C_t(m−3 個)のみ
   (m=7..15 で 7点円不存在)、各盤点の incidences ≤ 2。q=6 は 6 点円 +
   8 点局部円のみ(7点円不存在)。いずれも K0317 と一致。

## 根拠

- **E特徴づけ(L4、証明)**: S 極大安全 ⟺ 安全 + 全空セルが行ブロック
  (行がちょうど q−1 石)または円ブロック(所属カタログ円が |C∩S|=q−1)される。
  追加 1 石は行・円の石数を 1 しか増やさないこと、非水平直線が 4×m 盤で
  ≤ 4 点、円と水平線の交点 ≤ 2 による。
- **主列挙**: L4 上のプロファイル別完全列挙(行分割ごと、枝刈り付き)。
  q=5 m=4,5 で K1641 公表値と完全一致させて較定(q=5 は 8..12 石の
  ヒストグラムが既知)。μ未満レベルは全て 0 件(全称)。
- **q=7 定理の証明**: フル行(6 石)の空き m−6 は行ブロック、それ以外の空セルは
  円ブロックを要し |C∩E|=2 の円 1 個が ≤ 2 空セルしかブロックしない。
  F ≤ ⌊Σ/6⌋、c ≤ min(m−3, ⌊Σ/3⌋)(6c ≤ 2Σ、点 incidences ≤ 2)より
  |E| = 4m−Σ ≤ F(m−6)+2c。構造入力(カタログ・incidences)と v(m) 全数値は
  `check_theorem_q7.py` で機械検証(ALL_STRUCTURAL_CHECKS_PASS)。
- **補題 L5(q=7, m=9, Σ=20、証明)**: フル行なし → 全 16 空セルが円ブロック要、
  6 円 × ≤2 = 12 < 16 で矛盾。よって (5,5,5,5) プロファイルは不要。
- **検証スタック**: (i) 独立 brute(構造無共有)が 5 点でヒストグラム完全一致、
  (ii) noprune 再列挙が 3 点で一致、(iii) カタログ不使用幾何検証器(Fraction
  厳密)が μレベル witness 258 件 + K1177 陽性対照 2 件 PASS、(iv) 決定性
  (byte-identical 再実行)。検証器の circle_key 正規化除算バグ(陽性対照の
  誤検出)は整数正規化で修正済み・経緯を log に開示。

## 範囲と限界

- q=7 m=9 の Σ≤19 空・Σ=20 の 28 件は主系のみ(brute は m=9 で実行不能、
  noprune 未実施)。ただし ≥18 は定理(証明)で独立裏付け。
- q=6 m=9 は主系+noprune の二重完全走査で確定(独立 brute は m=9 で実行不能)。
  Σ≤15 は両系統で空、Σ=16 は 1386 件(幾何検証 PASS・決定性確認)。
- 定理 v(m) は m=9 で最適でなく(μ=20 > 18)、m≥13 では K1182 の μ=24 に及ばない。
- q=6 の m≥10、q=7 の m=10..12 の μ 決定は open。q=6 は 6 点円カタログが
  m に対して線形増加し計数議論が q=7 型で閉じない。
- μは極大サイズ最小の量で勝敗・Grundy を含まない。
