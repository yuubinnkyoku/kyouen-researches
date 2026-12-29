---
id: K3748
title: 15パイル族 (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=13 スライスの完全解、特殊帯の 2j+3 到達と STEP0 衝突行、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - fifteen-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - fifteen-pile complete map
  - U family closed form
  - j=13 reference row solution
relations:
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
    target: K3733
artifacts:
  - research/experiments/cm7-fifteenpile-0310z-20261229/Umap.py
  - research/experiments/cm7-fifteenpile-0310z-20261229/verify_umap.py
  - research/experiments/cm7-fifteenpile-0310z-20261229/verify_uidentity.py
  - research/experiments/cm7-fifteenpile-0310z-20261229/verify_uextra.py
  - research/experiments/cm7-fifteenpile-0310z-20261229/verify_usat40.py
  - research/experiments/cm7-fifteenpile-0310z-20261229/output/verify_umap.txt
  - research/experiments/cm7-fifteenpile-0310z-20261229/output/verify_uidentity.txt
  - research/experiments/cm7-fifteenpile-0310z-20261229/output/verify_uextra.txt
  - research/experiments/cm7-fifteenpile-0310z-20261229/output/verify_usat40.txt
experiment: research/experiments/cm7-fifteenpile-0310z-20261229/
---

# K3748: 15パイル族 (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は Umap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。15パイル族を

U_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1^14) の子はちょうど:

- 石除去 (n≥2): (n−1,1^14) @ (R−1, z) → U_{w−1}(n−1, y)
- 1パイル除去: (n,1^13) @ (R−1, z+1) → T_{w−2}(n, y+1)   (T は K3747 定理T・既証明)
- z手 (y≥1): 1 ^ U_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

U_w(n,y) = mex( {U_{w−1}(n−1,y)} [n≥2] ∪ {T_{w−2}(n,y+1)} ∪ {1^U_w(n,y−1)} [y≥1] )

を engine に対して 52,740 セル検証、BAD=0。

## 定理 U (15パイル完全マップ)

[n odd]=n mod 2 (=安定値 c、j=13 奇)、B(n)=n+14+[n odd]、R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 76 点 (全 n≤15)**:
  (1,3): Zeros(14,1) / (1,7): Zeros(12,1) / (1,11): Zeros(10,1) / (1,15): Zeros(8,1) /
  (1,19): Zeros(6,1) / (1,23): Zeros(4,1) / (1,27): Zeros(2,1) /
  (2,4): Ones(13,0) / (2,6): C(0) / (2,8): Ones(11,0) / (2,10): C(0) /
  (2,12): Ones(9,0) / (2,14): C(0) / (2,16): Ones(7,0) / (2,17): C(0) /
  (2,20): Ones(5,0) / (2,24): Ones(3,0) / (2,28): Ones(1,0) /
  (3,5): SAT(B(3)) / (3,7): C(1) / (3,9): Zeros(10,1) / (3,11): C(1) /
  (3,13): Zeros(8,1) / (3,15): C(1) / (3,17): Zeros(6,1) / (3,21): Zeros(4,1) /
  (3,25): Zeros(2,1) / (3,29): Zeros(0,1) /
  (4,10): Ones(9,0) / (4,12): C(0) / (4,14): Ones(7,0) / (4,16): C(0) /
  (4,18): Ones(5,0) / (4,22): Ones(3,0) / (4,26): Ones(1,0) /
  (5,11): Zeros(10,1) / (5,15): Zeros(8,1) / (5,19): Zeros(6,1) /
  (5,23): Zeros(4,1) / (5,27): Zeros(2,1) /
  (6,12): Ones(9,0) / (6,14): C(0) / (6,16): Ones(7,0) / (6,18): C(0) /
  (6,20): Ones(5,0) / (6,21): C(0) / (6,24): Ones(3,0) / (6,28): Ones(1,0) /
  (7,13): SAT(B(7)) / (7,15): C(1) / (7,17): Zeros(6,1) / (7,19): C(1) /
  (7,21): Zeros(4,1) / (7,25): Zeros(2,1) / (7,29): Zeros(0,1) /
  (8,18): Ones(5,0) / (8,20): C(0) / (8,22): Ones(3,0) / (8,26): Ones(1,0) /
  (9,19): Zeros(6,1) / (9,23): Zeros(4,1) / (9,27): Zeros(2,1) /
  (10,20): Ones(5,0) / (10,22): C(0) / (10,24): Ones(3,0) / (10,25): C(0) / (10,28): Ones(1,0) /
  (11,21): SAT(B(11)) / (11,23): C(1) / (11,25): Zeros(2,1) / (11,29): Zeros(0,1) /
  (12,26): Ones(1,0) / (13,27): Zeros(2,1) /
  (14,28): Ones(1,0) / (14,29): C(0) /
  (15,29): SAT(B(15))  [= Zeros(0,1); SAT(30) ランプ可視 29<30]
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24,26,27,28}**:
  U = 2[R奇] (R<B(n)) / [n odd] (R≥B(n))
- **(B) 特殊 w∈{1,5,9,13,17,21,25,29}** (w=1+4i, i=0..7):
  n奇 → 1
  n偶 → 1 (y≤n+13−4i) / 2 (y=n+14−4i) / 0 (y≥n+15−4i)   [Ones(n+14−4i, 0)]
