---
id: K1698
title: "4×m・q=6 盤の μ+1 レベル（Σ=μ+1）極大安全配置の全数センサス m=10,11,12: N(10,17)=17,020・N(11,18)=101,776・N(12,18)=12,328 — 行下限なし全タプル構成の全解収集（3,649,590 ペア・unknown 0）。単一欠損行サイズ Σ−15 則は持続、2欠損行 regime は m=10 のみ（104 件）、D2 対称配置は m=11 のみ（16 オービット）、N(m,μ+1) は m=11 ピーク（μレベルと同型の非単調）、欠損行位置の外側優勢は m とともに拡大（m=12 で 4.16 倍）"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-q6-mu-plus-one-census-20261205/
topics: [rectangles, maximal-safe, variants]
aliases: [mu plus one four-row q6 census, μ+1 レベル センサス 4行 q6, N(10,17), N(11,18), N(12,18)]
relations:
- type: extends
  target: K1662
  note: "同日出版の q=6 μレベル全数センサス（m=6..15・10,066 件）の隣接レベル拡張。μレベルの構造観察（単一欠損行サイズ μ−15 則・D2 対称配置なし・欠損行位置の非対称）の Σ=μ+1 での検証"
- type: related
  target: K1677
  note: "q=7 μ+1 レベルセンサス（N(10,22)=10,316・N(11,23)=23,498）の q=6 対応。2欠損行/外側行欠損の出現パターンが m=10/m=11 で同型"
- type: related
  target: K1699
  note: "同一実験（four-row-q6-mu1p2-census-20261205）で実行した μ+2 レベル（Σ=μ+2）センサス m=10,11（N(10,18)=737,814・N(11,19)=3,636,670）。2欠損行 regime の m=10 局在・D2 の m=11 局在が μ+2 でも再現"
artifacts:
- path: research/experiments/four-row-q6-mu-plus-one-census-20261205/README.md
  role: proof
  note: "主張・行下限なし構成列挙の手法・検証スタック（fullperm 30/30 構成・geom 118,796 件・controlW・calib・決定性）・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m10_s17.json
  role: data
  note: "m=10 Σ=17 全 20 構成の走査統計（524,160 ペア・unknown 0・解 17,020）"
- path: research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.json
  role: data
  note: "m=11 Σ=18 全 10 構成の走査統計（958,320 ペア・unknown 0・解 101,776）"
- path: research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m10_s17.jsonl
  role: data
  note: "m=10 全解リスト 17,020 件（part1/2）"
- path: research/experiments/four-row-q6-mu-plus-one-census-20261205/output/census_m11_s18.jsonl
  role: data
  note: "m=11 全解リスト 101,776 件（part1..8・cat 連結で md5 復元）"
- path: research/experiments/four-row-q6-mu-plus-one-census-20261205/scripts/search_mu6_census.js
  role: verifier
  note: "Node センサス（search_mu410.js〔K1676〕の q=6 探索核心 + q=7 μ+1 センサスの census 機構・calib/controlW/control10/control10z/census モード）"
- path: research/experiments/four-row-q6-mu-plus-one-census-20261205/scripts/verify_mu6_census.py
  role: verifier
  note: "独立 Python 実装（census_stage2.py の q=6 移植・コード共有なし・census/controlW/fullperm/geom）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/README.md
  role: proof
  note: "m=12 セルの追試（2026-12-05 第2セッション）: 主張・構造観察（N(m,μ+1) の m=11 ピーク・外側優勢の m 依存性）・検証スタック（fullperm 10/10 構成・fastgeom 全数 12,328/12,328・決定性はサンドボックスリセット跨ぎで同一 md5）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m12_s18.json
  role: data
  note: "m=12 Σ=18 全 10 構成の走査統計（2,167,110 ペア・unknown 0・解 12,328）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m12_s18.jsonl
  role: data
  note: "m=12 全解リスト 12,328 件（md5 838ffa719977005ad1e79cba771ecb77）"
status: computed
---

# q=6 μ+1 レベル全数センサス（4×10 Σ=17・4×11 Σ=18・4×12 Σ=18）

## 主張

4×m 標準整数格子・q=6（6点共円・共線で違反・行容量5）における
Σ=μ(4,m)+1 の極大安全配置の総数は **N(10,17)=17,020**・
**N(11,18)=101,776**・**N(12,18)=12,328**
（μ(4,10)=16・μ(4,11)=17・μ(4,12)=17 は既確定・K1675/K1676/K1674）。
m=10,11 は初回実験（four-row-q6-mu-plus-one-census-20261205）・
m=12 は追試（four-row-q6-mu1p2-census-20261205・同一探索器・
バイト同一スクリプト）による。

1. **全数性**: 行下限なしの全タプル構成 (a0,..,a3)∈[0,5]^4
   （m=10: 20 構成・m=11: 10 構成・m=12: 10 構成）を、プロファイルの
   2最小行を固定し残る2行を充填する2固定行探索で全走査
   （524,160+958,320+2,167,110 ペア・quickfail/探索完了の全分類・
   **unknown 0**）。全解は placed マスクで重複排除して収集。
   E特徴づけ（L4・公表済み証明）により、Σ=μ+1 の極大安全配置は
   この集合が全て。
2. **独立検証**: Python 独立実装（コード共有なし・Fraction 外接円
   カタログから自前構築）が全 30+10 構成の全ペアを掃引し Node センサスと
   解集合完全一致（両方向差 0）・カタログ不使用幾何検証が全 118,796 件
   （m=10,11）+ 全 12,328 件（m=12・公表 geom モード）を安全+極大と判定・
   fastgeom（全数幾何検証・新規）が m=12 全 12,328 件 PASS・
   決定性再実行 byte-identical（m=12 はサンドボックスリセット跨ぎで
   同一 md5）。

## 構造観察（有限 m=10..12・レベル μ+1）

- 単一欠損行サイズ = Σ−15 則は持続（m=11 は全件サイズ 3・m=12 は
  全件サイズ 3 の単一欠損行）。m=10 は 16,916 件がサイズ 2 の単一欠損 +
  **104 件が 2欠損行（サイズ {3,4}）**で、2欠損行 regime は m=10 に局在
  （m=11・m=12 には 1 件もない）。
- **N(m,μ+1) は非単調で m=11 にピーク**: 17,020 (m=10) → 101,776 (m=11)
  → 12,328 (m=12)。μレベル（36/600/8）と同じ m=11 ピーク。
- **外側行欠損の優勢は m とともに拡大**: m=10 は 8,458 vs 8,458
  （対称）→ m=11 は外側 51,880 vs 内側 49,896（1.04 倍）→ m=12 は
  外側 9,940 vs 内側 2,388（**4.16 倍**）。μレベル（m=10..15）では
  内側 204 vs 外側 96 で優劣が逆だったのと対照的。
- D2 対称配置は m=11 のみ（サイズ2オービット 16 個・m=10/m=12 は 0 個。
  μレベル m=10..15 は 0 個）。m=10 は全 4,255 オービットがサイズ4。

## 範囲と限界

- 完全性は公表済み L4（E特徴づけ・一般 q で証明）と q48_q6_exclusion
  系の公表円カタログ（≥6点円・m=10: 61・m=11: 76・m=12: 95）に依拠。
- 構造観察は m=10..12 の有限観測で一般 m への全称主張ではない。
- m=13 Σ=19（μ+1）は未実施（次回候補）。μ+2 レベルは K1699
  （m=10,11 実施済み・m=12 未実施）。
- μ+1 は極大サイズ最小の量ではなく勝敗・Grundy を含まない。
  11×11 との接続なし。
