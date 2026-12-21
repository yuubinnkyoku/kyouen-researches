---
id: K1662
title: "4×m・q=6/q=7 盤の極大安全配置の最小サイズ μ(4,m): q=6 は μ(4,6)=12・μ(4,7)=13・μ(4,8)=14・μ(4,9)=16 に加え m=6..15 全確定（12,13,14,16,16,17,17,18,19,19・K1676・K1675・K1674・K1673・K1672・K1669・2固定行探索）、m≥16 は μ=20 (K0302)。q=7 は μ(4,7)=18・μ(4,8)=18・μ(4,9)=20 に加え m=7..15 全確定（18,18,20,21,22,23,24・K1677）、計数下界定理 μ(4,m)≥18 (m=7..12)。m=15 は内側行が常に満杯。追試(2026-12-05): q=6 μレベル全数センサス m=6..15 → 12/52/16/1386/36/600/8/212/7736/8 件(計10,066・全 unknown=0)・公表 witness は m=6..9 で完全一致・m=10..15 では 167/8,600 の部分集合・m=6..8 は L4 不使用 from-scratch 全部分集合走査で直接再現（m=8 は C(32,14)=471,435,600 全走査・追試2 2026-12-05）"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q6-q7-mu-20261204/
topics: [rectangles, maximal-safe, variants, counting]
aliases: [mu four-row q6 q7, 極大安全配置最小サイズ q6/q7, 4行 q6/q7 μ値]
relations:
- type: extends
  target: K1177
  note: "q=6/q=7 の SAT witness band(最小性未決)を有限完全列挙で確定。旧 witness q=6 m=6..9 = 14,15,18,19 → 12,13,14,16、q=7 m=7..9 = 19,20,23 → 18,18,20 に更新。第2実験で q=6 m=10..12 の旧上界 19 を 16/17/17 に更新"
- type: depends_on
  target: K0317
  note: "8点局部円カタログ(m−3 個)。本実験は m=6..15 を整数正規化の from-scratch 全列挙で独立再導出し一致(q=7 では 7点円不存在・各点 incidences ≤ 2 も機械確認)。第2実験の円生成も同 census と m=6..16 で完全一致"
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
  note: "q=7 は m≥13 で全極大が満容量 24 石 → μ=24(確定済み)。本項の計数定理 v(13..15)=19,20,21 はこれに及ばない(開示)。m=10..12 は K1677 で 21,22,23 に確定"
- type: related
  target: K1196
  note: "q=7 ブロッキング計数(m ≥ 87 で行欠損極大不存在、M_{4,7}=13 の第二certificate)は異なる定理(閾値 vs 各 m の μ下界)。補題 L1-L3 の枠組みは同型"
- type: depends_on
  target: K0302
  note: "q=6 の m≥16 は M_{4,6}=16（全極大が行満杯 20 石）から μ(4,m)=20。旧版の「m≥13 未決」はこの既存定理を見落としていた（第2実験で修正）"
- type: related
  target: K0302
  note: "q=6 m=15 の上界 19 は q48-q6 レポートの 19 石 witness（M_{4,6}≥16 の下界証人）による。第2実験はこれを再発見し、さらに内側行不存在排除で μ(4,15) ≥ 18 を導出"
- type: related
  target: K1669
  note: "μ(4,15)=19 は K1669 の2不足行探索（外側行2本同時固定・全ペア完全走査）で確定。(4,5,5,4) 型 Σ=18 極大の m=10..16 存在表も K1669"
- type: related
  target: K1672
  note: "μ(4,14)=19 は K1672 の一般化2不足行探索（Σ=16/17/18 の全 11 行構成を完全排除）で確定。本項の m=14 セルを 19 に更新"
- type: related
  target: K1673
  note: "μ(4,13)=18 は K1673 のプロファイル別2固定行探索（Σ=12..17 の全 66 行構成を完全排除）で確定。本項の m=13 セルを 18 に更新"
