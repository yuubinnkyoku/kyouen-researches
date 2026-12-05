# 4×m・q=5 μ表の拡張: μ(4,12)=μ(4,13)=μ(4,14)=12・μ(4,15)=μ(4,16)=13

date: 2026-12-04..05
lane: 高速レーン（q=5 μ表 m≥12 の決定）
status: computed（m=12..16 決定。m=17..20 は open）

## 主張

4×m 盤・q=5（禁止配置: 同一円・同一直線上の 5 点）における極大安全配置の
最小サイズ μ(4,m):

| m | 12 | 13 | 14 | 15 | 16 |
|---|----|----|----|----|----|
| μ(4,m) | **12** | **12** | **12** | **13** | **13** |
| 完全排除ペア数（Σ=0..μ−1） | 300,837 | 417,348 | 566,868 | 1,689,638 | 2,312,513 |
| 排除済み構成数 | 555 | 555 | 555 | 590 | 590 |
| witness 発見 Σ | 12 | 12 | 12 | 13 | 13 |
| witness 記録数 | 4 | 2 | 2 | 1 | 1 |
| 掃引総ペア数（実施分） | 577,725 | 850,214 | 1,210,304 | 2,598,273 | 3,664,725 |
| unknown | 0 | 0 | 0 | 0 | 0 |

1. **μ(4,12)=12**。Σ=0..11 全 555 構成・300,837 固定行ペアを完全排除
   （unknown 0）、Σ=12 で witness 4 件（profiles (0,4,4,4), (2,2,4,4),
   (4,4,2,2), (4,4,4,0)）。K1501 の m=12 上界 14 石を 12 石に更新。
2. **μ(4,13)=12**（Σ≤11 排除 417,348 ペア、Σ=12 witness 2 件）。
   K1501 の m=13 上界 14 石を更新。
3. **μ(4,14)=12**（Σ≤11 排除 566,868 ペア、Σ=12 witness 2 件）。
   K1501 の m=14 上界 14 石を更新。
4. **μ(4,15)=13**（2026-12-05 追加）。Σ=0..12 全 590 構成・
   1,689,638 ペアを完全排除、Σ=13 で witness（profile (1,4,4,4)、
   rows [[0],[3,4,11,12],[3,6,9,12],[1,2,13,14]]）。
   **μ の 12 停滞は m=14 で終了し m=15 で 13 に増加**。
   K1501 の m=15 上界 14 石を 13 石に更新。
5. **μ(4,16)=13**（2026-12-05 追加）。Σ=0..12 全 590 構成・
   2,312,513 ペアを完全排除、Σ=13 で witness（profile (1,4,4,4)、
   rows [[4],[2,4,11,13],[4,6,9,11],[5,6,7,8]]）。
   K1501 の m=16 上界 14 石を 13 石に更新。
6. K1641 の表 (8,8,8,9,10,11,11,12) と併せ、μ(4,m) は m=11..14 で
   12 に停滞した後 m=15,16 で 13。m=15,16 の witness はいずれも
   profile (1,4,4,4)（12停滞中の m=12..14 witness は (0,4,4,4) 型が
   混在するのと対照的）。

witness 記録数は「witness を含んだ searched ペア（=2固定行内容ペア）の
個数」であり、12 石極大安全配置の総数の全数ではない（m=11 では本手法の
11 記録に対し K1641 の全数列挙は 349 個）。μ の決定に必要なのは
「Σ≤11 の不在（完全排除）」と「Σ=12 の存在（≥1 witness）」の両側で
ある。

## 手法

K1677（q=7・4×10/11/12）のプロファイル別 2 固定行探索の q=5 移植
（search_mu5.js。検索コアの契約は K1672..K1677 系譜と同一）:

- 行サイズ列 (a0..a3)∈[0,4]^4 を全列挙し、各行サイズの 2 最小行を固定行、
  残り 2 行を自由行として、固定行の内容ペアごとに需要ベース分枝探索。
- q=5 固有のレベル設定: 円カタログは盤上 ≥5 点を通る円のみ、円ブロックは
  |C∩S|=4、行キャップ 4（L1: 非水平直線は 4 点以下）。
- **NEED=0 円ブロック**: 固定行のみで既に 4 石が載る円は有効ブロック
  （始めから充足し、自由行の石は容量 0 で禁止）。q=7 の
  「NEED<1 → infeasible」の早期返回を削除。
