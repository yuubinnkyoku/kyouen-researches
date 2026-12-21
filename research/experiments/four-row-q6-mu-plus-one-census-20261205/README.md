# 4行・q=6 の μ+1 レベル全数センサス: N(10,17)=17,020・N(11,18)=101,776

作成: 2026-12-05。高速レーン。

4×m 標準整数格子・q=6（6石共円・共線禁止・行容量5）における
極大安全配置の **μ+1 レベル（Σ=μ(4,m)+1）全数センサス** を m=10, 11 で
実行した。q=7 の μ+1 センサス（2026-12-05 第3弾・N(10,22)=10,316・
N(11,23)=23,498）の q=6 対応であり、同日出版の q=6 μレベルセンサス
（four-row-q6-mu-level-census-20261205・計 10,066 件）の直接の続編。

## 主張（有限全列挙）

| m | Σ=μ+1 | 構成(arrangements) | ペア | quickfail | 探索完了 | unknown | witnessペア | **解の総数 N** |
|---|---|---|---|---|---|---|---|---|
| 10 | 17 | 20 | 524,160 | 253,445 | 270,715 | 0 | 2,738 | **17,020** |
| 11 | 18 | 10 | 958,320 | 456,564 | 501,756 | 0 | 17,287 | **101,776** |

構成列挙は**行下限なし**（全タプル (a0,..,a3)∈[0,5]^4・行容量5）で
q=7 センサスと同じ完全性基準。各構成でプロファイルの2最小行を固定し
残る2行を充填、全解を placed マスクで重複排除して収集（first-witness
打ち切りなし）。unknown=0 のため **Σ=μ+1 の極大安全配置はこの
17,020/101,776 件が全て**（E特徴づけ L4・公表円カタログに依拠）。

## 構造観察（有限 m=10, 11）

1. **単一欠損行サイズ = Σ−15 則は μ+1 でも持続**: μレベルの
   「満杯3行+欠損1行サイズ μ−15」プロファイル則（同日 μレベル
   センサスの観察）は Σ=μ+1 でも m=11 は全 101,776 件が
   欠損サイズ 3 = 18−15 の単一欠損行。
2. **2欠損行 regime は m=10 にのみ出現**: m=10 では 16,916 件が
   単一欠損（サイズ 2 = 17−15）だが **104 件は2つの欠損行
   （サイズ {3,4} の組）** を持つ（プロファイル (3,4,5,5) 系18+8系…
   計104）。m=11 の Σ=18 に2欠損行プロファイルは1件もない
   （q=7 の μ+1 で m=10 に外側行欠損・m=11 に出現しなかった
   不対称と同型）。
3. **外側行欠損は μ+1 で大勢になる**: μレベル m=11 の欠損行位置は
   内側 204/204 vs 外側 96/96（内側優勢・μレベルセンサス log）だが、
   μ+1 の m=11 は 外側 51,880 vs 内側 49,896 と**逆転**。
   m=10 も外側 8,216 vs 内側 8,896（単一欠損分は 8,458 vs 8,458
   対称・2欠損行分で内外入り混じる）。
4. **D2 対称配置の再出現**: μレベル m=10..15 にはサイズ2オービットが
   1つもなかったのに対し、μ+1 の m=11 には **16 個のサイズ2オービット**
   （D2 対称配置 32 件）が存在。m=10 は全 4,255 オービットが
   サイズ4（対称配置なし）。

プロファイル別内訳:

- m=10: (2,5,5,5):4,062・(5,2,5,5):4,396・(5,5,2,5):4,396・(5,5,5,2):4,062・
  2欠損行系 (3,4,5,5):18・(4,3,5,5):26・(4,5,3,5):2・(5,3,4,5):6・
  (5,3,5,4):2・(5,4,3,5):6・(5,5,3,4):26・(5,5,4,3):18
- m=11: (3,5,5,5):25,940・(5,3,5,5):24,948・(5,5,3,5):24,948・(5,5,5,3):25,940

## 検証スタック（全 PASS）

1. **calib（Node+Python）**: 円カタログ census m=6..16 が公表値
   （17,24,35,46,61,76,95,114,137,162,191）と一致。
2. **controlW（Node+Python）**: 公表 μレベル witness 167 件
   （four-row-q6-bounds-m10-m15 の witnesses_mu_level.jsonl）を
   全件再発見（167/167）。
3. **control10/control10z（Node）**: m=10 16石 witness の2固定行
   正の対照（1石行の需要機構・completion）。