- **(E) n奇 (Zeros 型・偶数w), w≥30 偶数w**:
  - 偶数w, 30≤w≤n+13: U = 0 (y≤n−15) / 2 (y=n−14) / 1 (y≥n−13)
  - w=n+15/17/19/21/23/25/27: Zeros(n−16/−18/−20/−22/−24/−26/−28, 1)
  - その他 (偶数w>n+27・奇数w≥31): U = 1
- **(F) n偶 (Ones 型・奇数w), w≥31 奇数w**:
  - 奇数w, 31≤w≤n+13: U = 1 (y≤n−15) / 2 (y=n−14) / 0 (y≥n−13)
  - w=n+15/17/19/21/23/25/27: Ones(n−16/−18/−20/−22/−24/−26/−28, 0)
  - その他 (奇数w>n+27・偶数w≥30): U = 0

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。基底 R=0 は (A) SAT で R=0<B(n) → 0 = H(0,X,z)。

## 系

1. **安定化 (15パイル)**: w≥n+28 で U=[n odd] (階段最終段は w=n+27)。
   **塔の安定化境界 n+2j+2 が j≤13 で確認** (n+4, ..., n+28)。
2. **安定値 = [n≡j(2)] が j≤13 で確認** (j=13: [n odd])。
3. **j=13 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1^14) の値は U_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
4. **特殊 w が 2j+3=29 に到達** (j=5 以来)。w=29 では特殊値と SAT(2j+4)=SAT(30)
   反響が n≡3(4) で一致 ((3,29),(7,29),(11,29): Zeros(0,1), (15,29): SAT(B(15)))。
5. **STEP0 衝突行** (j=13 の新行タイプ): (2,17),(6,21),(10,25),(14,29)
   (n≡2(4), w=n+15)。特殊帯 k=0 で (B) 則 Ones(0,0)=2@y=0 が崩れ、
   実値は退化階段ステップ C(0)。j 偶数では k=0 特殊行が FAM/CROW 残差に載るため
   このタイプは現れない (j奇数専属・K3749 STEP0 条項)。
6. **準線形例外族則が 4 点 (j=10,11,12,13) で確定**:
   2k+w = 2j+4+[n奇]−2[n≡0,3(4)]、w ≡ n+2[j奇](4)、C 行 w ≡ n+2[j偶](4)・値 c、
   SAT(B(n)) 行 (3,5),(7,13),(11,21),(15,29) (n≡3(4), w=2n−1)。
7. **例外数 76** (F:3・G:6・I:13・J:10・L:16・M:23・N:26・P:32・Q:41・R:52・S:55・T:66・U:76)
   — 増加 4 ステップ連続 (52→55→66→76)。

## 証明 (飽和有限ケース検証、K3734〜K3747 と同じ手法)

1. **恒等式**: U_pred(親) = mex(U_pred(子たち)) を閉形式のみで全点検証
   (石子は U_pred(n−1,w−1,y)、1パイル子は T_pred(n,w−2,y+1) (K3747 正本)、
   z子は 1^U_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤30 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤32/38/44/72, y≤20/32/44/60) で
   シグネチャ 408 (297→328→370→408)、全窓 BAD=0 (合計 178,358 点)。
   エスカレーション n≤26 で +30 (438)・n≤30 で +27 (465)・n≤34 で +7 (472)・
   **n≤38 (424,650 点) で +0・n≤42 (543,942 点) で +0 → 472 飽和確定**
   (+0 が 2 窓連続・K3745 エスカレーション則どおり)。
4. **帰納**: 基底 R=0: U_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により U_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (U_pred vs engine) | n≤22, −8≤w≤70, y≤60 | 105,226 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤72, y≤60 | 178,358 |
| 飽和エスカレーション | n≤26/30/34/38/42 | 170,742 + 239,490 + 323,646 + 424,650 + 543,942 |
| ランダムスポット | n≤40, −10≤w≤100, y≤100 | 3,000 |
| automaton 再検証 | n≤12, −6≤w≤39, y≤95 | 52,740 |

## 発見の経緯

K3747 の直後に同じ手法を (n,1^14) に適用。行分類 (n≤22, −4≤w≤66, y≤150) で
**OTHER 行が 1 行もない**完全分解。メタ予想 (A)(B)(E)(F) との機械比較で
例外 76 点 (全 n≤15) を特定 (目視不使用)。準線形例外族則 (2k+w 則) が j=13 でも
完全成立し 4 点確定。特殊 w が j=5 以来 2j+3=29 に再到達し、w=29 で特殊値と
SAT(30) 反響の一致が観測。さらに特殊帯 k=0 での (B) 則崩壊 (STEP0 行) が
(n≡2(4), w=n+15) に 4 点出現 — これが K3749 統一則の STEP0 条項の直接の動機。
シグネチャは 4 窓で 408、n≤26 で +30・n≤30 で +27・n≤34 で +7 (472)・
n≤38/42 で +0 — 472 飽和確定。engine〜Tmap は K3747 kit と同一 SHA
(正本流用・MANIFEST で確認)。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) Umap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (472、n≤34 以降 n≤42 まで不変)、に依存する。
系 1〜7 の全 j 拡張は有限パターンからの予想であり未証明
(K3749 は j=1..13 までを engine 直接検証)。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
