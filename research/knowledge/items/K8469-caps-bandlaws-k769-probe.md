---
id: K8469
title: "CAPS bandlaws k=769 プローブ (有限観測): depth2 第3転移は k=769 でも発火せず。d2(769)=114 は現行則 floor((7k-25)/47) どおり (7×769−25 = 5358 = 47×114)。**4回連続のクラス17反証** (628 (K8465)・675 (K8463)・722 (K8466)・769 (本プローブ)) で K8462 の2点外挿系列は 0/4。k=769 は唯一の判別点 (d2(768)=113・d2(770)=114 は両仮説で共通)。副次チェック (センサス前線 k=723 の 45..47 k 先): w(768)=w(769)=w(770)=177 (w_law どおり)・d3 3点とも 45 (d3_law どおり・onset なし)・holes=[]。検証: probe_k769.py 15チェック PASS・canonical md5 7e189c53806a1d9198ffd205aa90429d・2回実行 byte-identical・18ピンを直接 (非テーブル) 路径で検証 (テーブル路径と厳密整数として完全一致)。次のクラス17 onset: 816, 863, 910。ソフト観察 (予想として主張しない): 4/4 連続反証は k=393 の反転が depth2 の最後の転移である可能性と整合"
kind: empirical-law
status: observed
topics: [caps-counting-class-theory, cross-divisor-problem, band-structure, empirical-law, depth2-wave, piecewise-law, third-transition-search, class-17-onset, forecast-verification, probe, boundary-pins, falsification]
relations:
  - extends K8466
  - extends K8463
  - extends K8455
  - falsifies-in-part K8462
---

# CAPS bandlaws k=769 プローブ: 第4連続クラス17反証

## 実行 (1615z fast lane・2027-01-01)

Addendum 9 (K8468) が指摘した次のクラス17 onset k=769 (m=114) に
おける depth2 第3転移の判定プローブを probe_k769.py で実行した
(k ∈ {768, 769, 770}・t ≤ 770・行 a ∈ [769, 951]・厳密整数)。
k=769 は現行則 floor((7k-25)/47) が増加する点 (5358 = 47×114) で
あり旧形式 floor((7k-26)/47) は増加しない点 (5357 = 47×113+46) なので
唯一の判別点である。

## 結果

- **判定: 第3転移なし。d2(769) = 114** — 現行則が維持される。
  **4回連続のクラス17反証** (628, 675, 722, 769)。K8462 の
  2点外挿 (m=16 → m=58 → …) が予想する転移系列は 4点連続で外れている。
- 副次チェック: w(768)=w(769)=w(770)=177 (w_law どおり・k=768 の
  跳躍は w(767) が未実測のため判定外)・d3 3点とも 45 (d3_law
  どおり)・holes=[] (3点とも)。
- 次のクラス17 onset (第3転移の次候補): 816, 863, 910。

## 検証 (すべて機械検証・厳密整数)

- probe_k769.py: **15チェック PASS・0失敗**・canonical md5
  7e189c53806a1d9198ffd205aa90429d・2回実行 byte-identical。
- **18ピンを直接 (非テーブル) 路径で検証** (3 k × w/d2/d3 境界
  2ピンずつ): テーブル路径と厳密整数として完全一致。

## エピステミック状態

有限観測 (厳密整数プローブ・センサスは k ≤ 723 で連続 +
プローブ点 768..770)。第3転移の不在は k=769 についてのみ確定
(816, 863, 910 は未検証)。ソフト観察 (予想として主張しない):
4/4 連続反証は k=393 の反転が depth2 の最後の転移である可能性と
整合する。11×11 空盤は UNKNOWN のまま。verdicts 不消費。
WIN/LOSS 判定は chain owner に残る。
