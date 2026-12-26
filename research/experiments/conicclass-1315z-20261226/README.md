# conicclass: CLASS-CONIC — クラス=楕円の整数点・full型はちょうどZ1/Z2・h≤99999 census

- 日時: 2026-12-26 1315Z（fastlane セッション・K3468）
- 前段: K3466（LADDER-CLASS・h ≤ 9999 census）・
  K3467（WINDOW-EQV・Y3-CLOSED-ALLJ・CLASS-SIGN-SQ）
- 入力: 出版済み windoweqv-1251z-20261226/scripts/ksmall-lib.js
  （git blob sha1 90e389a734ad839d645ec625cd094308e8674cae と byte 照合・無変更）。
  候補生成 famBand は出版 ladder-reduce-survey.js の転写。

## 主結果（証明は K3468 本文）

1. **CLASS-CONIC（全称・証明済み）**: pre-ladder 候補（Family A, j=1,
   primitivity）のクラス要素 (o,y) は楕円
   **y² = y1² + c·A1 − c²·h²** の整数点 (c,y), y ≥ 1 と
   **o = |A1 − 2ch²|** で全単射。標準 3 点は c ∈ {0,1,k}。
   CLASS-SIGN-SQ の 2 ray は楕円の左右半分（中心 c* = A1/(2h²) が
   ray 境界そのもの、1 < c* < k）。
2. **CONIC-ORACLE**: クラスサイズが M の因数分解なしで
   O(√M/h²) BigInt 平方判定 + QR 篩で計算できる
   （出版 Gaussian 法は M の完全因数分解と roster 列挙が必要）。
3. **FULL-ONLY（全称・証明済み）**: full 型
   （γ = unit·(t±hi)(b±hi)）のクラス点はちょうど Z1, Z2。
   Z3 と過剰点はすべて proper。
4. **CONIC-99999 census**: h ≡ 3 mod 4, h ≤ 99999 の 312176 候補を
   約 8 分で完全列挙。失敗 897（ic 分布 {4:883, 5:13, 6:1}）、
   **inClass ≥ 7 不在**（最大 h=127 の 6）。万能 assert
   （kdiv/mn/disc-square/y3closed/y3minus/order/A3-NEG）全候補成立。
   失敗率は ~1/h で減衰（1.19% → 0.14%）。
5. **ray 過剰の構造データ（有限観察）**: 912 過剰点
   （+ray 392 / −ray 520、c<0 が 18 点）。
   **候補間共有仮説を反例 0 で完全否定**（同 h の他候補の標準要素や
   o との一致が一切ない）。h ≤ 9999 の 226 失敗 913 クラス点の
   ガウス因子解析で full 452 = 2×226 がちょうど Z1/Z2、
   過剰 235 点は全て proper（FULL-ONLY と整合）。
6. **richness 相関（有限観察）**: 失敗候補は witness より
   ガウス分解が豊か（h ≤ 9999: R = ∏(e_p+1) 平均 819.6 vs 310.3、
   両側 split 素数保有率 0.49 vs 0.30）。相関であって判定条件でない。

## 検証チャンク（conic-census.js HMIN HMAX OUT）

| HMIN–HMAX | 候補 | 失敗 | 出力 |
|---|---|---|---|
| 3–9999 | 19011 | 226 | conic-census-9999.json |
| 10003–29999 | 54065 | 223 | conic-census-10003-29999.json |
| 30003–49999 | 62727 | 159 | conic-census-30003-49999.json |
| 50003–69999 | 66608 | 129 | conic-census-50003-69999.json |
| 70003–89999 | 70969 | 96 | conic-census-70003-89999.json |
| 90003–99999 | 38796 | 64 | conic-census-90003-99999.json |
| 計 | 312176 | 897 | excess-analysis-99999.json（統合） |

h ≤ 9999 の 226 失敗は出版 ladder-census-9999.json と
(h,F,t,b,ic) 全件一致（独立実装一致）。h ≤ 999 の 992 候補は
conic 点集合 == 出版 Gaussian inClass 集合（conic-verify-999.json）。

## 再現手順

