---
id: K3752
title: 17パイル族 (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=15 スライスの完全解、STEP0 の復帰、2j+3 帰属のパリティ則、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - seventeen-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - seventeen-pile complete map
  - W family closed form
  - j=15 reference row solution
relations:
  - type: extends
    target: K3750
  - type: extends
    target: K3749
  - type: extends
    target: K3748
  - type: extends
    target: K3747
  - type: extends
    target: K3746
  - type: extends
    target: K3745
  - type: extends
    target: K3744
  - type: extends
    target: K3743
  - type: extends
    target: K3742
  - type: extends
    target: K3741
  - type: extends
    target: K3740
  - type: extends
    target: K3739
  - type: extends
    target: K3738
  - type: extends
    target: K3737
  - type: extends
    target: K3735
  - type: extends
    target: K3734
  - type: supports
    target: K3732
  - type: related
    target: K3751
artifacts:
  - research/experiments/cm7-seventeenpile-0448z-20261229/Wmap.py
  - research/experiments/cm7-seventeenpile-0448z-20261229/verify_wmap.py
  - research/experiments/cm7-seventeenpile-0448z-20261229/verify_widentity.py
  - research/experiments/cm7-seventeenpile-0448z-20261229/verify_wextra.py
  - research/experiments/cm7-seventeenpile-0448z-20261229/verify_wstab.py
  - research/experiments/cm7-seventeenpile-0448z-20261229/output/verify_wmap.txt
  - research/experiments/cm7-seventeenpile-0448z-20261229/output/verify_widentity.txt
  - research/experiments/cm7-seventeenpile-0448z-20261229/output/verify_wextra.txt
  - research/experiments/cm7-seventeenpile-0448z-20261229/output/verify_wstab.txt
experiment: research/experiments/cm7-seventeenpile-0448z-20261229/
---

# K3752: 17パイル族 (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は Wmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。17パイル族を

W_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1^16) の子はちょうど:

- 石除去 (n≥2): (n−1,1^16) @ (R−1, z) → W_{w−1}(n−1, y)
- 1パイル除去: (n,1^15) @ (R−1, z+1) → V_{w−2}(n, y+1)   (V は K3750 定理V・既証明)
- z手 (y≥1): 1 ^ W_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

W_w(n,y) = mex( {W_{w−1}(n−1,y)} [n≥2] ∪ {V_{w−2}(n,y+1)} ∪ {1^W_w(n,y−1)} [y≥1] )

を engine に対して 55,044 セル検証、BAD=0。

## 定理 W (17パイル完全マップ)

[n奇]=n mod 2 (=安定値 c、j=15 奇)、B(n)=n+16+[n奇]、R=y+w として、
全 R≥0, n≥1, y≥0:

- **例外 95 点 (全 n≤16・K3749 統一則 FAM/CROW/SATB/STEP0 から機械生成)**:
  FAM 68 行: w≡n+2(4) [j奇]・2n≤w≤33・
  2k+w=34+[n奇]−2[n≡0,3(4)] の Zeros(k,1) (n奇) / Ones(k,0) (n偶)。
  CROW 19 行: w≡n(4) [j奇]・w≥2n+1・定数 C([n奇]) (可視 SAT ランプ帯と
  非縮退特殊 w のみ例外化)。
  SATB 4 行: (3,5),(7,13),(11,21),(15,29): SAT(B(n))
  (n≡3(4)・w=2n−1<B(n)・j=14 と同一の 4 行)。
  **STEP0 4 行 (j奇で復帰)**: (4,21),(8,25),(12,29),(16,33):
  n偶・n≡0(4)・n≤16・w=n+17 (特殊帯 k=0) → C(0)。
  generic (B) 値 Ones(0,0)=2@y=0 が崩れる行 (K3748 j=13 の (2,17) 型)。
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24,26,27,28,30,31,32}**:
  W = 2[R奇] (R<B(n)) / [n奇] (R≥B(n))
- **(B) 特殊 w∈{1,5,9,13,17,21,25,29,33}** (w=1+4i, i=0..8・**9 元素**):
  n奇 → 1
  n偶 → Ones(n+16−4i, 0)   [k = n+16, n+12, ..., n−16]
- **(E) n奇 (Zeros 型・偶数w), w≥34 偶数w**:
  - 偶数w, 34≤w≤n+15: W = 0 (y≤n−17) / 2 (y=n−16) / 1 (y≥n−15)  [Zeros(n−16,1)]
  - w=n+17/19/21/23/25/27/29/31: Zeros(n−18/−20/−22/−24/−26/−28/−30/−32, 1)
  - その他: W = 1
- **(F) n偶 (Ones 型・奇数w), w≥35 奇数w**:
  - 奇数w, 35≤w≤n+15: W = 1 (y≤n−17) / 2 (y=n−16) / 0 (y≥n−15)  [Ones(n−16,0)]
  - w=n+17/19/21/23/25/27/29/31: Ones(n−18/−20/−22/−24/−26/−28/−30/−32, 0)
  - その他: W = 0

