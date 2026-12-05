---
id: K1711
title: "4×m・q=6 盤のレベル別頻度表の完成 (μ..壁の全レベル・m=6..13・新規16セル: N(12,19)=711,196・N(13,19)=51,996・N(9,19)=5,109,138・N(10,19)=9,077,776・m=6,7,8 の深レベル13セル) — μ+2 族は全 m で閉鎖・サブウォール表は全 m で確定・残る未計算セルは壁 N(15,20)・N(16,20) のみ"
kind: computation
status: computed
date: 2026-12-05
experiment: research/experiments/four-row-q6-subwall-census-20261205/
topics: [rectangles, maximal-safe, search-methods, verification]
aliases: [q6 subwall census four-row, N(m,Sigma) q6 level table, q6 レベル別頻度表, q6 mu+2 column closure, q6 mu+1 column closure]
relations:
- type: extends
  target: K1698
  note: "q6 μ+1 列 (m=6..12 公表) に m=13 セル N(13,19)=51,996 を加え m=6..13 で完結。μ+1 列の残る実在セルは壁のみ (m=14 は K1709 addendum 公表・m=15 は未計算 N(15,20))。μ+1 列は m=11 ピーク型 (101,776 → 12,328 → 51,996)"
- type: extends
  target: K1699
  note: "q6 μ+2 列 (m=6..11 公表) に m=12 セル N(12,19)=711,196 を加え全 m で完結 (m=13 は壁で K1709・μ(4,14)=19 より m≥14 で μ+2=21>20 は不可能)。K1709 が『本スイープの対象外・未計算』と明示的に残した最後の実在セル。μ+2 列は非単調 (m=9 局所ピーク 1,198,152 → m=11 絶対ピーク 3,636,670 → m=12 で ×0.196 急落 → m=13 壁で ×2154)"
- type: depends_on
  target: K1662
  note: "レベル解釈に μ(4,6..15)=12,13,14,16,16,17,17,18,19,19 を使用。壁 Σ=20 のオフセットは m=6..13 で μ+8, μ+7, μ+6, μ+4, μ+4, μ+3, μ+3, μ+2。μ(4,14)=μ(4,15)=19 により m=14,15 にはサブウォールレベルが存在しない"
- type: related
  target: K1709
  note: "壁列 N(m,20) m=6..14 との接続でレベル表が階段状に閉じる。本項の 16 新規セルは全てサブウォール (μ<Σ<20)。K1709 が対象外とした m=12 μ+2 を確定し、壁列を除く全セルが確定した。残る未計算セルは N(15,20)・N(16,20) のみ (N(16,20) は 4×16 の全極大安全配置総数に等しい・K0302)"
- type: related
  target: K1703
  note: "q7 レベル別頻度表 (m=7..16) の q6 対応版。階段構造 (各レベル列は壁通過 m で終端)・壁手前ピークが m≤8 のみ・m≥9 は μ から壁へ単調増加・m=8 特異性が cross-q で共通"
- type: related
  target: K1705
  note: "Σ=19 は奇数レベルなので H 不変極大安全配置は恒等的に 0 (パリティ補題から算術的に従う)。実験 README には S(Σ) に関する影恒等式の否定的観察 (Σ=19 で不成立・avg addable ≈ 5.06) も記録"
- type: related
  target: K1676
  note: "エンジン系譜 (search_mu410.js 由来の census 機構)。本実験のエンジンは公表 search_mu6_census.js (git blob e6dbad579dbcc9ed3c9ddbcbc1e07930f725ea94) から control10z 出力 1 行のみ調整 (検索コア不変)"
artifacts:
- path: research/experiments/four-row-q6-subwall-census-20261205/README.md
  role: proof
  note: "レベル別頻度表 (m=6..13 全レベル)・列の完結状況 (μ+2 族は全 m で閉鎖・サブウォールは全 m で残りなし)・構造観察 (階段・m≤8 壁手前ピーク・μ+2 非単調・Σ=19 fixedH=0)・影恒等式の否定的観察 (S(11,19)=56,466,781,462 vs 予測 285,863,802,290・avg addable ≈ 5.063)・検証スタック 6 種・範囲と限界"
- path: research/experiments/four-row-q6-subwall-census-20261205/scripts/search_mu6_census.js
  role: solver
  note: "公表エンジン (census 機構・E特徴づけ・代数鍵円カタログ)。較正 PASS 17,24,35,46,61,76,95,114,137,162,191 円 @ m=6..16。公表 blob から control10z 出力 1 行のみ調整 (8 バイト差・検索コア不変)"