- type: related
  target: K1674
  note: "μ(4,12)=17 は K1674 のプロファイル別2固定行探索（σ多集合下限を 3→2 に拡張し Σ=8..16 の全 221 行構成を完全排除）で確定。本項の m=12 セルを 17 に更新"
- type: related
  target: K1675
  note: "μ(4,11)=17 は K1675 のプロファイル別2固定行探索（K1674 の探索器を m=11 に適用し Σ=8..16 の全 221 行構成を完全排除）で確定。本項の m=11 セルを 17 に更新"
- type: related
  target: K1676
  note: "μ(4,10)=16 は K1676 の行ごと下限付きプロファイル別2固定行探索（Σ=6..15 の全 332 行構成を完全排除・1 石行機構を新規に実装）で確定。本項の m=10 セルを 16 に更新し q=6 の μ 表を完結"
- type: related
  target: K1677
  note: "μ(4,10)=21・μ(4,11)=22・μ(4,12)=23 は K1677 の行下限なし全タプル構成プロファイル別2固定行探索（Σ=18..22 全 14 レベルの完全排除・59,651,258 ペア・unknown 0）で確定。本項の q=7 m=10..12 セルを 21,22,23 に更新し q=7 の μ 表を完結"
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
- path: research/experiments/four-row-q6-bounds-m10-m15-20261204/README.md
  role: proof
  note: "第2実験(2026-12-04 第2セッション): q=6 m=10..15 の境界更新。q48_q6_exclusion.cpp の Node 移植(CONTINUE モード付き)による全 A 完全走査・witness 167 件・m=16 公表値較正"
- path: research/experiments/four-row-q6-bounds-m10-m15-20261204/scripts/q48_q6_exclusion.js
  role: verifier
  note: "排除器の Node.js 忠実移植(円生成・選択肢・分枝・貪欲延長を原文のまま、CONTINUE モード追加)"
- path: research/experiments/four-row-q6-bounds-m10-m15-20261204/scripts/verify_q6_witness.py
  role: verifier
  note: "独立幾何検証器(Fraction 厳密・カタログ不使用): 最小 witness 6件+公表 m=15 witness 全件 PASS"
- path: research/experiments/four-row-q6-bounds-m10-m15-20261204/scripts/catalog_check.js
  role: verifier
  note: "円生成の census 較正ハーネス(m=6..16 で既知 census と完全一致)"
- path: research/experiments/four-row-q6-bounds-m10-m15-20261204/output/summary.json
  role: data
  note: "μ 境界表・per-target 統計・m=16 較正(公表値一致)・m=6..9 較正"
- path: research/experiments/four-row-q6-bounds-m10-m15-20261204/output/witnesses_mu_level.jsonl
  role: data
  note: "m=10..15 のμレベル witness 167 件(16/17/17/18/19/19石)"
- path: research/experiments/four-row-q6-bounds-m10-m15-20261204/output/cont1015_stats.jsonl
  role: data
  note: "m=10..15 両 target の探索統計(全 unknown=0)"
- path: research/experiments/four-row-q6-bounds-m10-m15-20261204/output/m16_calibration.jsonl
  role: verifier
  note: "m=16 両 target の生出力: searched 1,246/1,277・unknown 0・found false が公表 q48_q6_finite_exclusions.json と完全一致"
- path: research/experiments/four-row-q6-bounds-m10-m15-20261204/output/cont69_calibration.jsonl
  role: verifier
  note: "m=6..9 較正: 最小発見サイズが確定値 μ=12,13,14,16 と矛盾なし(m=9 は16で一致)"
- path: research/experiments/four-row-q6-bounds-m10-m15-20261204/output/best_witnesses.json
  role: data
  note: "m=10..15 の最小 witness(検証済み)"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/README.md
  role: proof
  note: "第3実験(2026-12-04): μ(4,15)=19 の決定（2不足行探索・全ペア完全走査）と (4,5,5,4) 型 Σ=18 極大の m=10..16 存在表"
