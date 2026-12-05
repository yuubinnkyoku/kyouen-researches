# 4行・q=6 の μ+1 レベル m=7,8,9 と μ+2 レベル m=6..9 全数センサス: N(7,14)=1,324・N(8,15)=1,588・N(9,17)=84,210・N(6,14)=7,066・N(7,15)=11,474・N(8,16)=24,466・N(9,18)=1,198,152

作成: 2026-12-05。高速レーン。

4×m 標準整数格子・q=6（6石共円・共線禁止・行容量5）における
極大安全配置のレベル別全数センサスの続編。同日出版の
μ+1 センサス m=10..12（four-row-q6-mu-plus-one-census-20261205・
four-row-q6-mu1p2-census-20261205）と μ+2 センサス m=10,11
（four-row-q6-mu1p2-census-20261205・K1699）の隙間セルを埋める。
使用した探索器・検証器は μ+1 実験とバイト同一
（search_mu6_census.js・verify_mu6_census.py を本 dir に再録）。

## 主張（有限全列挙）

| m | Σ | レベル | 構成 | ペア | quickfail | 探索完了 | unknown | **解の総数 N** |
|---|---|---|---|---|---|---|---|---|
| 7 | 14 | μ+1 | 80 | 41,776 | 26,231 | 15,545 | 0 | **1,324** |
| 8 | 15 | μ+1 | 56 | 102,592 | 58,076 | 44,516 | 0 | **1,588** |
| 9 | 17 | μ+1 | 20 | 208,656 | 87,915 | 120,741 | 0 | **84,210** |
| 6 | 14 | μ+2 | 80 | 16,150 | 7,025 | 9,125 | 0 | **7,066** |
| 7 | 15 | μ+2 | 56 | 40,264 | 20,403 | 19,861 | 0 | **11,474** |
| 8 | 16 | μ+2 | 35 | 96,068 | 39,570 | 56,498 | 0 | **24,466** |
| 9 | 18 | μ+2 | 10 | 137,592 | 41,754 | 95,838 | 0 | **1,198,152** |

μ(4,6..9)=12,13,14,16（K1662 系）より各 Σ は上表のレベル。
構成列挙は行下限なし（全タプル [0,5]^4・行容量5）で μ+1 センサスと
同じ完全性基準。unknown=0 のため各セルの極大安全配置はこの全数が
全て（E特徴づけ L4・公表円カタログに依拠）。

較正: m=6 Σ=13（μ+1）は公表ヒストグラム（K1662・
result_q6_m6_s13.json {12:12, 13:1372}）の 1,372 を本実装で再現。

**m=10 Σ=18・m=11 Σ=19（μ+2）は本ホストでも独立に全走査したが、
同日の並走セッションが先に出版済み（K1699）のため本実験では
再主張しない。** 全解リストの md5 が出版値と byte-identical である
ことを確認した（output/second_host_vs_k1699.json・二ホスト再現）。

## レベル間軌道（q=6・既知セル全体）

| m | μ | μ+1 | μ+2 |
|---|---|---|---|
| 6 | 12 | 1,372 | **7,066** |
| 7 | 52 | **1,324** | **11,474** |
| 8 | 16 | **1,588** | **24,466** |
| 9 | 1,386 | **84,210** | **1,198,152** |
| 10 | 36 | 17,020 | 737,814 |
| 11 | 600 | 101,776 | 3,636,670 |
| 12 | 8 | 12,328 | 未実施 |

（太字=本実験の新規セル。μ 列は μレベルセンサス、μ+1 の m=10..12 は
K1698/mu1p2 実験、μ+2 の m=10,11 は K1699 による。）
これで **μ+1 列は m=6..12 で完結**、μ+2 列は m=6..11 で完結。

## 構造観察（有限観測）

1. **外側行欠損優勢の m×レベル2次元パターン**: 単一欠損行の位置は
   - m=9: μ+1 内側優勢（外 31,112 vs 内 37,062 = 0.84倍）→ μ+2 外側優勢
     （外 592,484 vs 内 495,672 = 1.19倍）で **m=9 では μ+1→μ+2 の
     間で逆転**。
   - m=10: μ+1 対称（8,458 vs 8,458）→ μ+2 1.28倍。
   - m=11: μ+1 1.04倍 → μ+2 1.32倍。
   - m=12: μ+1 4.16倍（mu1p2 実験）。
   m を固定するとレベルを上げるほど外側優勢が強まり、レベルを固定
   すると m が大きいほど外側優勢が強まる（m≥9）。**m=8 はこの傾向の
   例外**: μ+2 で内側優勢（外 836 vs 内 3,120 = 0.27倍）。