4. **fullperm（独立 Python・コード共有なし）**: 全構成の全ペアを掃引し
   Node センサスと**解集合完全一致**（m=10: 20/20 構成・m=11: 10/10 構成・
   両方向差 0・Python 側解数も一致）。掃引 1,482,480 ペア。
5. **geom（カタログ不使用・Fraction 厳密）**: 全 118,796 件が安全+極大
   （m=10: 17,020・m=11: 101,776）。
6. **決定性**: 同一ホストで DUMP_WITNESS 付き再実行が解 JSONL と
   byte-identical（md5 9035a50d…/f33f9017… の各2走一致）。
7. **μレベル第3実装による追試（副産物）**: 本セッションの独立実装は
   同日出版の μレベルセンサス m=10..15（36/600/8/212/7,736/8）を
   全セルで再現（m=10 は行下限 {2,1,2,1} 付き実行で 36 件・
   公表行下限が μレベル配置に違反しないことも確認。

## 範囲と限界

- 完全性は公表済み L4（E特徴づけ・一般 q で証明）と q48_q6_exclusion
  系の公表円カタログ（≥6点円）に依拠。両者の訂正は本結果に波及する。
- 構造観察は m=10, 11 の有限観測で一般 m への全称主張ではない。
- μ+1 は極大サイズ最小の量ではない（μの隣接レベルの国勢調査）。
  μは勝敗・Grundy を含まない。11×11 空盤の 19 roots は全時点 UNKNOWN・
  本結果は verdict を消費しない。
- m=12 Σ=18（μ+1）は構成 20+・ペア規模が m=11 の約2倍で本セッション
 では未実施（次回候補）。解リストは大きく（m=11 で約11MB）、
  part 分割で出版する。
- repo 慣例の check.py/build.py は未実行（repo clone なし。生成領域は
  未編集・新規 K 項目と実験 dir のみ追加）。

## 再現

```bash
node scripts/search_mu6_census.js calib
node scripts/search_mu6_census.js control10 && node scripts/search_mu6_census.js control10z
node scripts/search_mu6_census.js controlW ../four-row-q6-bounds-m10-m15-20261204/output/witnesses_mu_level.jsonl
DUMP_WITNESS=output/census_m10_s17.jsonl node scripts/search_mu6_census.js census 10 17
DUMP_WITNESS=output/census_m11_s18.jsonl node scripts/search_mu6_census.js census 11 18
python3 scripts/verify_mu6_census.py census
python3 scripts/verify_mu6_census.py controlW ../four-row-q6-bounds-m10-m15-20261204/output/witnesses_mu_level.jsonl
for P in $(seq 0 19); do python3 scripts/verify_mu6_census.py fullperm 10 17 $P; done
for P in $(seq 0 9);  do python3 scripts/verify_mu6_census.py fullperm 11 18 $P; done
python3 scripts/verify_mu6_census.py geom 10 output/census_m10_s17.jsonl
python3 scripts/verify_mu6_census.py geom 11 output/census_m11_s18.jsonl
python3 scripts/analyze_mu6p1.py
```

BOUNDS=published で行下限付き構成列挙（m=10 の μレベル追試に使用）。

## ファイル

- `scripts/search_mu6_census.js` — Node センサス（search_mu410.js の
  q=6 探索核心 + q=7 μ+1センサスの census 機構。calib/controlW/
  control10/control10z/census/run モード）
- `scripts/verify_mu6_census.py` — 独立 Python 実装
  （census_stage2.py の q=6 移植・census/controlW/fullperm/geom モード）
- `scripts/analyze_mu6p1.py` — プロファイル・欠損構造・D2 オービット解析
- `scripts/fullperm_driver.sh` — fullperm の構成一括実行
- `output/census_m10_s17.json` / `output/census_m11_s18.json` —
  センサス統計（全構成明細）
- `output/census_m10_s17.jsonl` — m=10 全解リスト（17,020 件・part0/1）
- `output/census_m11_s18.jsonl` — m=11 全解リスト（101,776 件・
  part0..7・cat 連結で md5 復元）
- `output/fullperm_m10_s17/`・`output/fullperm_m11_s18/` —
  構成別 fullperm 結果（全 PASS）
- `output/geom_m10_s17.json`・`output/geom_m11_s18.json` — 幾何検証
- `output/determinism.json` — 再実行 byte-identical 記録
- `output/checksums.txt` — 本体出力の md5

## 11×11 との接続

なし（固定幅4行のレベル別国勢調査が主価値）。μ+1 で現れた
2欠損行 regime・D2 対称配置の再出現は、汎用枝刈りの設計資料として
11×11 側に転用可能な有限観測。