```sh
node scripts/conic-verify.js 999 outputs/survey999.json > outputs/conic-verify-999.json
# survey999.json は出版済み windoweqv-1251z-20261226/outputs/survey999.json
# （参照入力・本 kit では再出版しない）。
node scripts/conic-census.js 3 9999 outputs/conic-census-9999.json
node scripts/conic-census.js 10003 29999 outputs/conic-census-10003-29999.json
node scripts/conic-census.js 30003 49999 outputs/conic-census-30003-49999.json
node scripts/conic-census.js 50003 69999 outputs/conic-census-50003-69999.json
node scripts/conic-census.js 70003 89999 outputs/conic-census-70003-89999.json
node scripts/conic-census.js 90003 99999 outputs/conic-census-90003-99999.json
node scripts/excess-analyze.js outputs/excess-analysis-99999.json outputs/conic-census-9999.json outputs/conic-census-10003-29999.json outputs/conic-census-30003-49999.json outputs/conic-census-50003-69999.json outputs/conic-census-70003-89999.json outputs/conic-census-90003-99999.json
node scripts/gauss-pattern.js outputs/conic-census-9999.json outputs/gauss-pattern-9999.json
node scripts/richness-compare.js 999 outputs/richness-999.json
node scripts/richness-compare.js 9999 /tmp/richness-9999-full.json
# richness-9999-slim.json は /tmp/richness-9999-full.json から witness records を
# 除き log2-R ヒストグラムに置換したもの（full は 2.9MB のため）。
```

## ファイル

- `scripts/conic-class.js` — CLASS-CONIC オラクル本体
  （famBand・rawBand・classPointsConic（QR 篩）・standardAndAssert）
- `scripts/conic-verify.js` — h ≤ 999 セット検証（conic vs 出版 Gaussian 法）
- `scripts/conic-census.js` — 大規模 census（HMIN HMAX OUT 引数）
- `scripts/excess-analyze.js` — 過剰点の構造解析（ray/c 分布・候補間共有）
- `scripts/gauss-pattern.js` — 失敗候補クラス点のガウス因子パターン
- `scripts/richness-compare.js` — witness vs 失敗の split 素数 richness
- `scripts/ksmall-lib.js` — 出版版そのまま（blob sha1 90e389a7…）
- `scripts/lib-extra.js` — factorBig ほか（出版 lib に無い抽出）
- `outputs/conic-verify-999.json` — h ≤ 999 セット検証
- `outputs/conic-census-*.json` — 6 チャンクの census 生データ
  （失敗候補は全点 (c,y,o,ray) つき）
- `outputs/excess-analysis-99999.json` — 912 過剰点の統合解析
- `outputs/gauss-pattern-9999.json` — 226 失敗 913 点のガウスパターン
- `outputs/richness-999.json` — h ≤ 999 全 992 候補の richness 表
- `outputs/richness-9999-slim.json` — h ≤ 9999 統計 + 失敗全件 + ヒストグラム
- `MANIFEST-sha256` — 全ファイルの sha256（MANIFEST 自身を除く）

## スコープと注意

- CLASS-CONIC / RAY-CENTER / FULL-ONLY は**全称・初等証明付き**
  （K3468 本文）。機械検証は証明の転写ミスに対する独立検証であり、
  有限計算を全称の根拠にはしていない。
- CONIC-99999 census・候補間共有否定・richness 相関は有限観察。
  inClass ≥ 7 不在は h ≤ 99999 の全列挙による強い有限証拠（全称ではない）。
- ray 過剰の除数論的特徴付けは依然未解決（K3468 未解決 1）。
  inClass 有界性予想を新規に提起（未証明）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。

## 実装上の注意（バグ lesson）

- conic-census.js の初回実装で `y1*y1` を Number で計算したところ、
  y1 > ~9.5×10⁷（y1² > 2⁵³）の候補で ic=0 が 5287 件発生した。
  構造保証（inClass ≥ 3）との矛盾で即座に検出され、
  `BigInt(y1)*BigInt(y1)` に修正した後に全チャンク再実行した。
  大規模帯の census では平方判定を必ず BigInt で行うこと。
