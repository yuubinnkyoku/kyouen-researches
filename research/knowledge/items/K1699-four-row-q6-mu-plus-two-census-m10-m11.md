---
id: K1699
title: "4×m・q=6 盤の μ+2 レベル（Σ=μ+2）極大安全配置の全数センサス m=10,11: N(10,18)=737,814・N(11,19)=3,636,670 — 行下限なし全タプル構成・995,400 ペア・unknown 0。単一欠損行サイズ Σ−15 則は μ+2 でも持続、2欠損行 regime は m=10 のみ（4,882 件・μ+1 の 104 件の47倍・サイズ {4,4}）、D2 サイズ2オービットは m=10: 7・m=11: 41、外側行欠損優勢（1.28/1.32 倍）"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-q6-mu1p2-census-20261205/
topics: [rectangles, maximal-safe, variants]
aliases: [mu plus two four-row q6 census, μ+2 レベル センサス 4行 q6, N(10,18), N(11,19)]
relations:
- type: extends
  target: K1698
  note: "μ+1 レベルセンサス（N(10,17)=17,020・N(11,18)=101,776・N(12,18)=12,328）の隣接レベル拡張。同一実験・同一探索器・バイト同一スクリプト。2欠損行 regime の m=10 局在・D2 の m=11 局在が μ+2 でも再現"
- type: extends
  target: K1662
  note: "μ(4,10)=16・μ(4,11)=17（K1676/K1675）の上のレベルの全数。μレベル→μ+1→μ+2 で3レベルの頻度遷移が m=10,11 で揃った"
- type: related
  target: K1677
  note: "q=7 の行下限なし全タプル構成センサス手法の q=6 μ+2 適用"
artifacts:
- path: research/experiments/four-row-q6-mu1p2-census-20261205/README.md
  role: proof
  note: "主張・構造観察・検証スタック（fullperm 14/14 構成・fastgeom 全数 737,814+3,636,670 PASS・geom head-2K・決定性）・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m10_s18.json
  role: data
  note: "m=10 Σ=18 全 10 構成の走査統計（385,560 ペア・unknown 0・解 737,814）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m10_s18.jsonl.md5
  role: data
  note: "m=10 全解リスト 737,814 件の md5（a4a88050b2ee8b4747f313dcf0bb3997）・約90MBのため本体は非出版・同梱スクリプトで byte-identical 再生成可"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/census_m11_s19_p0.json
  role: data
  note: "m=11 Σ=19 構成0の走査統計（per-perm 実行・メモリ上限のため4構成を別プロセスで走査）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/m11_s19_perm_md5.txt
  role: data
  note: "m=11 全解リスト 3,636,670 件（4構成の連結・約400MB）の per-perm md5（連結 md5 e52494bc7e811f1b0fe9639122f9d805）・本体は非出版"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/sample_m10_s18_head50.jsonl
  role: data
  note: "m=10 Σ=18 全解リストの head-50 標本（再生成照合用）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/sample_m10_s18_head2k.jsonl
  role: data
  note: "m=10 Σ=18 全解リストの head-2K 標本（geom 公表モード検証 2,000/2,000 PASS）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/sample_m11_s19_head2k.jsonl
  role: data
  note: "m=11 Σ=19 全解リストの head-2K 標本（geom 公表モード検証 2,000/2,000 PASS）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/fastgeom_m10_s18.json
  role: verifier
  note: "全数幾何検証（カタログ不使用 Fraction・≥6点円）: 737,814/737,814 PASS"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/fastgeom_m11_s19.json
  role: verifier
  note: "全数幾何検証: 3,636,670/3,636,670 PASS"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m10_s18_p0..9.json
  role: verifier
  note: "独立 Python 全ペア掃引 m=10（10/10 構成・385,560 ペア・Node センサスと解集合完全一致）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/fullperm_m11_s19_p*_i*.json
  role: verifier
  note: "独立 Python 全ペア掃引 m=11（4構成を i-レンジ分割19チャンクで全カバー・609,840 ペア・チャンクごと set equality）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/output/determinism.json
  role: verifier
  note: "決定性記録（2走 byte-identical・サンドボックスリセット跨ぎ同一 md5・μ+1 公表リスト較正再現）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/scripts/search_mu6_census.js
  role: verifier
  note: "Node センサス（μ+1 実験とバイト同一・PERM_FROM/PERM_TO 環境変数で構成分割実行）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/scripts/verify_mu6_census.py
  role: verifier
  note: "独立 Python 実装（μ+1 実験とバイト同一・fullperm/geom）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/scripts/verify_fast_geom.py
  role: verifier
  note: "全数幾何検証（fastgeom・新規・ストリーミング）"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/scripts/analyze_mu6_levels.py
  role: verifier
  note: "プロファイル・欠損行位置・2欠損行 regime の解析"