- 移植バグ 2 件を発見・修正（q=7 コードからの構造的差分）:
  (a) POP16 表が 16 ビットマスク前提で m≥17 で out-of-bounds
  （NaN が Int32Array NEED 格納で 0 に強制変換され見えない破壊。
  m=19 の controlW 失敗で発見）→ pc(x)=POP16[x&0xffff]+POP16[x>>>16]。
  (b) placed 単一マスクが m≥16 で 32 ビットラップ → 自由行ごとの
  2 マスク化。

## 検証（多系統・両実装）

1. **較正**: m=10（Σ=10 排除・Σ=11 で witness 2 件）と m=11
   （Σ=11 排除・Σ=12 で witness 11 件）の μ 遷移を両方向で再現
   （output/calib/）。K1641 公表値 μ(4,10)=11・μ(4,11)=12 と一致。
2. **カタログ census**（両実装一致）: m=4..11 の円数
   5,10,17,28,39,62,85,112 が K1641 公表値と完全一致。
   m=12..20 = 139,170,209,250,287,328,375,434,487（新規）。
   サイズ別は 5/6/8 点円のみ（**7 点円は m=4..20 で不存在**）。
   最大点 incidence は m=20 で 48。
3. **幾何検証**: witness 全 23 件（m=10..16: 2+11+4+2+2+1+1）が
   カタログ不使用・Fraction 厳密検証器（verify_witness_q5.py、
   全 3 点組の外接円をその場で構成）で PASS（安全性+極大性）。
   K1501 上界 witness 11 件も 11/11 PASS（正の対照）。
4. **controlW**: witness 全 23 件が独立 Python 実装
   （verify_stage_q5.py、Node とコード共有なし）で再発見 23/23 PASS。
5. **stage2（独立再探索）**: m=12 Σ=11 標本 4 構成・1,452 searched
   ペアが全て独立 Python で排除再現。m=12 Σ=12 witness 構成 2 件
   （1,875 ペア）で排除に加え、Node が witness を報告した同一ペア
   (0,57)/(27,34) を Python も witness と判定し rows が完全一致。
6. **決定性**: 再実行で byte-identical（m=12 Σ=11 構成 10 件）。

## 範囲と限界

有限機械列挙（q=5・m=12..16）。m=17..20 は open:
K1501 の上界（m=17..19: 15 石、m=20: 16 石）に対し、μ(4,17) は
Σ≤13 排除（~2.7M ペア）と Σ=14 witness で 14 が有力（m=15,16 で
13 の延長）、m=20 は Σ≤15 排除で M_{4,5}=20・μ(4,20)=16
（K1501 の witness 帯の最左端到達）が確定する。
μ(4,m) の増加則（12 停滞 m=11..14 → 13 が m=15.. から）は
未解析の観察事項。

## 再現コマンド

```
node scripts/search_mu5.js calib                       # census m=4..20
for s in $(seq 0 11); do
  OUT=output/m12/m12_s$s.jsonl node scripts/search_mu5.js run 12 $s 0 2000
done                                                   # rc=3 (完全排除)
OUT=output/m12/m12_s12.jsonl node scripts/search_mu5.js run 12 12 0 2000
                                                      # rc=0 (witness)
python3 scripts/verify_witness_q5.py witnesses/m12_witnesses.jsonl
python3 scripts/verify_stage_q5.py controlW witnesses/m12_witnesses.jsonl
# m=15,16 は Σ=0..12 を同様に排除した後:
OUT=output/m15/m15_s13.jsonl node scripts/search_mu5.js run 15 13 0 10
                                                      # rc=0 (witness)
# stage2: DUMP_SEARCHED=<prefix> 付きで run → SEARCHED_PREFIX=<prefix> で
#         python3 scripts/verify_stage_q5.py stage2 12 11 <perm>
```

（check.py / build.py は本 sandbox では実行していない）

## ファイル

- `scripts/search_mu5.js` — q=5 移植探索器（calib/census/controlW/run/merge）
- `scripts/verify_stage_q5.py` — 独立 Python 検証器（census/controlW/stage1/stage2）
- `scripts/verify_witness_q5.py` — カタログ不使用幾何検証器（Fraction 厳密）
- `output/calib/` — m=10,11 較正掃引（μ 遷移の両方向）
- `output/m12/`, `output/m13/`, `output/m14/` — Σ=0..12 掃引の全 JSONL
- `output/m15/`, `output/m16/` — Σ=0..12 完全排除 + Σ=13 witness チャンク
- `output/census.txt` — カタログ census m=4..20（両実装一致の Python 側）
- `output/stage2/` — stage2 標本の searched CSV・result JSON
- `witnesses/` — m=10..16 の witness（first_witness 抽出・幾何検証済み）
- `controls/witnesses_upper.jsonl` — K1501 上界 witness 11 件（正の対照）