---
id: K1698
title: "4×m・q=6 盤の μ+1 レベル（Σ=μ+1）極大安全配置の全数センサス m=10,11: N(10,17)=17,020・N(11,18)=101,776 — 行下限なし全タプル構成の全解収集（1,482,480 ペア・unknown 0）。単一欠損行サイズ Σ−15 則は持続、2欠損行 regime は m=10 のみ（104 件）、D2 対称配置は m=11 に再出現（16 オービット）、欠損行位置は外側優勢に逆転"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-q6-mu-plus-one-census-20261205/
topics: [rectangles, maximal-safe, variants]
aliases: [mu plus one four-row q6 census, μ+1 レベル センサス 4行 q6, N(10,17), N(11,18)]
relations:
- type: extends
  target: K1662
  note: "同日出版の q=6 μレベル全数センサス（m=6..15・10,066 件）の隣接レベル拡張。μレベルの構造観察（単一欠損行サイズ μ−15 則・D2 対称配置なし・欠損行位置の非対称）の Σ=μ+1 での検証"
- type: related
  target: K1677
  note: "q=7 μ+1 レベルセンサス（N(10,22)=10,316・N(11,23)=23,498）の q=6 対応。2欠損行/外側行欠損の出現パターンが m=10/m=11 で同型"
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
status: computed
---

# q=6 μ+1 レベル全数センサス（4×10 Σ=17・4×11 Σ=18）

## 主張

4×m 標準整数格子・q=6（6点共円・共線で違反・行容量5）における
Σ=μ(4,m)+1 の極大安全配置の総数は **N(10,17)=17,020**・
**N(11,18)=101,776**（μ(4,10)=16・μ(4,11)=17 は既確定・K1675/K1676）。

1. **全数性**: 行下限なしの全タプル構成 (a0,..,a3)∈[0,5]^4
   （m=10: 20 構成・m=11: 10 構成）を、プロファイルの2最小行を固定し
   残る2行を充填する2固定行探索で全走査（524,160+958,320 ペア・
   quickfail/探索完了の全分類・**unknown 0**）。全解は placed マスクで
   重複排除して収集。E特徴づけ（L4・公表済み証明）により、
   Σ=μ+1 の極大安全配置はこの集合が全て。
2. **独立検証**: Python 独立実装（コード共有なし・Fraction 外接円
   カタログから自前構築）が全 30 構成の全ペアを掃引し Node センサスと
   解集合完全一致（両方向差 0）・カタログ不使用幾何検証が全 118,796 件
   を安全+極大と判定・決定性再実行 byte-identical。

## 構造観察（有限 m=10, 11）

- 単一欠損行サイズ = Σ−15 則は μ+1 で持続（m=11 は全件サイズ 3 の
  単一欠損行）。m=10 は 16,916 件がサイズ 2 の単一欠損 + **104 件が
  2欠損行（サイズ {3,4}）**で、2欠損行 regime は m=10 に局在
  （m=11 には 1 件もない）。
- 外側行欠損が μ+1 で大勢（m=11: 外側 51,880 vs 内側 49,896。
  μレベルは内側 204 vs 外側 96 で優劣が逆）。
- D2 対称配置が m=11 に再出現（サイズ2オービット 16 個・μレベル
  m=10..15 は 0 個）。m=10 は全 4,255 オービットがサイズ4。

## 範囲と限界

- 完全性は公表済み L4（E特徴づけ・一般 q で証明）と q48_q6_exclusion
  系の公表円カタログ（≥6点円・m=10: 61・m=11: 76）に依拠。
- 構造観察は m=10,11 の有限観測で一般 m への全称主張ではない。
- m=12 Σ=18 は未実施（ペア規模が約2倍・次回候補）。
- μ+1 は極大サイズ最小の量ではなく勝敗・Grundy を含まない。
  11×11 との接続なし。
