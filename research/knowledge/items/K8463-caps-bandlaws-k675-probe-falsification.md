---
id: K8463
title: "CAPS bandlaws depth2 第3転移候補 k=675 (m=100) の反証 (厳密整数プローブ): K8462 が発表した2点外挿 (転移点 m=16 (k=111)・m=58 (k=393) から m=100・k=675 を推測) を判別プローブで直接検証した結果、depth2(675) = 100 = 現行則 floor((7k−25)/47) = floor(4700/47) であり k=675 での第3転移は不成立。m=16, 58, 100 の等差外挿は反証済み。判別構造は完全: depth2(674)=99・depth2(676)=100 は両仮説 (現行則 floor((7k−25)/47) と反転則 floor((7k−26)/47) = 99) で共通なので、k=675 が唯一の判別点だった。同時に3則の遠方外挿検証 (k=500 センサス frontier を +175 超える k=674..676) にも成功: w(674)=w(675)=w(676)=155 = floor(3(k−1)/13) どおり (674, 675, 676 ≡ 11, 12, 0 mod 13 で跳躍なし)・depth3(674)=39・depth3(675)=40・depth3(676)=40 = floor((2k−30)/33) どおり (onset は 675 ≡ 15 mod 33 で Addendum 3 予報どおり)・holes = []。第3転移の探索は open (次のクラス17 onset は 722, 769, 816...・「行番号=境界指数」構造は必要条件のみを与える)"
kind: empirical-law
status: observed
topics: [caps-counting-class-theory, cross-divisor-problem, band-structure, phase-transition, empirical-law, k8462-speculation-falsified, depth2-wave, bandwidth-law, depth3-wave, far-extrapolation-check, single-point-discriminator, falsification, probe-k675, third-transition-hunt-open]
relations:
  - extends K8462
  - extends K8458
  - depends-on K8455
---

# CAPS bandlaws depth2 第3転移候補 k=675 の反証と3則の遠方外挿検証

## 判別プローブ (1615z fast lane・2027-01-01)

K8462 は depth2 の転移点が m=16 (k=111)・m=58 (k=393) の2点で観測
され、2点外挿 (明確に推測とラベル付け) として第3転移候補 m=100・
k=675 (7×675−25 = 4700 = 47×100・675 ≡ 17 mod 47) を発表した。
scripts/probe_k675.py はこの候補を単点判別する:

- 仮説 H0 (転移なし): depth2(675) = floor(4700/47) = 100 (現行則)
- 仮説 H1 (第3転移): depth2(675) = floor(4699/47) = 99 (k=111 と
  同方向の反転則 floor((7k−26)/47))
- depth2(674) = 99・depth2(676) = 100 は両仮説で共通 → k=675 が
  唯一の判別点。

## 結果: 反証 (FALSIFIED)

**depth2(675) = 100**。k=675 での第3転移は不成立。m=16, 58, 100 の
等差外挿 (m 差 42) は次項で反証された。現行則 floor((7k−25)/47) は
k=675 (センサス frontier k=500 の +175 先) まで生存。第3転移は
(存在するなら) 別のクラス17 onset (722, 769, 816, ...) で発生する。
「行番号=境界指数」構造 (7k−25 = 47×depth2(k)) は現行則の下で全
クラス17 onset で自動的に成立するため必要条件のみを与え、発生点を
特定しない。

## 3則の遠方外挿検証 (bonus)

k=674..676 の完全センサス (v ∈ {1,2,3}・adaptive scan・holes は帯終端
後3行):

- w(674)=w(675)=w(676)=155 = floor(3(k−1)/13) (674, 675, 676 ≡
  11, 12, 0 mod 13・跳躍なし) — w 則は frontier+175 で外挿検証。
- depth3(674)=39・depth3(675)=40・depth3(676)=40 =
  floor((2k−30)/33)・onset は 675 ≡ 15 (mod 33) で Addendum 3 予報
  どおり — depth3 則も外挿検証。
- holes = [] (全 k)。

## 検証 (すべて機械検証・厳密整数)

- probe_k675.py: 15チェック PASS・0失敗 (P1 w 則・P3 depth3 則・
  P4 holes・P2a/b/c depth2 判別の両側・P5 depth3 onset・P6/P7 ピン)。
- 18ピン (各 k の band end・depth2・depth3 境界の行) を直接
  (非テーブル) diff 路径で計算し、テーブル路径と厳密整数一致
  (最大 2384桁)・符号も全て予想どおり。
- canonical md5 dbad708eee231fa8924764dd8c4866d9・2回実行で
  byte-identical。
- **環境リセットを跨いだ独立再現**: プローブの初回実行後に
  サンドボックス環境がリセットされ (スクラッチ作業ディレクトリ
  消滅)、スクリプトを再構築し NumL テーブルをゼロから再構築
  (2チャンク) して再実行したところ、canonical md5 が完全再現。
  出版済みコミット (c5239234・6f00ef4c・5fc64ad5・8571818) は
  影響なし。
- テーブル pickle (183MB・a ∈ [675,836]・t ≤ 676) はチャンクビルド
  用で出版対象外。census_range.py と同じ共有テーブル方式。

## エピステミック状態

有限厳密整数計算による単点判別 (k=674..676)。反証は k=675 という
1点の depth2 値について確定的 (全称)。ただし「第3転移は存在しない」
は主張しない (発生点の予測が外れただけ)。3則の遠方外挿検証も有限
観測であり、k > 676 では予想のまま。11×11 空盤は UNKNOWN のまま。
verdicts 不消費。WIN/LOSS 判定は chain owner に残る。

## 次の判別課題

1. k=501..600 センサス (Addendum 3 予報: w(504)=116・{1,2} 波
   onset 501・{1,2,3} 波 onset 510)。
2. 第3転移の探索: クラス17 onset 722, 769, 816, ... を depth2
   プローブで順次検査 (各点は単点判別可能・~3分/点)。
3. depth3 の第2転移の有無 (現在予測手段なし・転移1点のみ)。
