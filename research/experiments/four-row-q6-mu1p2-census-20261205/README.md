# 4行・q=6 の μ+1 レベル m=12 と μ+2 レベル m=10,11 全数センサス: N(12,18)=12,328・N(10,18)=737,814・N(11,19)=3,636,670

作成: 2026-12-05。高速レーン。

4×m 標準整数格子・q=6（6石共円・共線禁止・行容量5）における
極大安全配置のレベル別全数センサスの続編。同日出版の
μ+1 センサス（four-row-q6-mu-plus-one-census-20261205・N(10,17)=17,020・
N(11,18)=101,776）の **m=12 セル** と、新レベル **μ+2（Σ=μ+2）の
m=10, 11** を実行した。使用した探索器・検証器は μ+1 実験と同一
（search_mu6_census.js・verify_mu6_census.py を本 dir に再録・バイト同一）。

## 主張（有限全列挙）

| m | Σ | レベル | 構成 | ペア | quickfail | 探索完了 | unknown | **解の総数 N** |
|---|---|---|---|---|---|---|---|---|
| 12 | 18 | μ+1 | 10 | 2,167,110 | 1,169,279 | 997,831 | 0 | **12,328** |
| 10 | 18 | μ+2 | 10 | 385,560 | 137,415 | 248,145 | 0 | **737,814** |
| 11 | 19 | μ+2 | 4 | 609,840 | 150,110 | 459,730 | 0 | **3,636,670** |

μ(4,12)=17（K1674）・μ(4,10)=16（K1676）・μ(4,11)=17（K1675）より
Σ=18/18/19 はそれぞれ μ+1/μ+2/μ+2。構成列挙は行下限なし
（全タプル [0,5]^4・行容量5）で μ+1 センサスと同じ完全性基準。
unknown=0 のため各レベルの極大安全配置はこの全数が全て
（E特徴づけ L4・公表円カタログに依拠）。

m=11 Σ=19 は単一実行だと解セットで JS ヒープ上限（512MB）を超えるため
PERM_FROM/PERM_TO で4構成を別プロセス実行（--max-old-space-size=1024）し
dump を連結（連結 md5 は output/determinism.json）。

## 構造観察（有限 m=10..12・レベル μ..μ+2）

1. **単一欠損行サイズ = Σ−15 則は μ+2 でも持続**: m=10 Σ=18 は
   732,932 件がサイズ 3 の単一欠損行、m=11 Σ=19 は全 3,636,670 件が
   サイズ 4 の単一欠損行（いずれも Σ−15）。
2. **2欠損行 regime は m=10 に局在（μ+1 でも μ+2 でも）**: m=10 Σ=18 は
   **4,882 件が2欠損行（サイズ {4,4}）**（(I,I) 1,972・(I,O) 2,328・
   (O,O) 582）。μ+1 の m=10 は 104 件（{3,4}）だったのに対し μ+2 では
   47倍に増える。m=11 Σ=19 は 0 件・m=12 Σ=18 も 0 件。
3. **N(m, μ+1) は m=11 でピーク**: 17,020 (m=10) → 101,776 (m=11) →
   **12,328 (m=12)** と非単調。μレベル（36/600/8）と同じ m=11 ピーク。
4. **外側行欠損の優勢は m とともに強まる**: 単一欠損行の位置は
   m=10 μ+2: 外側 411,372 vs 内側 321,560（1.28倍）・
   m=11 μ+2: 2,069,740 vs 1,566,930（1.32倍）・
   m=12 μ+1: 9,940 vs 2,388（**4.16倍**）。μ+1 の m=10 は 8,458 vs 8,458
   （対称）・m=11 は 1.04倍だったので、外側優勢は m の増加とともに
   拡大する傾向が3点で確認された。
