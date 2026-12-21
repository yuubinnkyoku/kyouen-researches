---
id: K1702
title: "4×10・q=7 盤の μ+2 レベル (Σ=23) 全数センサス N(10,23)=356,116（unknown 0・211,680 ペア・fullperm 4/4 集合一致・全解幾何検証 356,116/356,116・決定性 byte-identical）。μ+1 セル N(10,22)=10,316・N(11,23)=23,498 の再検証も同梱。欠損行は内側優勢 (4.30 倍・q=6 m=10 μ+2 の外側優勢 1.28 倍と逆)・D2 オービット 89,029 全てサイズ 4 (対称解 0)"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-q7-mu2-census-20261205/
topics: [rectangles, maximal-safe, variants, counting]
aliases: [mu plus two census q7 m10, N(10,23), μ+2 センサス 4行 q7, four-row q7 mu2 m10 census]
relations:
- type: extends
  target: K1677
  note: "μレベルセンサス (four-row-q7-mu-level-census-20261205・m=7..12) の上のレベル。エンジン search_mu7_census.js は同実験のものと byte-identical (blob sha d5d53e11)。μ+1 セル N(10,22)=10,316・N(11,23)=23,498 を再検証 (unknown 0)"
- type: related
  target: K1701
  note: "μ+2 m=11 (Σ=24) はオールフルセルで K1701 の IE 計数 N(11,24)=29,504,907,548 が担う。μ+2 m≥12 (Σ≥25) は解なし。q=7 μ+2 列の未計算は m=7,8,9 のみ"
- type: related
  target: K1699
  note: "q=6 μ+2 m=10,11 センサス (737,814/3,636,670) との対比。欠損行の内側/外側優勢が q=6 (外側 1.28 倍) と q=7 (内側 4.30 倍) で逆転している点が構造対照"
- type: related
  target: K1700
  note: "q=6 μ+1/μ+2 m=6..9 センサスの q=7 側対応セル。D2 解析手法 (オービットサイズ分布) は同実験の analyze 系と同型"
artifacts:
- path: research/experiments/four-row-q7-mu2-census-20261205/README.md
  role: proof
  note: "主張・検証スタック (fullperm 4/4・fastgeom 全解・geom head-2K・決定性 md5)・構造観察・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m10_s23.json
  role: data
  note: "走査統計 (4 構成・211,680 ペア・unknown 0・解 356,116・7.3 秒)"
- path: research/experiments/four-row-q7-mu2-census-20261205/output/census_m10_s23.md5
  role: data
  note: "全解リスト (47,027,917 bytes・356,116 行・md5 4d9336f2cfb588d77037ac46858a0c2e)。リスト本体はサイズのため未出版 (K1699 先例)・再生成で byte-identical"
- path: research/experiments/four-row-q7-mu2-census-20261205/output/sample_m10_s23_head2k.jsonl
  role: data
  note: "先頭 2,000 解の標本 (公表エンジン geom モードで 2,000/2,000 PASS)"
- path: research/experiments/four-row-q7-mu2-census-20261205/output/fullperm_m10_s23_p0.log
  role: verifier
  note: "独立 Python 全ペア掃引 (p0..3 の 4 構成全てで Node センサスと解集合完全一致・set equality)"
- path: research/experiments/four-row-q7-mu2-census-20261205/output/fastgeom_m10_s23.json
  role: verifier
  note: "新規全解幾何検証器 (≥7 点円のみ・根拠はスクリプトヘッダ) で 356,116/356,116 PASS"
- path: research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m10_s23_rerun.json
  role: verifier
  note: "決定性: センサス再実行が全解リスト byte-identical (md5 一致)"
- path: research/experiments/four-row-q7-mu2-census-20261205/output/analysis_m10_s23.json
  role: data
  note: "構造解析 (欠損行ヒストグラム・内側/外側比・D2 オービット 89,029 全サイズ 4・欠損列集合 452 種)"
- path: research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m10_s22.json
  role: data
  note: "μ+1 m=10 (Σ=22) 再検証走査統計 (557,424 ペア・unknown 0・解 10,316)"
- path: research/experiments/four-row-q7-mu2-census-20261205/output/census_result_m11_s23.json
  role: data
  note: "μ+1 m=11 (Σ=23) 再検証走査統計 (853,776 ペア・unknown 0・解 23,498)"
status: computed
---

# q=7 4×10 μ+2 レベル全数センサス

## 主張

4×10 標準整数格子・q=7 において μ+2 レベル (Σ=μ(4,10)+2=23・μ(4,10)=21 は
K1677) の極大安全配置の総数は **N(10,23)=356,116**。

1. **全数性**: 行下限なし全タプル構成 4 個 (5,6,6,6) 系を 2 固定行探索で全走査
   (211,680 ペア・quickfail 185,656・searched 26,024・**unknown 0**)。
   E特徴づけ (L4・公表済み証明) によりこの集合が μ+2 レベルの全極大安全配置。
   プロファイル別: (5,6,6,6)=33,580・(6,5,6,6)=144,478・(6,6,5,6)=144,478・
   (6,6,6,5)=33,580。
2. **独立検証**: 公表独立 Python (census_stage2_q7.py・byte-identical) の
   fullperm 全ペア掃引が 4 構成全てで解集合完全一致 (双方向差 0)。
   新規 fastgeom 検証器 (≥7 点円のみで安全性+極大性を検証・根拠はスクリプト
   ヘッダ) が全 356,116 解 PASS・公表エンジン geom モード (≥3 点円) が
   head-2,000 標本 PASS・再実行が全解リスト byte-identical
   (md5 4d9336f2cfb588d77037ac46858a0c2e)。
3. **μ+1 再検証**: N(10,22)=10,316 (557,424 ペア・unknown 0)・
   N(11,23)=23,498 (853,776 ペア・unknown 0)。いずれも K1677 追試
   (μ+1 センサス) の公表値と一致 (本実験の独立再走査)。

## 構造観察 (有限観測・全称主張ではない)

- **欠損行は内側優勢**: 内側 (rows 1,2) 欠損 288,956 件 vs 外側 (rows 0,3)
  欠損 67,160 件 (比 4.30)。**q=6 m=10 μ+2 は外側優勢 (1.28 倍・K1699/K1700)
  と逆**。行別: 33,580 / 144,478 / 144,478 / 33,580。
- **D2 オービット**: 89,029 個・全てサイズ 4。列鏡映・行鏡映で不変な対称解は
  0 件 (q=6 のサイズ 2 オービット (K1700) との対照)。
- **欠損列集合**: 各行 4 列欠損・452 種。最多は {0,1,8,9} (33,528 回・端寄せ)、
  次点 {0,1,2,9}/{0,7,8,9} (鏡映対・各 30,458)。

## 範囲と限界

- 完全性は公表 L4 (E特徴づけ) と公表円カタログ (m=10: ≥7 点円 7 個・8 点局部円)
  に依拠。両者の訂正は本結果に波及する。
- μ+2 列の未計算セルは m=7,8,9 のみ (m=10: 本項・m=11: K1701・m≥12: 解なし)。
- 全解リスト (47.0MB) は未出版 (md5 と head-2K 標本のみ・再生成で byte 一致)。
- 構造観察は有限観測。11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  S2・全 closure class は全時点 UNKNOWN・本結果は verdict を消費しない。