- path: research/experiments/four-row-q6-subwall-census-20261205/scripts/indep_census_q6.py
  role: verifier
  note: "独立 Python 全数センサス (full モード: N/S/k-histogram) と pairverify モード (エンジンの DUMP_WITNESS 全解との解集合完全一致検証)。Fraction 厳密外心カタログ + 素朴行部分集合列挙 + 直接安全性・極大性判定で公表エンジンと構成・アルゴリズムが両方独立"
- path: research/experiments/four-row-q6-subwall-census-20261205/scripts/hmirror_indep.py
  role: source
  note: "独立カタログ構築部 (K1705 実験からコピー・本実験の自己完結化のため同梱)"
- path: research/experiments/four-row-q6-subwall-census-20261205/scripts/safe_count.js
  role: solver
  note: "S(m,Σ) 安全配置計数器 (wall_q6.js 機構の行サイズ一般化)。影恒等式観察の S(11,19) 計算に使用"
- path: research/experiments/four-row-q6-subwall-census-20261205/output/indep_full_results.jsonl
  role: data
  note: "独立 Python 全数センサス 15 セル (m=6 全 8 レベル・m=7 全 7 レベル) の N がエンジンと完全一致。副産物の S 値 (S(6,18)=10・S(7,19)=5,264 など)"
- path: research/experiments/four-row-q6-subwall-census-20261205/output/pairverify_results.jsonl
  role: data
  note: "13 ペア (m=8×3・m=9×3・m=12×5・m=13×2・最多解 1,118 と 1 解ペアを含む) の解集合完全一致 (双方向差 0・全 set_equal true)"
- path: research/experiments/four-row-q6-subwall-census-20261205/output/safe_m11_s19.jsonl
  role: data
  note: "S(11,19) の構成別内訳 (4 構成: 14,302,754,261×2 + 13,930,636,470×2)"
- path: research/experiments/four-row-q6-subwall-census-20261205/checksums.txt
  role: manifest
  note: "実験 56 ファイルの sha256 + 非出版全解ダンプ 4 本の md5 と行数 (m=8: 159,464・m=9: 1,439,113・m=12: 253,718・m=13: 20,096 行・重複行なし)"
---

# q=6 4×m レベル別頻度表の完成 (サブウォール全数センサス)

## 命題・範囲

4×m 標準整数格子・q=6 (6点共円・共線で違反・行容量 5) における極大安全配置の
レベル別総数 N(m,Σ) について、Σ=μ(4,m) から壁 Σ=20 までの全レベル・m=6..13 の
全セルが確定した (新規 16 セル・いずれも有限全数センサス・unknown 0):

- m=6: N(15)=11,856・N(16)=5,230・N(17)=748・N(18)=10・N(19)=0
- m=7: N(16)=47,420・N(17)=67,652・N(18)=32,550・N(19)=4,112
- m=8: N(17)=204,524・N(18)=615,678・N(19)=538,512
- m=9: N(19)=5,109,138 / m=10: N(19)=9,077,776 (μ+3)
- m=12: N(19)=711,196 (μ+2) / m=13: N(19)=51,996 (μ+1)

これにより μ+2 族は全 m で閉鎖し (m=13 は壁 K1709・m≥14 で存在不可能)、
μ+1 列は m=6..13 で完結、μ+3..μ+7 列も完結した。
μ(4,14)=μ(4,15)=19 により m=14,15 にはサブウォールレベルが存在せず、
m≥16 では壁が μ レベル (K0302)。**サブウォール表は全 m で残りなし**。
レベル表全体の残る未計算セルは壁の N(15,20)・N(16,20) のみ。

## 現在の根拠と限界

- 根拠は有限全数センサス (computed・実験 README の表)。多段検証:
  (1) 既発表 21 セルの較正が全て厳密一致、(2) 独立 Python 全数センサス
  (異なる円構成・異なるアルゴリズム) が m=6・m=7 の全 15 レベルで N 完全一致、
  (3) 13 ペアの解集合完全一致 (m=8,9,12,13・最多解と 1 解ペア)、
  (4) 全解ダンプ 4 本の大域非重複、(5) m=12 perm0 再実行 byte-identical
  (ms 除く)、(6) 全走査 unknown 0。
- 完全性は公表 L4 (E特徴づけ) と公表円カタログに依拠。訂正は波及する。
- m=10 Σ=19 への pairverify は未実施 (全解ダンプがメモリ制限に抵触。
  較正隣接と m=9/m=12/m=13 の set-equality で担保)。
- 構造観察 (階段・m≤8 壁手前ピーク・μ+2 非単調) と影恒等式の否定的観察
  (N(Σ)=S(Σ)−(Σ+1)·S(Σ+1) は Σ=19 で不成立・avg addable ≈ 5.06) は
  有限観測であり全称主張ではない。
- N(15,20)・N(16,20) は未計算 (長期レーン)。N(16,20) は 4×16 の
  全極大安全配置総数に等しい。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・本結果は verdict を消費しない。
