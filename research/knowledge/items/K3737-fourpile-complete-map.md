---
id: K3737
title: 4パイル族 (n,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=2 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - four-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - four-pile complete map
  - G family closed form
  - j=2 reference row solution
relations:
  - type: extends
    target: K3735
  - type: extends
    target: K3734
  - type: supports
    target: K3732
  - type: related
    target: K3733
  - type: related
    target: K3736
artifacts:
  - research/experiments/cm7-fourpile-0110z-20261229/gmap.py
  - research/experiments/cm7-fourpile-0110z-20261229/verify_gmap.py
  - research/experiments/cm7-fourpile-0110z-20261229/verify_gidentity.py
  - research/experiments/cm7-fourpile-0110z-20261229/verify_gextra.py
  - research/experiments/cm7-fourpile-0110z-20261229/output/verify_gmap.txt
  - research/experiments/cm7-fourpile-0110z-20261229/output/verify_gidentity.txt
  - research/experiments/cm7-fourpile-0110z-20261229/output/verify_gextra.txt
experiment: research/experiments/cm7-fourpile-0110z-20261229/
---

# K3737: 4パイル族 (n,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は gmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。4パイル族を

G_w(n,y) = H(y+w, (n,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1,1,1) の子はちょうど:

- 石除去 (n≥2): (n−1,1,1,1) @ (R−1, z) → G_{w−1}(n−1, y)
- 1パイル除去: (n,1,1) @ (R−1, z+1) → F_{w−2}(n, y+1)   (F は K3735 定理F・既証明)
- z手 (y≥1): 1 ^ G_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

G_w(n,y) = mex( {G_{w−1}(n−1,y)} [n≥2] ∪ {F_{w−2}(n,y+1)} ∪ {1^G_w(n,y−1)} [y≥1] )

を engine に対して 29,469 セル検証、BAD=0。

## 定理 G (4パイル完全マップ)

[n even]=1−n mod 2, B(n)=n+3+[n even], R=y+w として、全 R≥0, n≥1, y≥0:

- **(A) w≤0 または w∈{2,3,4}** (例外を除く): G = 2[R奇] (R<B(n)) / [n even] (R≥B(n))
  - X13 (n,w)=(1,3): G = 0 (定数) / X24 (n,w)=(2,4): G = 1 (定数)
- **(B) w=1**: n奇 → G = 1 (y≤n+2) / 2 (y=n+3) / 0 (y≥n+4) / n偶 → G = 1
- **(C) w=5**:
  - n偶: G = 1 / n=1: G = 1 (y≤1) / 2 (y=2) / 0 (y≥3) / n=3: G = 2 (y=0) / 0 (y≥1)
  - n奇≥5: G = 1 (y≤n−2) / 2 (y=n−1) / 0 (y≥n)
- **(D) w∈{6,7}**: G = 2[R奇] (R<B(n)) / [n even] (R≥B(n))
  - 例外 (n,w)=(2,6),(3,7): 境界 B(n)+2=8
- **(E) w≥8**:
  - n奇, w偶, w≤n+3:   G = 1 (y≤n−5) / 2 (y=n−4) / 0 (y≥n−3)
  - n奇, w=n+5:        G = 1 (y≤n−7) / 2 (y=n−6) / 0 (y≥n−5)
  - n奇, その他:       G = 0
  - n偶, w奇, 9≤w≤n+4: G = 0 (y≤n−5) / 2 (y=n−4) / 1 (y≥n−3)
  - n偶, w=n+5:        G = 0 (y≤n−7) / 2 (y=n−6) / 1 (y≥n−5)
  - n偶, その他:       G = 1

負の k の Ones(k)/Zeros(k) は自然に定数末尾に縮退し、小 n の定数ケースと整合
(例: n=3, w=8 → C(0)、n=4, w=9 → C(1)、n=6, w=11 → 2 at y=0)。
F 族 (K3735) との構造対応: 安定値が [n even] に反転、B(n)=B_F(n+1)、
プラトー幅が +1 (w≤n+3 / 奇数は n+4)、第 2 段が w=n+5 に +1 シフト。

## 系

1. **安定化 (4パイル)**: n≥2 で w≥n+6 (n=1 は w≥8) のとき G=[n even]。
   塔の安定化境界の並び: j=0 (n,1) は n+2 (K3734 定理E)、j=1 (n,1,1) は n+4
   (K3735)、j=2 (n,1,1,1) は n+6 → **境界 = n+2j+2** (1パイル追加ごとに +2)。
   (j≤2 で確認済みの有限パターンであり、全 j は未証明の予想。)
2. **j=2 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1,1,1) の値は G_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   j=0 (K3734)・j=1 (K3735) に続き、転写定理の参照行側が j=2 まで閉じた。
3. **塔の構造**: 族 (n,1^{j+1}) は 1パイル除去で (n,1^j) に落ちる。j=3 の族
   (n,1,1,1,1) の子は 石→同族・1パイル→G (本定理で既知)・z→同族 であり、
   同じ手法で帰納的に全 j の参照行が閉形式化できる見通し (次課題)。

## 証明 (飽和有限ケース検証、K3734/K3735 と同じ手法)

1. **恒等式**: G_pred(親) = mex(G_pred(子たち)) を閉形式のみで全点検証
   (石子は G_pred(n−1,w−1,y)、1パイル子は F_pred(n,w−2,y+1) (K3735 正本)、
   z子は 1^G_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数であり、子のパリティは
   親のパリティから決まる (石除去は w,n 反転、1パイル/F は w,y 反転、
   z手は y 反転)。分岐条件の定数はすべて |c|≤8 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤16/22/28/34, y≤20/32/44/60) で
   シグネチャ集合は 234 で飽和 (n≤10 で 233、n≤14 で +1、以降不変)。
   全窓で恒等式 BAD=0 (合計 103,650 点)。拡大窓 n≤26, w≤40, y≤70
   (89,518 点) でも 234 不変・BAD=0。
4. **帰納**: 基底 R=0: G_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R での engine 値は子の engine 値の mex であり、子はすべて R−1 なので
   強帰納により子の値 = 閉形式、恒等式 (全シグネチャで検証済み) により
   親の値 = 閉形式。よって G_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (G_pred vs engine) | n≤22, −8≤w≤34, y≤60 | 56,914 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤34, y≤60 | 103,650 |
| 拡大飽和窓 | n≤26, −8≤w≤40, y≤70 | 89,518 |
| ランダムスポット | n≤40, −10≤w≤60, y≤100 | 3,000 |
| automaton 再検証 | n≤11, −6≤w≤23, y≤89 | 29,469 |

## 発見の経緝

K3735 の直後に同じ手法を (n,1,1,1) に適用。行分類で (n,w)→行タイプの地図を
作ると、w≤4 は SAT 則 (境界 B(n)=n+3+[n even] = B_F(n+1))、w=1 は n奇
Ones(n+3) / n偶 C(1)、w=5 は n偶 C(1) / n奇 Ones(n−1) (小 n 例外 2 点)、
w∈{6,7} は SAT 則 (例外 2 点)、w≥8 はプラトー構造 (n奇: 偶数 w≤n+3 で
Ones(n−4)、w=n+5 で Ones(n−6)、他 C(0); n偶: 奇数 9≤w≤n+4 で Zeros(n−4)、
w=n+5 で Zeros(n−6)、他 C(1)) と完全に分解された。例外は (1,3), (2,4),
(1,5), (3,5), (2,6), (3,7) の 6 点 (いずれも SAT 則・プラトー境界の小さな破れ)。
F 族との差分はすべて「+1 シフトと安定値パリティ反転」として読める。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) gmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (234、n≤14 以降不変)、に依存する。
系 1 の「境界 = n+2j+2」の全 j 拡張は有限パターンからの予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
