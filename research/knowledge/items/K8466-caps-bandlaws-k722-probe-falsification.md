---
id: K8466
title: "CAPS bandlaws depth2 第3転移候補 k=722 (m=107) の反証 (厳密整数プローブ・3点連続反証): K8465 が次の未検証候補としたクラス17 onset k=722 (7×722−25 = 5029 = 47×107) を probe_k722.py で直接判別した結果、depth2(722) = 107 = 現行則 floor((7k−25)/47) であり転移なし。depth2(721)=106・depth2(723)=107 は両仮説で共通なので k=722 が唯一の判別点だった。これで第3転移候補は 628 (K8465)・675 (K8463)・722 (本プローブ) の3点連続反証。軟らかい観察 (予想ではない): 3/3 連続反証は「k=393 の反転が最後の転移で現行則が終局的」という可能性と整合するが、有限検証では決定不能。次候補は 769, 816, 863, 910...。同時に遠方外挿検証 (連続センサス frontier k=676 の +45 先) にも成功: w(721)=166 (跳躍 721 ≡ 6 mod 13・Addendum 6 予報どおり)・w(722)=w(723)=166 = floor(3(k−1)/13) どおり・depth3(721..723)=42 = floor((2k−30)/33) どおり (onset なし・次は 725 ≡ 32 mod 33)・holes = []。検証: 15チェック PASS・canonical md5 1af5acc4b3bdbc8f8e0fd2dd90f058d8・18ピン直接 (非テーブル) 路径で厳密整数一致 (最大 ~2600桁)・2回実行 byte-identical"
kind: empirical-law
status: observed
topics: [caps-counting-class-theory, cross-divisor-problem, band-structure, phase-transition, empirical-law, third-transition-hunt, k722-falsified, three-consecutive-falsifications, depth2-wave, bandwidth-law, depth3-wave, far-extrapolation-check, single-point-discriminator, probe-k722]
relations:
  - extends K8465
  - extends K8463
  - extends K8462
  - depends-on K8455
---

# CAPS bandlaws depth2 第3転移候補 k=722 の反証 (3点連続)

## 判別プローブ (1615z fast lane・2027-01-01)

K8465 (Addendum 6) が次の未検証候補としたクラス17 onset
k=722 (m=107・7×722−25 = 5029 = 47×107) を、scripts/probe_k722.py
で直接判別した。構造は K8463 と同じ単点判別:

- 仮説 H0 (転移なし): depth2(722) = floor(5029/47) = 107 (現行則)
- 仮説 H1 (第3転移): depth2(722) = floor(5028/47) = 106 (反転則
  floor((7k−26)/47))
- depth2(721) = 106・depth2(723) = 107 は両仮説で共通 → k=722 が
  唯一の判別点。

## 結果: 反証 (3点連続)

**depth2(722) = 107**。k=722 でも転移なし。第3転移候補は
628 (K8465)・675 (K8463)・722 (本プローブ) の**3点連続で反証**。
次の候補は 769, 816, 863, 910... (各点 ~4分で単点判別可能)。

**軟らかい観察 (予想として主張するものではない)**: 3/3 連続反証は
「k=393 の反転が最後の転移であり、現行則 floor((7k−25)/47) が
終局的」という可能性と整合する。ただし有限検証では決定不能で
あり、全称主張ではない。

## 遠方外挿検証 (bonus・frontier+45)

k=721..723 の完全センサス (連続センサス frontier k=676 の +45 先):

- w(721)=166 (跳躍 721 ≡ 6 mod 13・Addendum 6 予報どおり)・
  w(722)=w(723)=166 = floor(3(k−1)/13) どおり。
- depth3(721)=depth3(722)=depth3(723)=42 = floor((2k−30)/33)
  どおり (onset なし・次は 725 ≡ 32 mod 33)。
- holes = [] (全 k)。

## 検証 (すべて機械検証・厳密整数)

- probe_k722.py: 15チェック PASS・0失敗 (P1 w 則・P3 depth3 則・
  P4 holes・P2a/b/c depth2 判別の両側・P5 depth3 一定・P6/P7 ピン)。
- 18ピン (各 k の band end・depth2・depth3 境界の行) を直接
  (非テーブル) diff 路径で計算し、テーブル路径と厳密整数一致
  (最大 ~2600桁)・符号も全て予想どおり。
- canonical md5 1af5acc4b3bdbc8f8e0fd2dd90f058d8・2回実行で
  byte-identical。
- テーブル pickle (~200MB・a ∈ [722,893]・t ≤ 723) はチャンク
  ビルド用で出版対象外。

## エピステミック状態

有限厳密整数計算による単点判別 (k=721..723)。k=722 での非転移は
確定的 (その1点についての全称)。第3転移の存在・非存在は open。
11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 判定は
chain owner に残る。

## 次の判別課題

1. k=677..700 センサス (Addendum 6 予報: w(677)=156・{1,2} 波
   onset 682・{1,2,3} 波 onset 692・prev seed は k=676 端点
   w=155・d2=100・d3=40)。
2. 第3転移探索の続行: 769, 816, 863, 910... を順次プローブ。
3. depth3 の第2転移の有無 (予測手段なし・転移1点のみ)。
