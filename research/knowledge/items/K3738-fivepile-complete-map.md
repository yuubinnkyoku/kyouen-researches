---
id: K3738
title: 5パイル族 (n,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=3 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - five-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - five-pile complete map
  - I family closed form
  - j=3 reference row solution
relations:
  - type: extends
    target: K3737
  - type: extends
    target: K3735
  - type: extends
    target: K3734
  - type: supports
    target: K3732
  - type: related
    target: K3733
artifacts:
  - research/experiments/cm7-fivepile-0115z-20261229/imap.py
  - research/experiments/cm7-fivepile-0115z-20261229/verify_imap.py
  - research/experiments/cm7-fivepile-0115z-20261229/verify_iidentity.py
  - research/experiments/cm7-fivepile-0115z-20261229/verify_iextra.py
  - research/experiments/cm7-fivepile-0115z-20261229/output/verify_imap.txt
  - research/experiments/cm7-fivepile-0115z-20261229/output/verify_iidentity.txt
  - research/experiments/cm7-fivepile-0115z-20261229/output/verify_iextra.txt
experiment: research/experiments/cm7-fivepile-0115z-20261229/
---

# K3738: 5パイル族 (n,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は imap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。5パイル族を

I_w(n,y) = H(y+w, (n,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1,1,1,1) の子はちょうど:

- 石除去 (n≥2): (n−1,1,1,1,1) @ (R−1, z) → I_{w−1}(n−1, y)
- 1パイル除去: (n,1,1,1) @ (R−1, z+1) → G_{w−2}(n, y+1)   (G は K3737 定理G・既証明)
- z手 (y≥1): 1 ^ I_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

I_w(n,y) = mex( {I_{w−1}(n−1,y)} [n≥2] ∪ {G_{w−2}(n,y+1)} ∪ {1^I_w(n,y−1)} [y≥1] )

を engine に対して 29,469 セル検証、BAD=0。

## 定理 I (5パイル完全マップ)

[n odd]=n mod 2, B(n)=n+4+[n odd] (=B_G(n+1)), R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 13 点**:
  (1,3): Zeros(4,1) / (1,6),(1,8),(3,7),(3,8): C(1) / (1,7): Zeros(2,1) /
  (3,5): SAT(B(3)) / (3,9): SAT(B(3)+2) / (2,4): Ones(3,0) / (2,6),(2,7): C(0) /
  (2,8): Ones(1,0) / (4,8): C(0)
- **(A) w≤0 または w∈{2,3,4,6,7,8}**: I = 2[R奇] (R<B(n)) / [n odd] (R≥B(n))
- **(B) w=1**: n奇 → 1 / n偶 → 1 (y≤n+3) / 2 (y=n+4) / 0 (y≥n+5)
- **(C) w=5**: n奇 → 1 / n偶 → 1 (y≤n−1) / 2 (y=n) / 0 (y≥n+1)
- **(D) n奇, w≥9**:
  - 偶数w, 10≤w≤n+3: I = 0 (y≤n−5) / 2 (y=n−4) / 1 (y≥n−3)
  - w=n+5: I = 0 (y≤n−7) / 2 (y=n−6) / 1 (y≥n−5)
  - w=n+7: I = 0 (y≤n−9) / 2 (y=n−8) / 1 (y≥n−7)
  - その他: I = 1
- **(E) n偶, w≥9**:
  - 奇数w, 9≤w≤n+3: I = 1 (y≤n−5) / 2 (y=n−4) / 0 (y≥n−3)
  - w=n+5: I = 1 (y≤n−7) / 2 (y=n−6) / 0 (y≥n−5)
  - w=n+7: I = 1 (y≤n−9) / 2 (y=n−8) / 0 (y≥n−7)
  - その他: I = 0

負の k の Ones(k)/Zeros(k) は自然に定数末尾に縮退し、小 n の定数ケースと整合
(例: n=6, w=11=n+5 → Ones(0,0)=2 at y=0、n=4, w=9=n+5 → C(0))。
例外 13 点は「階段ステップ (w≥n+5) が SAT 帯 {6,7,8}・特殊 w∈{1,5} と衝突する
小 n」8 点と SAT 則の小さな破れ 5 点にちょうど分解される。
F (K3735)・G (K3737) との構造対応: B は 1 ずつシフト (B_I(n)=B_G(n+1)=B_F(n+2)
の偶奇反転形)、SAT 帯は {2,3,4} → {2,3,4,6,7,8} に拡大、特殊 w は {1} → {1,5} →
{1,5,9} (n奇では C(1)、n偶では Ones)、階段は 2 段 → 3 段 (n−4, n−6, n−8)。

## 系

1. **安定化 (5パイル)**: w≥n+8 で I=[n odd] (階段最終段は w=n+7)。
   塔の安定化境界: j=0: n+2・j=1: n+4・j=2: n+6・j=3: n+8 →
   **境界 = n+2j+2 が j≤3 で確認** (全 j は未証明の予想)。
2. **安定値のパリティ**: j=1: [n odd]・j=2: [n even]・j=3: [n odd] →
   **安定値 = [n ≡ j (mod 2)] が j≤3 で確認** (全 j は予想)。
3. **j=3 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1,1,1,1) の値は I_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   j=0 (K3734)・j=1 (K3735)・j=2 (K3737) に続き、転写定理の参照行側が j=3 まで閉じた。
4. **塔の構造と例外の増加**: 族 (n,1^{j+1}) は 1パイル除去で (n,1^j) に落ちる。
   j=4 の族 (n,1,1,1,1,1) の子は 石→同族・1パイル→I (本定理で既知)・z→同族。
   ただし例外数は F: 3点・G: 6点・I: 13点と増加傾向にあり、全 j 定理化には
   例外構造 (階段×SAT帯衝突) の一般則の定式化が必要 (次課題)。

## 証明 (飽和有限ケース検証、K3734/K3735/K3737 と同じ手法)

1. **恒等式**: I_pred(親) = mex(I_pred(子たち)) を閉形式のみで全点検証
   (石子は I_pred(n−1,w−1,y)、1パイル子は G_pred(n,w−2,y+1) (K3737 正本)、
   z子は 1^I_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数であり、子のパリティは
   親のパリティから決まる (石除去は w,n 反転、1パイル/G は w,y 反転、
   z手は y 反転)。分岐条件の定数はすべて |c|≤9 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤16/22/28/36, y≤20/32/44/60) で
   シグネチャ集合は 286 で飽和 (n≤10 で 276、n≤14 で +10、以降不変)。
   全窓で恒等式 BAD=0 (合計 106,334 点)。拡大窓 n≤26, w≤42, y≤70
   (93,210 点) でも 286 不変・BAD=0。
4. **帰納**: 基底 R=0: I_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R での engine 値は子の engine 値の mex であり、子はすべて R−1 なので
   強帰納により子の値 = 閉形式、恒等式 (全シグネチャで検証済み) により
   親の値 = 閉形式。よって I_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (I_pred vs engine) | n≤22, −8≤w≤36, y≤60 | 59,598 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤36, y≤60 | 106,334 |
| 拡大飽和窓 | n≤26, −8≤w≤42, y≤70 | 93,210 |
| ランダムスポット | n≤40, −10≤w≤60, y≤100 | 3,000 |
| automaton 再検証 | n≤11, −6≤w≤23, y≤89 | 29,469 |

## 発見の経緝

K3737 の直後に同じ手法を (n,1,1,1,1) に適用。行分類 (n≤22, −4≤w≤32, y≤150) で
**OTHER 行が 1 行もない**完全分解を得た: SAT 帯は {2,3,4,6,7,8} (w=5 が n偶で
Ones(n) に分裂)、特殊 w∈{1,5,9}、階段は 3 段 (Zeros/Ones(n−4) at プラトー、
(n−6) at w=n+5、(n−8) at w=n+7)。分類器の SAT/Ones/Zeros 優先順位により
Ones(0,0) が SAT(B') と二重表記される点 (n=6 w=11, n=8 w=15, n=7 w=12,
n=9 w=16) は値として同一であることを確認済み。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) imap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (286、n≤14 以降不変)、に依存する。
系 1・2 の全 j 拡張 (n+2j+2・[n≡j(2)]) は有限パターンからの予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
