---
id: K8464
title: "CAPS bandlaws k=501..600 全範囲センサス (有限観測 k ≤ 600): Addendum 3 予報 3/3 的中 (w(504)=116・{1,2} 波 onset 501 ≡ 31 mod 47・{1,2,3} 波 onset 510 ≡ 15 mod 33)。3つの piecewise 則は [501,600] で違反ゼロ: 帯幅跳躍 23/23 (k=71 以降 123連続)・{1,2} 波 onset 15/15 (全て新クラス {17,24,31,38,44,4,11} mod 47・k=393 以降 18連続)・{1,2,3} 波 onset 6/6 (クラス {15,32} mod 33)。新規転移なし (C9/C10 旧則破れ認証: depth2 は [534, 581] (k ≡ 17 mod 47)・depth3 は [526, 559, 592] (k ≡ 31 mod 33) に正確で Addendum 3 転移位置の延長と整合)。端点 w(600)=138・depth2(600)=88・depth3(600)=35。検証: census_range.py 406チェック PASS・canonical md5 4cdeb4d029621cf8364d3ae87641660e・2回実行 byte-identical・C8 で k=500 出版端点を再現・新規 pins_k501_600.py で12境界ピンを直接 (非テーブル) 路径で検証 (全て符号一致)。次予報: w(604)=139・{1,2} 波 onset 602・{1,2,3} 波 onset 609。第3転移の次の未検証候補はクラス17 onset 628 (k=675 は K8463 で反証済み)"
kind: empirical-law
status: observed
topics: [caps-counting-class-theory, cross-divisor-problem, band-structure, empirical-law, census-k600, bandwidth-law, depth2-wave, depth3-wave, piecewise-law, forecast-verification, no-new-transitions, third-transition-hunt, boundary-pins]
relations:
  - extends K8462
  - extends K8463
  - extends K8458
  - depends-on K8455
---

# CAPS bandlaws k=501..600 センサス: 予報 3/3 的中・3則無違反・新規転移なし

## 実行 (1615z fast lane・2027-01-01)

K8462 (Addendum 3) が発表した判別予報を検証するため、汎用スクリプト
census_range.py (Addendum 3 出版版) で k=501..600 の全範囲センサスを
実行した。共有 NumL テーブルは Addendum 4 プローブ (K8463) のテーブル
(a ∈ [675,836]・t ≤ 676) を再利用し、不足分 a ∈ [502,674] (t ≤ 600)
をチャンク追加ビルドした (テーブルの値は純粋な厳密整数関数値なので
チャンク分割は結果に影響しない)。

## 結果

- **予報 3/3 的中**: w(504)=116 (跳躍 504 ≡ 10 mod 13)・{1,2} 波
  onset 501 (≡ 31 mod 47)・{1,2,3} 波 onset 510 (≡ 15 mod 33)。
- **3則とも [501,600] で違反ゼロ**:
  - 帯幅跳躍 23/23 (504, 508, 513, ..., 599)。k=71 以降
    **123連続的中**。
  - {1,2} 波 onset 15/15 (501, 508, 514, ..., 595)。全て新クラス
    {17,24,31,38,44,4,11} mod 47 内。k=393 以降 **18連続**。
  - {1,2,3} 波 onset 6/6 (510, 527, 543, 560, 576, 593)。クラス
    {15,32} mod 33。
- **新規転移なし**: [501,600] で depth2・depth3 とも転移なし。
  C9/C10 の旧則破れ認証: depth2 旧則の破れは [534, 581]
  (k ≡ 17 mod 47・k ≥ 393)、depth3 旧則の破れは [526, 559, 592]
  (k ≡ 31 mod 33・k ≥ 394) に正確で、Addendum 3 で発見した転移位置
  の延長と完全整合。
- 端点値: w(600)=138・depth2(600)=88・depth3(600)=35。

## 検証 (すべて機械検証・厳密整数)

- census_range.py: チェック C1..C10・**406チェック PASS・0失敗**・
  canonical md5 4cdeb4d029621cf8364d3ae87641660e・2回実行で
  byte-identical。
- C8 オーバーラップ: k=500 を別コード路径で再計算し、Addendum 3
  出版端点 (w=115・d2=73・d3=29・holes=[]) を再現。
- **12境界ピンを直接 (非テーブル) 路径で検証** (新規
  scripts/pins_k501_600.py・出力 output/pins_k501_600.json):
  k=504 (w 境界 2ピン)・k=501 (d2 境界 2ピン)・k=510 (d3 境界
  2ピン)・k=600 (w/d2/d3 境界 6ピン) の計12ピンが全てセンサス
  結果と符号一致。

## エピステミック状態

有限観測 (厳密整数センサス k ≤ 600・ただし k=674..676 は K8463
プローブで検証済み)。piecewise 則は k > 676 (674..676 を除く) では
予想であり全称定理ではない。11×11 空盤は UNKNOWN のまま。
verdicts 不消費。WIN/LOSS 判定は chain owner に残る。

## 次の判別予報 (k=601..700 向け)

- 帯幅: w(604)=139 (跳躍 604 ≡ 6 mod 13)、次 608, 612, 617, 621...
- {1,2} 波: onset 602 (≡ 38 mod 47)、次 608, 615, 622, 628, 635...
- {1,2,3} 波: onset 609 (≡ 15 mod 33)、次 626, 642, 659, 675...
- **第3転移の次の未検証候補: クラス17 onset 628** (k=675 は K8463
  で反証済み・後続 722, 769, 816)。