2. **多欠損行 regime の出現・消滅は算術的に支配**: Σ=17（m=9 μ+1）
   には3欠損行 146 件・2欠損行 15,890 件が出現するが、Σ=18（m=9 μ+2）
   では3欠損行は算術的に不可能で 2欠損行 109,996 件（N の 9.2%）。
   m=8 μ+2（Σ=16）では **4欠損行 10 件（プロファイル (4,4,4,4)）**
   が初出現。m=6 μ+2 では4欠損行 1,124 件・3欠損行 4,300 件。
3. **空行（0石行）を含む極大安全配置は内側行のみ**: m=7 μ+2 の
   (5,0,5,5)/(5,5,0,5) 計 56 件・m=6 μ+2 の内側空行系 64 件・
   m=7,8 μ+1 にも少数。**外側行を空にした構成は全セルで 0 件**
   （m=6,7 の両レベルで (0,*,*,*)/( *,*,*,0) 系は全て 0）。
4. **D2 対称配置（サイズ2オービット）と対称種別**: μ+1 は
   m=6: 0・m=7: 22（V系9+R系13）・m=8: 0・m=9: 27（V系）。
   μ+2 は m=6: 9（R系）・m=7: 19（V系）・m=8: 19（R系）・
   m=9: 230（V系94+R系136）・m=10: 7（R系）・m=11: 41（V系）。
   **H鏡映不変（行0=行3・行1=行2 が同一列集合）の配置は
   全10セル（μ+1 m=6..9・μ+2 m=6..11 計10盤面）で 0 件**
   （fixedH=0・orbit-stabilizer 計数と m=6..8 では陽にオービット
   構築による直接照合も一致）。サイズ1オービット（完全不変）も
   0 件。
5. **μ+1 列の非単調性**: 1,372 (m=6) → 1,324 (m=7) → 1,588 (m=8) →
   84,210 (m=9) → 17,020 (m=10) → 101,776 (m=11) → 12,328 (m=12)。
   μ+1 は m=7 で極小・m=11 で極大。

## 検証スタック（全 PASS）

1. **calib（Node+Python）**: 円カタログ census m=6..16 が公表値
   （17,24,35,46,61,76,95,114,137,162,191）と一致。
2. **controlW（Node+Python）**: 公表 μレベル witness 167 件を全件再発見。
   control10/control10z（m=10 witness の2固定行正の対照）も PASS。
3. **fullperm（独立 Python・コード共有なし）**: μ+1・μ+2 の
   m=6,7,8 全 307 構成・μ+1 m=9 全 20 構成は全ペアを掃引し Node
   センサスと解集合完全一致（両方向差 0・unknown 0・解数和一致）。
4. **fullperm_digest（m=9 Σ=18・m=10,11 μ+2）**: ペアごとに
   （status・解数・ソート済正準形の sha256）を独立 Python 実装と
   突き合わせ（1,198,152+737,814+3,636,670 解・全ペア一致・
   不一致 0）。メモリ制約のため公開 fullperm モードの集合比較の
   代用で、spotcheck で 180 ペアの厳密集合一致も確認。
5. **geom（公表モード・カタログ不使用 Fraction）**: μ+1 全 4 セル
   （88,494 件）と μ+2 m=6,7,8（43,006 件）は全数 PASS。
   μ+2 m=9,10,11 は等間隔標本（NR%60/37/182・各約 19,970/19,941/
   19,982 件）PASS（標本抽出規則は再現節・全数は fullperm_digest
   と並走セッションの fastgeom が担保）。
6. **決定性**: 全 13 dump（μ+1 4・μ+2 5・m=11 per-perm 4）が
   再実行 byte-identical（output/determinism.json）。
7. **全解の大域非重複**: 各 JSONL の正準形を sort -u し
   行数と一致（output/dedup_check.json・m=11 は連結ストリーム）。
8. **二ホスト再現（μ+2 m=10,11）**: 本ホストの全解リスト md5 が
   K1699 出版値（m=10: a4a88050…・m=11 per-perm 4本）と全部
   byte-identical（output/second_host_vs_k1699.json）。

## 範囲と限界

- 完全性は公表済み L4（E特徴づけ・一般 q で証明）と公表円カタログ
  （≥6点円）に依拠。両者の訂正は本結果に波及する。
- **m=9 Σ=18 の全解リスト（1,198,152 件・約144MB）はサイズのため
  出版していない**（md5 と統計のみ。同梱スクリプトで byte-identical
  に再生成可能）。m=10,11 μ+2 のリストも K1699 と同一のため再出版
  しない。それ以外の全解リスト（m=6..8 両レベル・m=9 μ+1）は出版。
- geom の m=9,10,11 μ+2 は標本検証（上記のとおり全数系検証は
  fullperm_digest と K1699 側 fastgeom）。
- 構造観察は有限観測で一般 m・一般レベルへの全称主張ではない。
- μ+1/μ+2 は極大サイズ最小の量ではない。勝敗・Grundy を含まない。
  11×11 空盤の 19 roots は全時点 UNKNOWN・本結果は verdict を
  消費しない。
