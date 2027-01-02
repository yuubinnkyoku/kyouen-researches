# caps-m4row-enscan-threshold-k39-xcheck-20270102 — K8499 (k=39 threshold kit) 第三者検証キット

対象: 0500z fast-lane レーンが出版した k=39 しきい値キット
`caps-m4row-enscan-threshold-k39-20270102` (K8499)。同キットは
T39-EXACTキットが存在しない時点で k=39 の en_scan 表を史上初めて
2独立経路 (Newton形式モデル vs 直接評価) で計算し、a0(39)/a0(40)
再導出、ncP法則、jmaxセンサス、anatomy (stall記録18・head-row
late collapse dip −25)、row-0打ち切り健全性、two-readingセンサス、
base感度研究を機械検証した。本キットは先行xcheck
(rowkminus1 / t35exact / taylor-audit) と同じ形式の第三者独立検証である。

## 実行法

```
python3 scripts/xcheck_k39.py \
    ../caps-m4row-enscan-threshold-k39-20270102 \
    <repo_root>            # T35キットを含むrepoルート
```

stdlibのみ・決定論的・fail-closed。全層PASSのときのみ
`output/xcheck_k39_report.json` に `"status": "ALL PASS"` を書き、
終了コード0。所要 ~34秒 (出版キット再実行 ~11秒を含む)。

## 独立エンジン (キットコードと構造的に異なる経路)

- **NumL**: 整数範囲積のスクラッチ実装 (T35 xcheck系譜)。
- **Q_k(a,·)**: 出版多項式除算 `Q_of` を使わず、**NumL/W を
  整数点で直接評価してLagrange補間** (W = t·v の階乗。
  `W_poly` の因子は `[-m, t]` = t·x−m であり v の階乗ではない
  点に注意 — 本xcheckの最初の失敗教訓、fail-closedが即検出)。
- **R_39 / R_38' のs係数**: 出版 `subst_lin` を使わず、
  v = (a−38+s)/38 の二項展開を直接計算し整数性を確認。
- **Newton係数**: 二項変換 nc[j] = Σ (−1)^(j−i) comb(j,i) vals[i]
  (出版の前進差分表と別経路)。
- **モデル表・直接表**: 独立構成オブジェクトから全て再計算。
  直接表は家族Newton形式を経由せず **a=140..178 で生の構成値を
  直接評価** (deg_a法則の暗黙検証になる)。
- **a0**: THRESH-FLIP条件の独立べき比較スキャン。

## 検証層 (X1〜X7)

- **X1 provenance**: キットMANIFEST sha256 3/3一致 +
  T35 verify script blob SHA pin 3f36104f… 一致。
- **X2 出版キット再実行**: ~11秒・PASS 18,881 checks・出版reportと
  byte-identical (md5 d964c4c3f693da8d3d33e4c3fcca3b54)。
- **X3 a0独立再導出**: a0(39)=142・a0(40)=146 (最小性スキャン込み)。
  K8500 xcheck X11リテラルと一致。
- **X4 構成の独立再現**: R_39 (40+4点) と R_38' (39+4点) のs係数が
  出版ビルダーと**全点厳密一致** (165比較)。独立経路のfamP/famS
  (39+39行) とbase 140でのncP/ncS (39+39行) も全行一致。
  deg_a法則 (P_0は次数39・P_i(i≥1)は次数≤38) を独立オブジェクトで確認。
- **X5 表の全面再計算**: 独立モデル表が出版 `model_table_39` ダンプと
  **49/49 N値で全エントリ厳密一致**。独立直接表とも0ミスマッチ
  (自前2経路)。bad entries 792・first pass N=103 = a0(39)−39。
- **X6 センサス+anatomy**: jmaxセンサス39/39行厳密一致
  (違反行24..37・jmax=k−i・lo=24)。anatomy全項目一致:
  f(55)=12・identical stalls 18 (N=55,56の窓開始2連続含む)・
  deviant 3・start gap 4・exits/gaps・solo N=102 {38:3}・
  階段行12..38 (count=41−i)・head-row late collapse
  (行12はN=55..57で29を維持しN=58で4に崩壊、深さ−25)・
  dips (58,12):4/−25, (61,13):5/−23, (71,17):21/−3 はすべて
  exit−1型。G6健全性: 独立リードで LP > 38·LS・361/354ビット。
- **X7 tamper 4/4**: モデル表エントリ改竄・a0反転・jmax反転が
  それぞれ対応層で検出、T35 blob改竄で出版キットP0がexit 1。

## 結果

`output/xcheck_k39_report.json`: **ALL PASS** (7層 26,048チェック
~34秒・決定論的: 再実行でreport md5
2dc5957ff550eb9533698aa643882e99 同一)。

## 制限

- k=38 (K8498)・k36-37 (K8497) しきい値キットは本xcheckの対象外
  (別課題)。base感度 (D1〜D4) は出版キットのゲートとX2再実行で
  間接検証 (独立再計算はモデル表・カノニカルbaseに限定)。
- 11×11空盤は UNKNOWN・verdicts不消費・WIN/LOSS adjudicationは
  chain owner専権。