5. **D2 対称配置（サイズ2オービット）**: m=10 Σ=18 は 7 個・
   m=11 Σ=19 は 41 個（stabilizer 2 の配置 82 件）・m=12 Σ=18 は 0 個。
   μ+1 では m=10: 0・m=11: 16・m=12: 0 だったので、m=11 でのみ出現する
   パターンが μ+2 でも再現（m=12 は μ+1・μ+2 とも 0 — μ+2 の m=12 は未実施）。

## 検証スタック（全 PASS）

1. **calib（Node+Python）**: 円カタログ census m=6..16 が公表値
   （17,24,35,46,61,76,95,114,137,162,191）と一致。
2. **controlW（Node+Python）**: 公表 μレベル witness 167 件を全件再発見。
3. **公表リスト較正**: 本ホストでの m=10 Σ=17・m=11 Σ=18 の再生成が
   μ+1 実験の公表 concat md5（9035a50d…/f33f9017…）と byte-identical
   （output/determinism.json）。
4. **fullperm（独立 Python・コード共有なし）**: 全構成の全ペアを掃引し
   Node センサスと解集合完全一致（両方向差 0・unknown 0）。
   m=12: 10/10 構成（2,167,110 ペア）・m=10 Σ=18: 10/10 構成（385,560 ペア）・
   m=11 Σ=19: 4 構成を i-レンジ分割で全カバー（p0: [0,330)・
   p1..p3: [0,462)・計 19 チャンク・609,840 ペア・チャンクごとに set equality・
   ペア数は C(11,fix0)×C(11,fix1) と一致）。
5. **geom（公表モード・カタログ不使用 Fraction）**: m=12 全 12,328 件が
   安全+極大。m=10 Σ=18・m=11 Σ=19 は head-2K 標本 2,000/2,000 件ずつ PASS。
6. **fastgeom（新規・全数幾何検証）**: 公表 geom モードと同じ from-scratch
   Fraction カタログ（≥6点円）を使う全数検証（安全性・極大性とも ≥6点円・
   行で十分なことの根拠はスクリプトヘッダ）。m=10 Σ=18: 737,814/737,814・
   m=11 Σ=19: 3,636,670/3,636,670・m=12: 12,328/12,328 すべて PASS。
   公表 geom モードとの較正: m=10 Σ=17（17,020 件・公表実験で全数 PASS 済み）
   ・m=12 Σ=18（全数・両モード PASS）・m=10/m=11 の head-2K（両モード PASS）。
7. **決定性**: 全 dump が再実行 byte-identical（m=12・m=10 は2走 + サンドボックス
   リセットを跨いだ再生成も同一 md5・m=11 は per-perm 再実行同一）。

## 範囲と限界

- 完全性は公表済み L4（E特徴づけ・一般 q で証明）と公表円カタログに依拠。
  両者の訂正は本結果に波及する。
