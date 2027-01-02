# caps-m4row-enscan-threshold-k38-xcheck-20270102 — K8498 (k=38 threshold kit) 第三者検証キット

対象: 0500z fast-lane レーンが出版した k=38 しきい値キット
`caps-m4row-enscan-threshold-k38-20270102` (K8498)。同キットは
T38-EXACTキットが存在しない時点で k=38 の en_scan 表を史上初めて
2独立経路で計算し、a0(38)/a0(39)再導出、ncP法則、jmaxセンサス、
anatomy (プログラム初の窓開始stall・縮退ペア)、row-0打ち切り健全性、
two-readingセンサス、そしてプログラム初の系統的base感度研究
(K8498 study) を機械検証した。本キットは同セッションで出版した
k39 xcheck (caps-m4row-enscan-threshold-k39-xcheck-20270102) と
同じ独立エンジン・同じ層構成の第三者検証である。

## 実行法

```
python3 scripts/xcheck_k38.py \
    ../caps-m4row-enscan-threshold-k38-20270102 \
    <repo_root>            # T35キットを含むrepoルート
```

stdlibのみ・決定論的・fail-closed。全層PASSのときのみ
`output/xcheck_k38_report.json` に `"status": "ALL PASS"` を書き、
終了コード0。所要 ~30秒 (出版キット再実行 ~8秒を含む)。

## 独立エンジン (k39 xcheckと同一方針)

- **NumL**: 整数範囲積のスクラッチ実装 (T35 xcheck系譜)。
- **Q_k(a,·)**: 出版多項式除算 `Q_of` を使わず、NumL/W を整数点で
  直接評価してLagrange補間 (W = t·v の階乗)。
- **R_38 / R_37' のs係数**: v = (a−37+s)/37 の二項展開を直接計算
  (出版 `subst_lin` 非使用)・整数性確認。
- **Newton係数**: 二項変換 (出版の前進差分表と別経路)。
- **モデル表・直接表**: 独立構成オブジェクトから再計算。直接表は
  a=135..172 で生の構成値を直接評価 (deg_a法則の暗黙検証)。
- **a0**: THRESH-FLIP条件の独立べき比較スキャン。

## 検証層 (X1〜X7)

- **X1 provenance**: キットMANIFEST sha256 3/3一致 +
  T35 verify script blob SHA pin 3f36104f… 一致。
- **X2 出版キット再実行**: ~8秒・PASS 15,297 checks・出版reportと
  byte-identical (md5 2170dcf28357d69c2d342c23fb6abd0a)。
- **X3 a0独立再導出**: a0(38)=137 (窓60..150)・a0(39)=142 (窓60..155)。
  K8500 xcheck X11リテラルと一致。
- **X4 構成の独立再現**: R_38 (39+4点) と R_37' (38+4点) のs係数が
  出版ビルダーと全点厳密一致 (161比較)。famP/famS (38+38行) と
  base 135でのncP/ncS (38+38行) も全行一致。deg_a法則
  (P_0は次数38・P_i(i≥1)は次数≤37) を独立オブジェクトで確認。
- **X5 表の全面再計算**: 独立モデル表が出版 `model_table_38` ダンプと
  **45/45 N値で全エントリ厳密一致**。独立直接表とも0ミスマッチ。
  bad entries 688・first pass N=99 = a0(38)−38。
- **X6 センサス+anatomy**: jmaxセンサス38/38行厳密一致
  (違反行23..36・jmax=k−i・lo=23・k14 band法則はカノニカルbaseで
  2連続kの破綻続行)。anatomy全項目一致: f(55)=12・identical stalls
  14・**窓開始stall N=55 (プログラム初)**・deviant 4・start gap 2・
  exits/gaps・階段行12..37 (count=40−i)・**縮退ペア mt[97]==mt[98]
  =={37:3} (exit-missing型・行37のexitは99)**・dips 4個
  ((62,14):15/−11, (67,16):9/−15, (85,26):5/−9, (89,29):9/−2)
  はすべてexit−1型。G6健全性: 独立リードで LP > 37·LS・349/342ビット。
- **X7 tamper 4/4**: モデル表エントリ改竄・a0反転・jmax反転が
  それぞれ対応層で検出、T35 blob改竄で出版キットP0がexit 1。

## 結果

`output/xcheck_k38_report.json`: **ALL PASS** (7層 24,765チェック
~30秒・決定論的: 再実行でreport md5
dc7b7e40b86fd7eda621705b0856a1cb 同一)。

## 制限

- base感度研究 (D1〜D4・14-base表・lo-row掃引) は出版キットの
  ゲートとX2再実行で間接検証 (独立再計算はモデル表・カノニカル
  baseに限定)。k36-37キット (K8497) は別課題。
- 11×11空盤は UNKNOWN・verdicts不消費・WIN/LOSS adjudicationは
  chain owner専権。
