---
id: K3735
title: 3パイル族 (n,1,1) の完全閉形式マップ (対角座標): 参照行 j=1 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - three-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - three-pile complete map
  - F family closed form
  - j=1 reference row solution
relations:
  - type: extends
    target: K3734
  - type: generalizes
    target: K3733
  - type: supports
    target: K3732
  - type: related
    target: K3728
  - type: related
    target: K3731
artifacts:
  - research/experiments/cm7-threepile-0300z-20261229/fmap.py
  - research/experiments/cm7-threepile-0300z-20261229/verify_fmap.py
  - research/experiments/cm7-threepile-0300z-20261229/verify_fidentity.py
  - research/experiments/cm7-threepile-0300z-20261229/verify_fextra.py
  - research/experiments/cm7-threepile-0300z-20261229/output/verify_fmap.txt
  - research/experiments/cm7-threepile-0300z-20261229/output/verify_fidentity.txt
  - research/experiments/cm7-threepile-0300z-20261229/output/verify_fextra.txt
experiment: research/experiments/cm7-threepile-0300z-20261229/
---

# K3735: 3パイル族 (n,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は fmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。3パイル族を

F_w(n,y) = H(y+w, (n,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1,1) の子はちょうど:

- 石除去 (n≥2): (n−1,1,1) @ (R−1, z) → F_{w−1}(n−1, y)
- 1パイル除去: (n,1) @ (R−1, z+1) → E_{w−2}(n, y+1)   (E は K3734 定理E)
- z手 (y≥1): 1 ^ F_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

F_w(n,y) = mex( {F_{w−1}(n−1,y)} [n≥2] ∪ {E_{w−2}(n,y+1)} ∪ {1^F_w(n,y−1)} [y≥1] )

を engine に対して 60,123 セル (環境リセット前後で 2 回の独立実行) 検証、BAD=0。

## 定理 F (3パイル完全マップ)

[n odd]=n mod 2, B(n)=n+2+[n odd], R=y+w として、全 R≥0, n≥1, y≥0:

- **(A) w=1**: n奇 → F=1 / n偶 → F = 1 (y≤n+1) / 2 (y=n+2) / 0 (y≥n+3)
- **(B) w≤0 または 2≤w≤4** (例外 X1, X2 を除く):
  F = 2[R奇] (R<B(n)) / [n odd] (R≥B(n))
  - X1 (n,w)=(1,3): F = 0 (y≤1) / 2 (y=2) / 1 (y≥3)
  - X2 (n,w)=(2,4): F = 1 (y=0) / 2 (y=1) / 0 (y≥2)
- **(C) w≥5**:
  - (n,w)=(3,5): F = 2[R奇] (R<6) / 1 (R≥6)
  - n偶, w奇, 5≤w≤n+1:  F = 1 (y≤n−3) / 2 (y=n−2) / 0 (y≥n−1)
  - n偶, w=n+3 (n≥4):    F = 1 (y≤n−5) / 2 (y=n−4) / 0 (y≥n−3)
  - n奇, w偶, 6≤w≤n+1:  F = 0 (y≤n−3) / 2 (y=n−2) / 1 (y≥n−1)
  - n奇, w=n+3 (n≥5):    F = 0 (y≤n−5) / 2 (y=n−4) / 1 (y≥n−3)
  - その他: F = [n odd]

## 系

1. **安定化 (3パイル)**: w≥n+4 (R≥z+n+4) で F=[n odd]。
   単一パイル安定化 T(n,z) (K3733・K3734 定理D) の 3パイル版。
2. **j=1 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1,1) (j=1) の値は F_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   j=0 スライス (k−1,1) の K3734 定理Eに続き、転写定理の参照行側が j=1 まで閉じた。
3. **塔の構造**: 族 (n,1^{j+1}) は 1パイル除去で (n,1^j) に落ちる。j=2 の族
   (n,1,1,1) の子は 石→同族・1パイル→F (本定理で既知)・z→同族 であり、
   同じ手法で帰納的に全 j の参照行が閉形式化できる見通し (次課題)。

## 証明 (飽和有限ケース検証、K3734 と同じ手法)

1. **恒等式**: F_pred(親) = mex(F_pred(子たち)) を閉形式のみで全点検証
   (子の F_pred は (n−1,w−1,y)/(w,n,y−1)、E_pred は K3734 正本)。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数であり、子のパリティは
   親のパリティから決まる (石除去は w,n パリティ反転、1パイル/E は y パリティ
   反転、z手は y パリティ反転)。分岐条件の定数はすべて |c|≤6 で有界。
3. **飽和**: 拡大窓 5 段階 (n≤10/14/18/22/26, w≤16/22/28/34/40, y≤20/32/44/60/70)
   のすべてでシグネチャ集合は 190 で不変 (最初の窓で既に飽和)。
   全窓で恒等式 BAD=0 (合計 193,000 点超、うち最大窓 89,518 点)。
4. **帰納**: 基底 R=0: F_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R での engine 値は子の engine 値の mex であり、子はすべて R−1 なので
   強帰納により子の値 = 閉形式、恒等式 (全シグネチャで検証済み) により
   親の値 = 閉形式。よって F_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (F_pred vs engine) | n≤22, −8≤w≤34, y≤60 | 56,914 |
| 恒等式+飽和 (5 窓) | 最大 n≤26, −8≤w≤40, y≤70 | 193,000+ |
| ランダムスポット | n≤40, −10≤w≤60, y≤100 | 3,000 |
| automaton 再検証 | n≤11, −6≤w≤23, y≤89 | 29,469 |

## 発見の経緝

行分類 (prefix + period-1 tail) で (n,w)→行タイプの地図を作ると、
w≤4 は SAT 則 (2[R奇], 境界 B(n)=n+2+[n odd])、w=1 は 1^a 2 0^∞ (n偶) / C(1) (n奇)、
w≥5 はプラトー構造 (n偶: 奇数 w≤n+1 で Ones(n−2), n奇: 偶数 w≤n+1 で Zeros(n−2)、
その後 w=n+3 に Ones/Zeros(n−4)、それ以外は定数 [n odd]) と完全に分解された。
例外は (1,3), (2,4), (3,5) の 3 点のみ (いずれも SAT 則の小さな破れ)。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) fmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (190、5 窓で不変)、に依存する。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