- path: research/experiments/four-row-q6-mu414-decided-20261204/README.md
  role: proof
  note: "第4実験(2026-12-04): μ(4,14)=19 の決定（一般化2不足行探索・Σ=16/17/18 全 11 行構成の完全排除・独立検証スタック付き）"
- path: research/experiments/four-row-q6-mu413-decided-20261204/README.md
  role: proof
  note: "第5実験(2026-12-04): μ(4,13)=18 の決定（プロファイル別2固定行探索・Σ=12..17 全 66 行構成の完全排除・独立検証スタック付き）"
- path: research/experiments/four-row-q6-mu412-decided-20261204/README.md
  role: proof
  note: "第6実験(2026-12-04): μ(4,12)=17 の決定（プロファイル別2固定行探索の2石行拡張・Σ=8..16 全 221 行構成の完全排除・独立検証スタック付き）"
- path: research/experiments/four-row-q6-mu411-decided-20261204/README.md
  role: proof
  note: "第7実験(2026-12-04): μ(4,11)=17 の決定（プロファイル別2固定行探索の m=11 適用・Σ=8..16 全 221 行構成の完全排除・K1674 negctl との相互再現付き）"
- path: research/experiments/four-row-q6-mu410-decided-20261204/README.md
  role: proof
  note: "第8実験(2026-12-04): μ(4,10)=16 の決定（行ごと下限 {2,1,2,1} 付き構成列挙への一般化・Σ=6..15 全 332 行構成の完全排除・1 石行機構の新規実装・独立検証スタック付き）"
- path: research/experiments/four-row-q7-mu410-412-decided-20261204/README.md
  role: proof
  note: "第9実験(2026-12-04): μ(4,10)=21・μ(4,11)=22・μ(4,12)=23 の決定（行下限なし全タプル構成の2固定行探索・Σ=18..22 全 14 レベルの完全排除・独立検証スタック付き）。q=7 の μ 表を m=7..15 で完結"
- path: research/experiments/four-row-q6-mu-level-census-20261205/README.md
  role: proof
  note: "追試(2026-12-05): q=6 μレベル全数センサス(m=6..15)の主張・手法(q=7 センサスの決定的機械移植・patch 再現性)・検証スタック8項(fullperm 33,585,056 ペア・geom 10,066/10,066・m=6,7 ブルートフォース全列挙)・範囲と限界"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/census_m6_s12.jsonl
  role: data
  note: "μ(4,6)=12 の μレベル極大安全配置全 12 件(公表 witness リストと set equality)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/census_m7_s13.jsonl
  role: data
  note: "μ(4,7)=13 の μレベル極大安全配置全 52 件(公表 witness リストと set equality)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/census_m8_s14.jsonl
  role: data
  note: "μ(4,8)=14 の μレベル極大安全配置全 16 件(公表 witness リストと set equality)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/census_m9_s16.jsonl
  role: data
  note: "μ(4,9)=16 の μレベル極大安全配置全 1,386 件(公表 witness リストと set equality)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/census_m10_s16.jsonl
  role: data
  note: "μ(4,10)=16 の μレベル極大安全配置全 36 件(公表 witness 2 件は部分集合)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/census_m11_s17.jsonl
  role: data
  note: "μ(4,11)=17 の μレベル極大安全配置全 600 件(公表 witness 21 件は部分集合)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/census_m12_s17.jsonl
  role: data
  note: "μ(4,12)=17 の μレベル極大安全配置全 8 件(公表 witness 2 件は部分集合)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/census_m13_s18.jsonl
  role: data
  note: "μ(4,13)=18 の μレベル極大安全配置全 212 件(公表 witness 19 件は部分集合)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/census_m14_s19.jsonl
  role: data
  note: "μ(4,14)=19 の μレベル極大安全配置全 7,736 件(公表 witness 121 件は部分集合)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/census_m15_s19.jsonl
  role: data
  note: "μ(4,15)=19 の μレベル極大安全配置全 8 件(公表 witness 2 件は部分集合)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/scripts/search_mu6_census.js
  role: verifier
  note: "q=7 センサスエンジンの q=6 移植(全解列挙・placed マスク重複排除・calib/controlW/controlPub15/census モード)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/scripts/census_stage2_q6.py
  role: verifier
  note: "独立 Python 実装(fullperm 全ペア掃引で Node センサスと解集合完全一致・geom カタログ不使用幾何検証・census カタログ一致・controlW)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/scripts/patch_q6.py
  role: verifier
  note: "公開 q=7 スクリプトから同梱 q=6 スクリプトへの決定的変換(適用結果が同梱ファイルと byte-identical であることを確認済み)"
