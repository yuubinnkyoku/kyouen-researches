---
id: K1700
title: "4×m・q=6 盤のレベル別全数センサスの隙間埋め: μ+1 m=7,8,9（N(7,14)=1,324・N(8,15)=1,588・N(9,17)=84,210）と μ+2 m=6..9（N(6,14)=7,066・N(7,15)=11,474・N(8,16)=24,466・N(9,18)=1,198,152）— いずれも行下限なし全タプル構成・unknown 0。μ+1 列は m=6..12 で完結、μ+2 列は m=6..11 で完結。外側行欠損優勢の m×レベル2次元パターン（m=9 は μ+1→μ+2 で逆転・m=8 は例外で内側優勢）、4欠損行 regime の初出現（m=8 Σ=16 の (4,4,4,4) 10 件）、空行を含む極大は内側行のみ、H鏡映不変配置は全10セルで 0 件。μ+2 m=10,11 の二ホスト byte-identical 再現も同梱"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/
topics: [rectangles, maximal-safe, variants]
aliases: [mu plus one mu plus two four-row q6 census m6-m9, μ+1/μ+2 レベル センサス 4行 q6 m=6..9, N(7,14), N(8,15), N(9,17), N(6,14), N(7,15), N(8,16), N(9,18)]
relations:
- type: extends
  target: K1699
  note: "μ+2 レベルセンサス（N(10,18)=737,814・N(11,19)=3,636,670）の m=6..9 への拡張。本ホストは m=10,11 も並走セッションと独立に全走査し全解リスト md5 が出版値と byte-identical（二ホスト再現・second_host_vs_k1699.json）"
- type: extends
  target: K1698
  note: "μ+1 レベルセンサス（m=10..12）の m=7,8,9 セル埋め。μ+1 列は m=6..12 で完結（m=6 は K1662 ヒストグラムの 1,372 を再現・較正）"
- type: extends
  target: K1662
  note: "μ(4,m) 表（12,13,14,16,16,17,17,18,19,19）の上のレベルの全数。μレベル→μ+1→μ+2 の3レベル頻度遷移が m=6..11 で揃った"
- type: related
  target: K1677
  note: "q=7 の行下限なし全タプル構成センサス手法の q=6 への適用系譜（μ+1 実験とバイト同一スクリプト）"
artifacts:
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/README.md
  role: proof
  note: "主張・レベル間軌道表・構造観察・検証スタック（fullperm 307+20 構成・fullperm_digest 3 セル・geom 全数 131,500 件+標本・決定性 13 dump・大域非重複・二ホスト再現）・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s18.json
  role: data
  note: "μ+2 最大新規セル m=9 Σ=18 全 10 構成の走査統計（137,592 ペア・unknown 0・解 1,198,152）"
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.json
  role: data
  note: "μ+1 m=9 Σ=17 全 20 構成の走査統計（208,656 ペア・unknown 0・解 84,210）"
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m9_s17.jsonl
  role: data
  note: "μ+1 m=9 全解リスト 84,210 件（part00..07・cat 連結で md5 09e5ebbc 復元）"
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/census_m8_s16.jsonl
  role: data
  note: "μ+2 m=8 全解リスト 24,466 件（part00..02・連結 md5 b737dc42）・4欠損行 (4,4,4,4) 10 件を含む"
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/checksums.txt
  role: data
  note: "全解リスト（非出版の m=9 Σ=18 約144MB・m=10,11 μ+2 を含む）の md5・バイト数・行数"
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/second_host_vs_k1699.json
  role: verifier
  note: "μ+2 m=10,11 の二ホスト再現記録（全解リスト md5 が K1699 出版値と byte-identical・構造数値も全一致）"
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/fullperm_digest_m9_s18/perm0..9.json
  role: verifier
  note: "独立 Python ペア単位 digest 再センサス m=9 Σ=18（10/10 構成・1,198,152 解・不一致 0）"
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/determinism.json
  role: verifier
  note: "決定性記録（13 dump が2走 byte-identical）"
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/output/d2_orbit_stats_mu2.json
  role: verifier
  note: "D2 orbit-stabilizer 計数（μ+2 m=6..9・m≤8 は陽オービット構築と一致・fixedH=0 全セル）"
