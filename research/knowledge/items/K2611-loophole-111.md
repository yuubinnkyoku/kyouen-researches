---
id: K2611
title: "q0=111 は loophole（first(111) の正確な値なしで確定）: ncut5min(minM(111)=318,934,025)=306 > first(111) ≤ 300（in-range witness M=345,153,125=5⁵·17·73·89・span 299・ncut5=300・独立検証 7/7 PASS）・gap ≥ 6・奇数帯 3 例目の loophole（81 gap 20・89 gap 1 に続き）・in-range 型（witness M ≤ 4e8・164 の out-of-range 型と対照）・first(111) の正確な値と gap の確定は 0235z 一括キャンペーンに委任"
kind: proposition
status: proved
topics:
- loophole
- minM
- first-appearance
- odd-band
- number-theory
aliases:
- q0=111 is a loophole, determined WITHOUT the exact value of first(111): minM(111)=318,934,025 (exhaustive FIRSTHIT F-scan [1,4e8], K2609 corollary) has ncut5min=306 over all its primitive >=5-point classes (r2=192 representations, 16 classes, loophole_check.py), while an explicit in-range witness circle M=345,153,125=5^5*17*73*89 (all primes 1 mod 4, family F, v2=0), w0=(98,85), gives a primitive 5-point class with span 299, ncut5=300, so first(111) <= 300 < 306; loophole with gap >= 6
- third odd-band loophole after 81 (gap 20) and 89 (gap 1); the winner M* is NOT minM (M* <= 345,153,125); in-range flavor: the beating witness has M within the scanned band, unlike 164 whose first-witness M=461,563,345 exceeds the 4e8 scan bound
- part1 (0445z) had flagged 111 as a loophole CANDIDATE pending first(111); this item sharpens it to a determination: the candidate condition ncut5min(minM) > bestNcut5(scan) is itself sufficient, since bestNcut5 is achieved by an explicit witness and hence bounds first from above
relations:
- type: depends_on
  target: K2609
  note: 奇数 q0 での minM の族 F 制限（K2560(ii) minM 側帰着）が minM(111)=318,934,025 の全称確定の理論的基礎
- type: extends
  target: K2610
  note: 同一セッション（0445z part1 スキャンデータ + part2 loophole_check）からの系・part1 README の「111 は loophole の可能性あり」を確定に格上げ
- type: related
  target: K2588
  note: 164 loophole（out-of-range 型: witness M=461,563,345 > 4e8）との対照・111 は in-range 型（witness M ≤ 4e8）で F 走査の bestNcut5 が直接 first の上界になる
- type: related
  target: K2594
  note: 81 gap 20・89 gap 1 に続き奇数帯 3 例目・gap ≥ 6 は 89 の 1 と 81 の 20 の間
artifacts:
- path: research/experiments/odd-band-minm-slab-firsts-0445z-20261218/outputs/loophole-111-0445z.json
  role: proof
  note: 111 loophole 確定の分析レコード（minM・ncut5min・witness・determination・gap 境界・文脈）
- path: research/experiments/odd-band-minm-slab-firsts-0445z-20261218/outputs/scan-nonnull-4e8.json
  role: data
  note: witness レコードの出典（st[111].best: M=345,153,125・ncut5=300・span 299・w0=(98,85)・5 点）
- path: research/experiments/odd-band-minm-slab-firsts-0445z-20261218/outputs/loophole-0445z.json
  role: verifier
  note: ncut5min(minM)=306 の出典（loophole_check.py・r2=192・nPrimGe5_py=16・独立 Python 類解析）
- path: research/experiments/odd-band-minm-slab-firsts-0445z-20261218/README.md
  role: proof
  note: 主結果④（111 loophole 確定）・検証 7/7・0235z レーンへの委任明記
---

# q0=111 は loophole（gap ≥ 6・first(111) の正確な値なしで確定）

## 命題

**q0=111 は loophole である**: すなわち ncut5min(minM(111)) > first(111)。
具体的には

- minM(111) = 318,934,025（FIRSTHIT F 走査 [1,4e8]・K2609 の系で網羅的）
- ncut5min(minM) = 306（minM の全原始≥5 類の完全解析・r2=192・16 類）
- first(111) ≤ 300（明示 witness・下記）
- ゆえに **gap = 306 − first(111) ≥ 6**（first(111) ∈ (?, 300]）

## 証明

1. **minM 側**: F 走査 [1,4e8]（part1・アンカー 14/14）で
   minM(111)=318,934,025 が全称確定（奇数 q0 での minM の族 F 制限・
   K2609 の系）。loophole_check.py（独立 Python・列挙コードと非共有）が
   minM の 192 個の表現から 16 個の原始≥5 類を再構築し、
   ncut5min = 306 を計算。
2. **first 上界**: witness 円 M=345,153,125=5⁵·17·73·89（素因数すべて
   ≡1 mod 4・族 F・v2=0）・w0=(98,85) が原始的な 5 点類
   [[−49,−159],[109,−127],[−92,140],[−97,−135],[168,10]]
   （span 299・ncut5=300）を持つ。ゆえに first(111) ≤ 300。
3. 306 > 300 ≥ first(111) なので loophole。∎

## witness の独立検証（7/7 PASS）

scan コードと非共有の直接計算で: (1) 5 点すべてが円上
（(111·Px−98)²+(111·Py−85)²=M）・(2) denomExact
（gcd(98 mod 111, 85 mod 111, 111)=1）・(3) span 299・ncut5 300・
(4) M の素因数すべて 1 mod 4・(5) box [−299,299]² 全走査で
ちょうどこの 5 点（過不足なし）・(6) minM は F 走査（part1）・
(7) ncut5min(minM)=306（loophole_check.py）。

## 帰結・文脈

- **奇数帯 3 例目の loophole**: 81（gap 20）・89（gap 1）に続き。
  偶数帯は 78（gap 8）・82（gap 2）・164（gap 3）。
- **in-range 型**: 111 の勝者 witness は M=345,153,125 ≤ 4e8 で
  F 走査の bestNcut5（=300）がそのまま first の上界になる。
  164（out-of-range 型: witness M=461,563,345 > 4e8・走査の
  bestNcut5=194 > first=191）との対照。loophole には
  （少なくとも）2 つの実現型がある。
- **M\* ≠ minM**: 勝者円の M は minM でない（M\* ≤ 345,153,125）。
  K2610 の 4 分母（101/107/109/131・M\*=minM）と対照的に、
  minM 円が first を達成するかどうかは分母ごとに変わる。
- **first(111) の正確な値**: 0235z レーンの一括キャンペーン
  （7823c561・クレーム済み）に委任。本項は first(111) ≤ 300・
  gap ≥ 6・loophole 確定のみを主張。0235z の列挙は
  s=299 で minSpan5=299・括弧 s=298 NO_CONFIG なら
  first(111)=300・gap ちょうど 6 となる見込み。

## 限界・エピステミック状態

- loophole 判定は全称（両要素とも全称確定: minM は F 走査網羅性・
  ncut5min は完全類解析・first 上界は明示 witness）。
- first(111) の正確な値・gap の正確な値は本項では確定しない
  （委任先: 0235z）。
- 103,105,115,117,121,123,125,129,133,139 は ncut5min(minM) =
  bestNcut5（in-range に minM 円より良い witness なし）のため
  in-range データだけでは loophole 判定不能（out-of-range witness
  の存在は F 走査では排除できない・164 型）。
  first 確定時に判定。
- 11×11 空盤は UNKNOWN 不変。check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