- path: research/experiments/four-row-q6-mu-level-census-20261205/scripts/brute_q6.js
  role: verifier
  note: "from-scratch ブルートフォース全列挙(カタログ・arrangement 分解・L4 不使用・半径²有理キー)。m=6: C(24,12)=2,704,156・m=7: C(28,13)=37,442,160 全走査でセンサスと set equality"
- path: research/experiments/four-row-q6-mu-level-census-20261205/output/checksums.txt
  role: data
  note: "センサス出力 56 ファイルの md5"
- path: research/experiments/four-row-q6-m8-brute-20261205/README.md
  role: proof
  note: "追試2(2026-12-05): m=8 from-scratch 全走査の主張・手法(公表 brute_q6.js の ≥6 点限定版・最小要素固定の19分割)・検証スタック・範囲と限界"
- path: research/experiments/four-row-q6-m8-brute-20261205/scripts/brute_q6_m8.js
  role: verifier
  note: "分割付き from-scratch 全走査(チャンク f は C(31−f,13) 個・機械照合)"
- path: research/experiments/four-row-q6-m8-brute-20261205/output/summary.json
  role: data
  note: "m=8 全走査の機械照合(総和=C(32,14)・チャンク寸法一致・16件 set equality・m=6,7 較正)"
- path: research/experiments/four-row-q6-m8-brute-20261205/output/checksums.txt
  role: data
  note: "m=8 brute 出力 24 ファイルの md5"
status: computed
---

# 4×m・q=6/q=7 の μ(4,m): q=6 は 12,13,14,16,16,17,17,18,19,19 (m=6..15 全確定)、q=7 は 18,18,20,21,22,23,24 (m=7..15 全確定)、m≥16 は μ=20 (K0302)

## 主張

4×m 盤・q点版(q=6, q=7)における極大安全配置の最小サイズ μ(4,m)：

| q | m=6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | m≥16 |
|---|-----|-----|-----|-----|------|------|------|------|------|------|------|
| 6 | **12** | **13** | **14** | **16** | **16**(K1676) | **17**(K1675) | **17**(K1674) | **18**(K1673) | **19**(K1672) | **19**(K1669) | **20**(K0302) |
| 7 | (未決) | **18** | **18** | **20** | **21**(K1677) | **22**(K1677) | **23**(K1677) | 24(K1182) | 24 | 24 | 24 |

1. **q=6: μ(4,6)=12・μ(4,7)=13・μ(4,8)=14**(有限完全列挙 + 構造独立 brute の
   二重確定)。K1177 の旧 witness 14,15,18 を更新。
2. **q=6: μ(4,9) = 16**(完走・2026-12-04 第2セッション)。Σ≤15 完全列挙
   (1225 プロファイル)が空(主系に加え noprune 再走査でも空)、Σ=16 の 35
   プロファイル完全走査で 1386 件の witness(全件がカタログ不使用幾何検証器
   PASS・再実行 byte-identical)。