- path: research/experiments/four-row-q6-mu1p2-census-20261205/scripts/analyze_d2_node.js
  role: verifier
  note: "大規模リスト用ストリーミング D2 オービット解析（m=11 s=19 の 3,636,670 件）"
status: computed
---

# q=6 μ+2 レベル全数センサス（4×10 Σ=18・4×11 Σ=19）

## 主張

4×m 標準整数格子・q=6（6点共円・共線で違反・行容量5）における
Σ=μ(4,m)+2 の極大安全配置の総数は **N(10,18)=737,814**・
**N(11,19)=3,636,670**（μ(4,10)=16・μ(4,11)=17 は既確定・K1676/K1675）。

1. **全数性**: 行下限なしの全タプル構成 (a0,..,a3)∈[0,5]^4
   （m=10: 10 構成・m=11: 4 構成）を、プロファイルの2最小行を固定し
   残る2行を充填する2固定行探索で全走査（385,560+609,840 ペア・
   quickfail/探索完了の全分類・**unknown 0**）。全解は placed マスクで
   重複排除して収集。E特徴づけ（L4・公表済み証明）により、
   Σ=μ+2 の極大安全配置はこの集合が全て。
   m=11 は解セットが JS ヒープ上限（512MB）を超えるため
   PERM_FROM/PERM_TO で4構成を別プロセス実行（--max-old-space-size=1024）
   し dump を連結（連結 md5 e52494bc7e811f1b0fe9639122f9d805）。
2. **独立検証**: Python 独立実装（コード共有なし）が全 14 構成の全ペアを
   掃引し Node センサスと解集合完全一致（m=11 は i-レンジ分割19チャンク
   で全カバー・チャンクごと set equality・ペア数は C(11,fix0)×C(11,fix1)
   と機械照合）・fastgeom（カタログ不使用 Fraction・新規）が全
   737,814+3,636,670 件を安全+極大と判定・geom 公表モードは head-2K
   標本 2,000/2,000 件ずつ PASS・決定性再実行 byte-identical
   （m=10 はサンドボックスリセット跨ぎで同一 md5）。

## 構造観察（有限 m=10,11・レベル μ+2）

- 単一欠損行サイズ = Σ−15 則は μ+2 でも持続: m=10 は 732,932 件が
  サイズ 3・m=11 は全 3,636,670 件がサイズ 4 の単一欠損行。
- **2欠損行 regime は m=10 に局在（μ+1 と同じ）**: m=10 は 4,882 件が
  2欠損行（サイズ {4,4}・(I,I) 1,972・(I,O) 2,328・(O,O) 582）。
  μ+1 の 104 件（{3,4}）から47倍に増える。m=11 は 0 件。
- 外側行欠損優勢: m=10 は外側 411,372 vs 内側 321,560（1.28倍）・
  m=11 は外側 2,069,740 vs 内側 1,566,930（1.32倍）。
- D2 サイズ2オービット（対称配置）: m=10 は 7 個・m=11 は 41 個
  （stabilizer-2 の配置 82 件）。μ+1 では m=10: 0・m=11: 16 だったので
  m=11 でのみ出現するパターンが μ+2 でも再現（ただし m=10 にも
  少数出現）。
- レベル間の頻度遷移（m=10）: μレベル 36 → μ+1 17,020 → μ+2 737,814。
  m=11: 600 → 101,776 → 3,636,670。レベルを1つ上げると約40〜60倍。

## 範囲と限界

- 完全性は公表済み L4（E特徴づけ・一般 q で証明）と公表円カタログ
  （≥6点円・m=10: 61・m=11: 76）に依拠。
- **m=10（約90MB）と m=11（約400MB）の全解リストはサイズのため
  出版していない**（md5 と head 標本のみ。同梱スクリプトで
  byte-identical に再生成可能・決定性は determinism.json）。
- 構造観察は有限観測で一般 m・一般レベルへの全称主張ではない。
  μ+2 の m=12 は未実施（次回候補）。
- μ+2 は極大サイズ最小の量ではない。勝敗・Grundy を含まない。
  11×11 空盤の 19 roots は全時点 UNKNOWN・本結果は verdict を消費しない。