- path: research/experiments/four-row-q6-mu1p2-census-m6-m9-20261205/scripts/verify_mu6p2_digest.py
  role: verifier
  note: "大規模セル用ペア単位 digest 独立再センサス（新規・fullperm_digest/nodedigest/spotcheck）"
status: computed
---

# q=6 μ+1 m=7,8,9・μ+2 m=6..9 全数センサス

## 主張

4×m 標準整数格子・q=6（6点共円・共線で違反・行容量5）における
極大安全配置の総数は、μ+1 レベル（Σ=μ(4,m)+1）で
**N(7,14)=1,324**・**N(8,15)=1,588**・**N(9,17)=84,210**、
μ+2 レベル（Σ=μ(4,m)+2）で **N(6,14)=7,066**・
**N(7,15)=11,474**・**N(8,16)=24,466**・**N(9,18)=1,198,152**
（μ(4,6..9)=12,13,14,16 は既確定・K1662 系）。

1. **全数性**: 行下限なしの全タプル構成 (a0,..,a3)∈[0,5]^4 を、
   プロファイルの2最小行を固定し残る2行を充填する2固定行探索で
   全走査（計 710,478 ペア・quickfail/探索完了の全分類・
   **unknown 0**）。E特徴づけ（L4・公表済み証明）により各セルの
   極大安全配置はこの集合が全て。m=6 Σ=13 は公表値 1,372 を再現。
2. **独立検証**: Python 独立実装（コード共有なし）が μ+1・μ+2 の
   m=6..8 全 307 構成と μ+1 m=9 全 20 構成で全ペアを掃引し Node
   センサスと解集合完全一致・μ+2 m=9..11 はペア単位 digest 再
   センサス（1,198,152+737,814+3,636,670 解・不一致 0・180 ペアの
   厳密集合対照も一致）・geom は 131,500 件全数 + 約 60,000 件標本
   PASS・全解の大域非重複（sort -u で行数一致）・13 dump の決定性
   byte-identical。

## 構造観察（有限観測）

- **外側行欠損優勢の2次元パターン**: 単一欠損行の外側/内側比は
  m=9 で μ+1 0.84倍 → μ+2 1.19倍（逆転）、m=10 で 1.00 → 1.28、
  m=11 で 1.04 → 1.32、m=12 で μ+1 4.16（mu1p2 実験）。レベルを
  上げるほど・m を大きくするほど外側優勢が強まる（m≥9）。
  **m=8 は例外**（μ+2 で内側優勢 0.27倍）。
- **多欠損行 regime は Σ の算術的支配を受ける**: Σ=17 には3欠損行
  146 件（m=9 μ+1）・Σ=18 には出現不可能、m=8 Σ=16 で
  **4欠損行 (4,4,4,4) 10 件が初出現**、m=6 Σ=14 で4欠損行 1,124 件。
- **空行を含む極大安全配置は内側行のみ**（m=6,7 の両レベルで
  内側空行系 120 件・外側空行系は全セル 0 件）。
- **D2 の H鏡映不変配置は全10セル（μ+1 m=6..9・μ+2 m=6..11）で
  0 件**（fixedH=0・サイズ2オービットは μ+1 m=7: 22・m=9: 27・
  μ+2 m=6: 9・m=7: 19・m=8: 19・m=9: 230・m=10: 7・m=11: 41・
  いずれも V系または R系）。
- **μ+1 列の非単調性**: 1,372 → 1,324 → 1,588 → 84,210 →
  17,020 → 101,776 → 12,328（m=6..12・m=7 極小・m=11 極大）。

## 範囲と限界

- 完全性は公表済み L4（E特徴づけ）と公表円カタログ（≥6点円）に
  依拠。両者の訂正は本結果に波及する。
- **m=9 Σ=18 の全解リスト（約144MB）と m=10,11 μ+2 のリストは
  サイズのため出版していない**（md5 のみ・同梱スクリプトで
  byte-identical 再生成可。m=10,11 は K1699 出版済みで同一バイト）。
- 構造観察は有限観測で一般 m・一般レベルへの全称主張ではない。
- μ+2 の m=12 は未実施（次回候補・解セットが大きく per-perm +
  i 分割またはストリーミング dump が必要）。
- μ+1/μ+2 は極大サイズ最小の量ではない。勝敗・Grundy を含まない。
  11×11 空盤の 19 roots は全時点 UNKNOWN・本結果は verdict を
  消費しない。