3. **q=6: m=10..15 の境界(第2実験・2026-12-04 第3セッション)**:
   - 上界: μ(4,10) ≤ 16・μ(4,11) ≤ 17・μ(4,12) ≤ 17・μ(4,13) ≤ 18・
     μ(4,14) ≤ 19・μ(4,15) ≤ 19。μレベル witness 167 件を公開・
     最小 witness は独立幾何検証器で全件 PASS。
   - 下界(対象行 A 全列挙・全 unknown=0 の完全排除に基づく):
     m=10 は全行 ≥{2,1,2,1}石 → μ≥6、m=11,12 は全行 ≥2 → μ≥8、
     m=13 は全行 ≥3 → μ≥12、m=14 は全行 ≥4 → μ≥16、
     **m=15 は内側行(y=1,2)が常に満杯5石・外側行(y=0,3)が ≥4石 → μ≥18**。
   - 旧版の「m≥13 未決」は誤りで、m≥16 は K0302 の M_{4,6}=16 から
     μ=20 が既に従い、m=15 の上界 19 も q48-q6 レポートの witness が
     既に与えていた(いずれも本項で引用関係を修正)。
   - **μ(4,15) = 19 に確定(第3実験・K1669)**: Σ=18 は行 (4,5,5,4) に限られ、
     外側行2本同時固定の2不足行探索で全 (A0,A3) ペア 1,863,225 組を走査し
     witness 0・unknown 0。上下界と合わせて閉じた。
   - **μ(4,14) = 19 に確定(第4実験・K1672)**: 全行 ≥4 の帰着の下で
     Σ=16 (4,4,4,4)・Σ=17 {5,4,4,4}・Σ=18 {5,5,4,4} の全 11 行構成を
     一般化2不足行探索で完全排除（合計 11,022,011 ペア・unknown 0・
     searched 全件 3,232,867 を独立 Python 実装で再探索）。
     上下界と合わせて閉じた。
   - **μ(4,13) = 18 に確定(第5実験・K1673)**: 全行 ≥3 の帰着の下で
     Σ=12..17 の全 66 行構成（行サイズ {3,4,5}）をプロファイル別
     2固定行探索で完全排除（合計 10,981,113 ペア・unknown 0・
     searched 全件 2,233,722 を独立 Python 実装で再探索）。
     上下界と合わせて閉じた。
   - **μ(4,12) = 17 に確定(第6実験・K1674)**: 全行 ≥2 の帰着の下で
     σ多集合下限を 3→2 に拡張し Σ=8..16 の全 221 行構成
     （行サイズ {2,3,4,5}）を完全排除（合計 5,894,757 ペア・
     unknown 0・searched 全件 914,973 を独立 Python 実装で再探索）。
     上下界と合わせて閉じた。
   - **μ(4,11) = 17 に確定(第7実験・K1675)**: 全行 ≥2 の帰着の下で
     K1674 の探索器を m=11 に適用し Σ=8..16 の全 221 行構成
     （行サイズ {2,3,4,5}・m=12 と同一）を完全排除（合計 3,279,100
     ペア・unknown 0・searched 全件 572,595 を独立 Python 実装で再探索）。
     上下界と合わせて閉じた。q=6 の μ 表の未確定は m=10 のみに。
   - **μ(4,10) = 16 に確定(第8実験・K1676)**: 行下限 {2,1,2,1} の帰着の
     下で行ごと下限付き構成列挙（外側行 [2,5]・内側行 [1,5]）に一般化し
     Σ=6..15 の全 332 行構成を完全排除（合計 1,296,775 ペア・unknown 0・
     searched 全件 217,176 を独立 Python 実装で再探索・1 石行の需要機構と
     completion が新規に稼働）。上下界と合わせて閉じた。
     **q=6 の μ(4,m) 表は m=6..15 全確定**（m≥16 は K0302）。
4. **q=7: μ(4,7)=18・μ(4,8)=18・μ(4,9)=20**(同上二重確定は m=7,8。
   m=9 は主系完全列挙 Σ≤19 空 + 補題 L5 + Σ=20 の 34 プロファイル列挙)。
   K1177 の旧 witness 19,20,23 を更新。