- repo 慣例の check.py/build.py は未実行（repo clone なし。生成領域は
  未編集・新規 K 項目と実験 dir のみ追加）。

## 再現

```bash
node scripts/search_mu6_census.js calib
node scripts/search_mu6_census.js controlW ../four-row-q6-bounds-m10-m15-20261204/output/witnesses_mu_level.jsonl
node scripts/search_mu6_census.js control10 && node scripts/search_mu6_census.js control10z
# mu+1 cells
for MS in "6 13" "7 14" "8 15" "9 17"; do set -- $MS; \
  DUMP_WITNESS=output/census_m${1}_s${2}.jsonl \
  node scripts/search_mu6_census.js census $1 $2 > output/census_m${1}_s${2}.json; done
# mu+2 cells
for MS in "6 14" "7 15" "8 16" "9 18"; do set -- $MS; \
  DUMP_WITNESS=output/census_m${1}_s${2}.jsonl \
  node scripts/search_mu6_census.js census $1 $2 > output/census_m${1}_s${2}.json; done
# fullperm (exact set equality; m=6..8 both levels + mu+1 m=9)
for CELL in "6 13" "7 14" "8 15" "9 17" "6 14" "7 15" "8 16"; do set -- $CELL; \
  for P in $(seq 0 $(( $(python3 -c "from verify_mu6_census import arrangements; print(len(arrangements($1,$2)))") - 1 ))); do \
    python3 scripts/verify_mu6_census.py fullperm $1 $2 $P; done; done
# fullperm_digest (mu+2 m=9; same pattern for m=10,11)
python3 scripts/verify_mu6p2_digest.py nodedigest 9 18
for P in $(seq 0 9); do python3 scripts/verify_mu6p2_digest.py fullperm_digest 9 18 $P; done
python3 scripts/verify_mu6p2_digest.py spotcheck 9 18 0 30
# geom
for MS in "6 13" "7 14" "8 15" "9 17" "6 14" "7 15" "8 16"; do set -- $MS; \
  python3 scripts/verify_mu6_census.py geom $1 output/census_m${1}_s${2}.jsonl; done
awk 'NR%60==1' output/census_m9_s18.jsonl > /tmp/s.jsonl && python3 scripts/verify_mu6_census.py geom 9 /tmp/s.jsonl
# analysis
python3 scripts/analyze_mu6p2.py mu1
python3 scripts/analyze_mu6p2.py mu2
```

## ファイル

- `scripts/search_mu6_census.js`・`scripts/verify_mu6_census.py` —
  μ+1 実験とバイト同一の本体・独立実装（再録）
- `scripts/verify_mu6p2_digest.py` — 大規模セル用ペア単位 digest
  独立再センサス（fullperm_digest/nodedigest/spotcheck モード・新規）
- `scripts/analyze_mu6p2.py` — プロファイル・欠損・D2 解析
  （orbit-stabilizer 計数 + m≤8 は陽オービット構築と照合）
- `scripts/merge_census.py` — per-perm 実行の統計 JSON マージ
- `output/census_m{6,7,8,9}_s{13..18}.json` — 各セル走査統計
  （μ+2 m=10,11 は census_m10_s18.json・census_m11_s19.json
  （per-perm p0..3 + マージ）も同梱・K1699 二ホスト再現用）
- `output/census_m{6,7,8}_s{13,14,15,16}.jsonl`・
  `census_m{6,7,8,9}_s{13,17}.jsonl` — 出版全解リスト
  （m=9 μ+1 84,210 件は part 分割）
- `output/checksums.txt` — 全解リスト（非出版の m=9 Σ=18 と
  m=10,11 μ+2 per-perm 含む）の md5・バイト数・行数
- `output/fullperm_m*_s*/perm*.json` — 独立実装による全ペア掃引
  （全 PASS・307+20 構成分）
- `output/fullperm_digest_m{9,10,11}_*/perm*.json`・
  `output/spotcheck/*.json` — digest 再センサスと厳密対照
- `output/geom_m*.json`・`output/geom_m*_sample.json` — 幾何検証
- `output/determinism.json`・`output/dedup_check.json`・
  `output/second_host_vs_k1699.json`・`output/d2_orbit_stats_mu{1,2}.json`・
  `output/analysis_mu{1,2}.txt` — 決定性・非重複・二ホスト・解析記録
- `output/node_calib.json`・`output/py_census_calib.json`・
  `output/py_controlW.json`・`output/control10.json`・`output/control10z.json`
  — 較正・対照

## 11×11 との接続

なし（固定幅4行のレベル別国勢調査が主価値）。多欠損行 regime の
出現条件（Σ の算術的支配）・H鏡映不変配置の不在は、汎用枝刈りの
設計資料として 11×11 側に転用可能な有限観測。