負の k の Ones(k)/Zeros(k) は自然に定数末尾に縮退し、小 n の定数ケースと整合する。
基底 R=0 は (A) SAT で R=0<B(n) → 0 = H(0,X,z)。

## 系

1. **安定化 (17パイル)**: w≥n+32 で W=[n奇] (階段最終段は w=n+31・8 段)。
   **塔の安定化境界 n+2j+2 が j≤15 で確認** (n+4, ..., n+32)。
   安定化 13,530 セル engine 直接検証 BAD=0。
2. **安定値 = [n≡j(2)] が j≤15 で確認** (j=15: [n奇])。
3. **j=15 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1^16) の値は W_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
4. **STEP0 行は j パリティで完全制御**: j奇でのみ出現 (j=13: 4 行・
   j=15: 4 行・j=14: 0 行)。n偶・n≡−j−1(4)・n≤j+1・w=n+j+2・C(0)。
5. **2j+3 の帰属は j パリティで完全決定**: j偶 → 2j+3≡3(4) で SAT 帯
   (j=8:19, j=10:23, j=12:27, j=14:31)、j奇 → ≡1(4) で特殊帯
   (j=5:13, j=7:17, j=9:21, j=11:25, j=13:29, j=15:33)。
   **K3750 系4「j=14 で初めて帯に入る」は誤り (本コミットで訂正)**。
6. **準線形例外族則が 6 点 (j=10..15) で確定**。
7. **例外数 95** (F:3・G:6・I:13・J:10・L:16・M:23・N:26・P:32・Q:41・R:52・
   S:55・T:66・U:76・V:93・W:95)。93→95 は過去最小ジャンプ (+2)。
   95 = 68 FAM + 19 CROW + 4 SATB + 4 STEP0 が則の領域計算と正確一致 (K3753)。

## 証明 (飽和有限ケース検証、K3734〜K3750 と同じ手法)

1. **恒等式**: W_pred(親) = mex(W_pred(子たち)) を閉形式のみで全点検証
   (石子は W_pred(n−1,w−1,y)、1パイル子は V_pred(n,w−2,y+1) (K3750 正本)、
   z子は 1^W_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤34 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤36/42/48/78, y≤20/32/44/60) で
   シグネチャ 362 (289→325→350→362)、全窓 BAD=0 (合計 192,338 点)。
   エスカレーション n≤26 (181,818 点)・n≤30 (254,070 点)・n≤34 (342,210 点)・
   n≤38 (447,678 点)・n≤42 (571,914 点) → **全て +0 → 362 飽和確定**
   (+0 が 5 窓連続・過去最長)。
4. **帰納**: 基底 R=0: W_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により W_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (W_pred vs engine) | n≤22, −8≤w≤74, y≤60 | 110,594 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤78, y≤60 | 192,338 |
| 飽和エスカレーション | n≤26/30/34/38/42 | 1,797,690 (+0 5 窓連続) |
| ランダムスポット | n≤40, −10≤w≤100, y≤100 | 2,980 |
| automaton 再検証 | n≤12, −6≤w≤41, y≤95 | 55,044 |
| 安定化 w≥n+32 | n≤22, n+32≤w≤n+46, y≤40 | 13,530 |
| 階段法則 n=18..22 | w=n+17..n+31, y≤40 | 3,075 |

実装注記: 17パイル族の engine 再帰木は lru_cache 全蓄積で OOM するため、
engine 直接比較は n ごとにキャッシュクリアして実行 (kit NOTES.md)。

## 発見の経緯

K3750/K3751 の直後に同じ手法を (n,1^16) に適用。行分類 (n≤16, −4≤w≤70,
y≤100) で OTHER 行ゼロの完全分解 (R<0 セルはモデル外として除外)。
generic は K3749 則 + 塔メタ則 (B=n+16+[n奇]・帯 {2,3,4,6..32}∖{1 mod 4}・
特殊 9 元素・プラトー n−16・階段 8 段・安定化 n+32) から予想どおり
初回比較で例外 95 点に一致 (セルレベル比較・比較器バグなし)。
例外表は則から機械生成 (gen_wmap.py・全行 engine assert)。
STEP0 の復帰 (4 行)・例外数 95・2j+3=33 の特殊帯到達がすべて
K3749 の j奇予想どおり (K3753 で価値検証)。
engine〜Vmap は K3750 kit と同一内容 (正本流用・MANIFEST で確認)。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) Wmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (362、n≤26 以降 n≤42 まで +0 5 窓連続)、に依存する。
系 1〜7 の全 j 拡張は有限パターンからの予想であり未証明
(K3749/K3751/K3753 は j=1..15 までを engine 直接検証)。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