5. **計数下界定理(証明)**: q=7・m≥7 の極大安全 S は
   4m−Σ ≤ ⌊Σ/6⌋(m−6) + 2min(m−3, ⌊Σ/3⌋) を満たし、μ(4,m) ≥ v(m)、
   v(7..12)=18、v(13,14,15)=19,20,21。m=7,8 で tight(=18)。
   m=10..12 は K1677 の2固定行探索で 21,22,23 に決定(旧: 下界のみ)。
6. **q=7: μ(4,10)=21・μ(4,11)=22・μ(4,12)=23**(第9実験・2026-12-04・K1677)。
   行下限なし全タプル構成（ai∈[0,6]）のプロファイル別2固定行探索で
   Σ=18..20 / 18..21 / 18..22 の全 605 行構成・合計 59,651,258 ペアを
   完全排除（全レベル unknown=0）。μレベル witness は m=10 が profile
   (6,3,6,6) 21石・m=11 が (6,4,6,6) 22石（いずれも2件・幾何検証 PASS）、
   m=12 は K1177 23石 witness（本実験で幾何検証 PASS）。上界は m=10・m=11
   で K1177 の旧 23 を更新。**q=7 の μ 表は m=7..15 で完結**。
7. **カタログ census**: q=7 の危険円は 8 点局部円 C_t(m−3 個)のみ
   (m=7..15 で 7点円不存在)、各盤点の incidences ≤ 2。q=6 は 6 点円 +
   8 点局部円のみ(7点円不存在)。いずれも K0317 と一致。
8. **追試(2026-12-05): q=6 μレベル全数センサス m=6..15**
   (four-row-q6-mu-level-census-20261205 実験)。μレベル(Σ=μ)の極大安全配置の
   総数は m=6..15 で **12, 52, 16, 1,386, 36, 600, 8, 212, 7,736, 8 件
   (計 10,066)**。全 437 arrangement・33,585,056 ペアを unknown=0 で完走。
   m=6..9 の公表 witness リストは完全センサスと set equality、
   m=10..15 の公表 167 件は 8,600 件中の部分集合だった
   (「witness 数は census ではない」限界を閉鎖)。検証: 2実装で解集合完全
   一致(fullperm・独立 Python が全ペア空間を掃引)・カタログ不使用幾何検証
   10,066/10,066・**m=6,7 は L4・カタログ・行分解に依拠しない from-scratch
   全 σ-部分集合走査(C(24,12)+C(28,13) = 40,146,316)で直接 set equality**・
   決定性(別環境再実行で byte-identical ex-ms)。構造観察(有限): m=10..15
   は全配置が「満杯3行 + 欠損1行(サイズ μ−15)」プロファイルのみ・
   D2 対称配置なし(全オービットサイズ 4)。m=7 は 4 個・m=9 は 17 個の
   サイズ 2 オービット(対称配置)が存在。
9. **追試2(2026-12-05): m=8 の from-scratch 全部分集合走査**
   (four-row-q6-m8-brute-20261205 実験)。4×8 の全 C(32,14) =
   471,435,600 個の14点部分集合を幾何定義から再構築した判定
   （有理外心キー・カタログ定数なし・L4 不使用・行分解なし）で直接走査し
   安全 252,562,616 件・極大安全 **16 件**。16 件は μレベルセンサスの
   公表全解リスト(census_m8_s14.jsonl)と set equality。**μレベル m=8 の
   L4・カタログ依拠ギャップを閉鎖**（m=6,7 は先行実験で閉鎖済み）。
   判定の ≥6 点円・≥6 点直線への限定は「6 共円点は ≥6 点円を定め・
   空セルを円ブロックする円は 5石+空セルで ≥6 点・6 点を含む直線は
   4×m では水平行のみ」による。m=6,7 で公表 brute_q6.js と
   byte-identical 較正。m=9 (C(36,16) ≈ 7×10^9) は本手法では実行不能。

## 根拠

- **E特徴づけ(L4、証明)**: S 極大安全 ⟺ 安全 + 全空セルが行ブロック
  (行がちょうど q−1 石)または円ブロック(所属カタログ円が |C∩S|=q−1)される。
  追加 1 石は行・円の石数を 1 しか増やさないこと、非水平直線が 4×m 盤で
  ≤ 4 点、円と水平線の交点 ≤ 2 による。