- 構造観察は有限観測で一般 m・一般レベルへの全称主張ではない。
- **m=10 Σ=18（約90MB）と m=11 Σ=19（約400MB）の全解リストはサイズのため
  出版していない**（output/*.md5 と head 標本のみ）。同梱スクリプトで
  byte-identical に再生成可能（決定性節参照）。
- geom の m=10/m=11 は head-2K 標本（公表モード）+ 全数 fastgeom の構成。
  m=12 は公表モード全数。
- μ+2 は極大サイズ最小の量ではない。勝敗・Grundy を含まない。
  11×11 空盤の 19 roots は全時点 UNKNOWN・本結果は verdict を消費しない。
- repo 慣例の check.py/build.py は未実行（repo clone なし。生成領域は
  未編集・新規 K 項目と実験 dir のみ追加）。

## 再現

```bash
node scripts/search_mu6_census.js calib
node scripts/search_mu6_census.js controlW ../four-row-q6-bounds-m10-m15-20261204/output/witnesses_mu_level.jsonl
DUMP_WITNESS=output/census_m12_s18.jsonl node scripts/search_mu6_census.js census 12 18
for P in 0 1 2 3 4 5 6 7 8 9; do python3 scripts/verify_mu6_census.py fullperm 12 18 $P; done
python3 scripts/verify_mu6_census.py geom 12 output/census_m12_s18.jsonl
python3 scripts/verify_fast_geom.py 12 output/census_m12_s18.jsonl
DUMP_WITNESS=output/census_m10_s18.jsonl node scripts/search_mu6_census.js census 10 18
for P in 0 1 2 3 4 5 6 7 8 9; do python3 scripts/verify_mu6_census.py fullperm 10 18 $P; done
python3 scripts/verify_fast_geom.py 10 output/census_m10_s18.jsonl
for P in 0 1 2 3; do PERM_FROM=$P PERM_TO=$((P+1)) \
  DUMP_WITNESS=output/census_m11_s19_p$P.jsonl \
  node --max-old-space-size=1024 scripts/search_mu6_census.js census 11 19; done
# fullperm m=11 s=19: per-perm node dump を output/census_m11_s19.jsonl に
# 置いた作業 dir から i-レンジ分割で実行（i 範囲は output/fullperm_m11_s19_*.json 参照）
python3 scripts/verify_fast_geom.py 11 output/census_m11_s19.jsonl
python3 scripts/analyze_mu6_levels.py 12 18
node scripts/analyze_d2_node.js 11 output/census_m11_s19.jsonl
```

## ファイル

- `scripts/search_mu6_census.js`・`scripts/verify_mu6_census.py` —
  μ+1 実験とバイト同一の本体・独立実装（再録）
- `scripts/verify_fast_geom.py` — 全数幾何検証（fastgeom・新規）
- `scripts/analyze_mu6_levels.py` — プロファイル・欠損・D2 解析（analyze_mu6p1.py の一般化）
- `scripts/analyze_d2_node.js` — 大規模リスト用ストリーミング D2 解析（m=11 s=19 用）
- `output/census_m12_s18.json` / `.jsonl` — m=12 Σ=18 統計と全解 12,328 件
- `output/census_m10_s18.json` / `.jsonl.md5` / `sample_m10_s18_head50.jsonl` —
  m=10 Σ=18 統計と md5・標本（全解 737,814 件は再生成で検証）
- `output/census_m11_s19_p0..3.json` / `m11_s19_perm_md5.txt` /
  `sample_m11_s19_head2k.jsonl` — m=11 Σ=19 per-perm 統計と md5・標本
- `output/census_m12_s18.err`・`census_m10_s18.err` — per-perm 実行 log
  （ペア・quickfail・searched・unknown・解数・所要 ms）
- `output/census_m10_s17.json`・`geom_m10_s17.json` — μ+1 実験 m=10 Σ=17 の
  較正再生成（公表 concat md5 と byte-identical・determinism.json 参照）
- `output/fullperm_m12_s18_p*.json`（10）・`fullperm_m10_s18_p*.json`（10）・
  `fullperm_m11_s19_p*_i*.json`（19）— 独立実装による全ペア掃引（全 PASS）
- `output/geom_m12_s18.json`・`geom_m10_s18_head2k.json`・`geom_m11_s19_head2k.json`・
  `fastgeom_m10_s18.json`・`fastgeom_m11_s19.json`・`fastgeom_m12_s18.json` — 幾何検証
- `output/analyze_m12_s18.txt`・`analyze_m10_s18.txt`・`analyze_m11_s19.json` — 構造解析
- `output/determinism.json` — 決定性記録（md5・再走・リセット再現・公表較正）
- `output/calib_node.json`・`calib_py.json`・`controlW_node.json`・`controlW_py.json`
- `output/checksums.txt` — 本体出力の md5

## 11×11 との接続

なし（固定幅4行のレベル別国勢調査が主価値）。2欠損行 regime の
m=10 局在・外側行欠損優勢の m 依存性は、汎用枝刈りの設計資料として
11×11 側に転用可能な有限観測。