- **主列挙**: L4 上のプロファイル別完全列挙(行分割ごと、枝刈り付き)。
  q=5 m=4,5 で K1641 公表値と完全一致させて較正(q=5 は 8..12 石の
  ヒストグラムが既知)。μ未満レベルは全て 0 件(全称)。
- **第2実験(q=6 m=10..15)**: q48-q6 レポートの公開・監査済み排除器
  q48_q6_exclusion.cpp(m=16..35 の M_{4,6}=16 証明に使用)の Node.js
  忠実移植。対象行 A(≤4石)を水平反射簡約で全列挙し、全ブロッキング
  分枝探索を完了(全 (m,target) で unknown_subsets=0)。CONTINUE モードで
  最初の witness で停止せず全 A を走査し、A ごとの witness を収集
  (μレベル 167 件)。円生成は census と m=6..16 で完全一致、m=16 は
  両 target で公表値(searched 1,246/1,277・unknown 0・found false)と
  完全一致、m=15 は公表 witness の水平反射を再発見、m=6..9 は最小発見
  サイズが確定値と矛盾なし(m=9 は16で一致)。排除→下界・発見→上界の
  両方向を同じコードで出す。witness 発見後の貪欲延長は安全性の単調性
  から1パスで極大性を保証し、対象行の空点は全ブロック済みのため
  対象行には1石も追加されない(サイズ上限 |A|+15)。
- **第3実験(μ(4,15) 決定)**: Σ=18 ⟹ 行 (4,5,5,4) の帰着の上で、外側行
  A0, A3(各4石)を固定し行1,2(5+5石)を需要ベース分枝探索で全列挙。
  quick check(各空セルに f[c]+cnt12[c] ≥ 5 の円がないペアの即排除)で
  1,734,743 ペア、残り 128,482 ペアを全て排除(unknown 0)。独立 Python
  実装(三点組円カタログ・独立探索)が Stage 1(全ペア quick check・ searched
  集合完全一致)と Stage 2(searched 全件再探索・全て eliminated)で再現。
  正の対照(公表 witness の行0,3 固定で公表配置を再発見)と負の対照
  (m=16 全走査 witness 0・μ(4,16)=20 と整合)も PASS。詳細は K1669。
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
  誤検出)は整数正規化で修正済み・経緯を log に開示。第2実験も
  決定性(m=16 再実行で visited_states 完全一致)と独立検証器 PASS を確認。

## 範囲と限界

- q=7 m=9 の Σ≤19 空・Σ=20 の 28 件は主系のみ(brute は m=9 で実行不能、
  noprune 未実施)。ただし ≥18 は定理(証明)で独立裏付け。
- q=6 m=9 は主系+noprune の二重完全走査で確定(独立 brute は m=9 で実行不能)。
- **q=6 の μ(4,m) は m=6..15 が 12,13,14,16,16,17,17,18,19,19 で
  全確定(K1676・K1675・K1674・K1673・K1672・K1669)**。m≥16 は K0302 から
  μ=20。**q=7 の μ(4,m) は m=7..15 が 18,18,20,21,22,23,24 で
  全確定(K1677)**。4×m μ表の残る未確定は q=5 の m≥12 のみ（K1641 参照）。
  witness の最小性は保証しない(上界は「このサイズの極大が実在する」ことのみを主張)。
- 定理 v(m) は m=9 で最適でなく(μ=20 > 18)、m=10..12 でも tight でない
  (実際は 21,22,23・K1677)。m≥13 では K1182 の μ=24 に及ばない。
- q=5 m≥12 の μ 決定は open(K1641)。q=6 は 6 点円カタログが
  m に対して線形増加し計数議論が q=7 型で閉じない（q=7 は 8 点局部円
  m−3 個のみなので閉じた・K1677）。
- μは極大サイズ最小の量で勝敗・Grundy を含まない。