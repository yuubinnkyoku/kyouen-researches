---
id: K3747
title: 14パイル族 (n,1,1,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=12 スライスの完全解、準線形例外族則の3点確定、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - fourteen-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - fourteen-pile complete map
  - T family closed form
  - j=12 reference row solution
relations:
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
  - research/experiments/cm7-fourteenpile-0250z-20261229/Tmap.py
  - research/experiments/cm7-fourteenpile-0250z-20261229/verify_tmap.py
  - research/experiments/cm7-fourteenpile-0250z-20261229/verify_tidentity.py
  - research/experiments/cm7-fourteenpile-0250z-20261229/verify_textra.py
  - research/experiments/cm7-fourteenpile-0250z-20261229/verify_tsat38.py
  - research/experiments/cm7-fourteenpile-0250z-20261229/output/verify_tmap.txt
  - research/experiments/cm7-fourteenpile-0250z-20261229/output/verify_tidentity.txt
  - research/experiments/cm7-fourteenpile-0250z-20261229/output/verify_textra.txt
  - research/experiments/cm7-fourteenpile-0250z-20261229/output/verify_tsat38.txt
experiment: research/experiments/cm7-fourteenpile-0250z-20261229/
---

# K3747: 14パイル族 (n,1,1,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は Tmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。14パイル族を

T_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1^13) の子はちょうど:

- 石除去 (n≥2): (n−1,1^13) @ (R−1, z) → T_{w−1}(n−1, y)
- 1パイル除去: (n,1^12) @ (R−1, z+1) → S_{w−2}(n, y+1)   (S は K3746 定理S・既証明)
- z手 (y≥1): 1 ^ T_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

T_w(n,y) = mex( {T_{w−1}(n−1,y)} [n≥2] ∪ {S_{w−2}(n,y+1)} ∪ {1^T_w(n,y−1)} [y≥1] )

を engine に対して 47,268 セル検証、BAD=0。

## 定理 T (14パイル完全マップ)

[n even]=1−n mod 2, B(n)=n+13+[n even], R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 66 点 (全 n≤11)**:
  (1,3): C(0) / (1,5): Ones(12,0) / (1,7): C(0) / (1,9): Ones(10,0) / (1,11): C(0) /
  (1,13): Ones(8,0) / (1,17): Ones(6,0) / (1,21): Ones(4,0) / (1,25): Ones(2,0) /
  (2,4): C(1) / (2,6): Zeros(11,1) / (2,8): C(1) / (2,10): Zeros(9,1) / (2,12): C(1) /
  (2,14): Zeros(7,1) / (2,18): Zeros(5,1) / (2,22): Zeros(3,1) / (2,26): SAT(28) /
  (3,5): SAT(B(3)) / (3,7): Ones(10,0) / (3,9): C(0) / (3,11): Ones(8,0) / (3,13): C(0) /
  (3,15): Ones(6,0) / (3,17): C(0) / (3,19): Ones(4,0) / (3,23): Ones(2,0) / (3,27): SAT(28) /
  (4,10): C(1) / (4,12): Zeros(7,1) / (4,14): C(1) / (4,16): Zeros(5,1) /
  (4,20): Zeros(3,1) / (4,24): SAT(26) /
  (5,11): C(0) / (5,13): Ones(8,0) / (5,15): C(0) / (5,17): Ones(6,0) /
  (5,21): Ones(4,0) / (5,25): Ones(2,0) /
  (6,12): C(1) / (6,14): Zeros(7,1) / (6,16): C(1) / (6,18): Zeros(5,1) /
  (6,22): Zeros(3,1) / (6,26): SAT(28) /
  (7,13): SAT(B(7)) / (7,15): Ones(6,0) / (7,17): C(0) / (7,19): Ones(4,0) /
  (7,21): C(0) / (7,23): Ones(2,0) / (7,27): SAT(28) /
  (8,18): C(1) / (8,20): Zeros(3,1) / (8,24): SAT(26) /
  (9,19): C(0) / (9,21): Ones(4,0) / (9,25): Ones(2,0) /
  (10,20): C(1) / (10,22): Zeros(3,1) / (10,26): SAT(28) /
  (11,21): SAT(B(11)) / (11,23): Ones(2,0) / (11,25): C(0) / (11,27): SAT(28)
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24,26,27}**:
  T = 2[R奇] (R<B(n)) / [n even] (R≥B(n))
- **(B) 特殊 w∈{1,5,9,13,17,21,25}** (w=1+4i, i=0..6):
  n偶 → 1
  n奇 → 1 (y≤n+12−4i) / 2 (y=n+13−4i) / 0 (y≥n+14−4i)   [Ones(n+13−4i, 0)]
- **(E) n偶 (Zeros 型・奇数w)**:
  - 奇数w, 29≤w≤n+13: T = 0 (y≤n−15) / 2 (y=n−14) / 1 (y≥n−13)
  - w=n+15: T = 0 (y≤n−17) / 2 (y=n−16) / 1 (y≥n−15)
  - w=n+17: T = 0 (y≤n−19) / 2 (y=n−18) / 1 (y≥n−17)
  - w=n+19: T = 0 (y≤n−21) / 2 (y=n−20) / 1 (y≥n−19)
  - w=n+21: T = 0 (y≤n−23) / 2 (y=n−22) / 1 (y≥n−21)
  - w=n+23: T = 0 (y≤n−25) / 2 (y=n−24) / 1 (y≥n−23)
  - w=n+25: T = 0 (y≤n−27) / 2 (y=n−26) / 1 (y≥n−25)
  - その他 (奇数w>n+25・偶数w≥28): T = 1
- **(F) n奇 (Ones 型・偶数w)**:
  - 偶数w, 28≤w≤n+13: T = 1 (y≤n−15) / 2 (y=n−14) / 0 (y≥n−13)
  - w=n+15: T = 1 (y≤n−17) / 2 (y=n−16) / 0 (y≥n−15)
  - w=n+17: T = 1 (y≤n−19) / 2 (y=n−18) / 0 (y≥n−17)
  - w=n+19: T = 1 (y≤n−21) / 2 (y=n−20) / 0 (y≥n−19)
  - w=n+21: T = 1 (y≤n−23) / 2 (y=n−22) / 0 (y≥n−21)
  - w=n+23: T = 1 (y≤n−25) / 2 (y=n−24) / 0 (y≥n−23)
  - w=n+25: T = 1 (y≤n−27) / 2 (y=n−26) / 0 (y≥n−25)
  - その他 (偶数w>n+25・奇数w≥29): T = 0

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。基底 R=0 は (A) SAT で R=0<B(n) → 0 = H(0,X,z)。
k=0 の最終段 (w=n+25) は行分類上 SAT(w+1) ≡ Zeros(0,1)/Ones(0,0) に帰着する。

## 系

1. **安定化 (14パイル)**: w≥n+26 で T=[n even] (階段最終段は w=n+25)。
   **塔の安定化境界 n+2j+2 が j≤12 で確認** (n+4, ..., n+26)。
2. **安定値 = [n≡j(2)] が j≤12 で確認** (j=12: [n even])。
3. **j=12 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1^13) の値は T_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   転写定理の参照行側が j=12 まで閉じた。
4. **準線形例外族則が 3 点 (j=10,11,12) で確定**:
   階段型例外行 (Ones: n奇 / Zeros: n偶) は
   2k+w = 2j+4+[n奇]−2[n≡0,3 (mod 4)] を満たし、
   w ≡ n+2[j奇] (mod 4) に載る (j=11 は n+2・j=10/12 は n・j パリティで交互)。
   C 行の値は安定値 c で w ≡ n+2 (mod 4) (j=12 で均一)。
   SAT(B(n)) 行は (n,w)=(3,5),(7,13),(11,21) (n≡3(4), w=2n−1) で j=11 と同一。
   SAT(2j+4)=SAT(28) 反響行は (2,26),(3,27),(6,26),(7,27),(10,26),(11,27)
   (n≡2,3(4) サイクル・w=2j+2/2j+3) で **6 点フルファミリーが復帰**
   (j=11 では n≡3(4) 半分のみ SAT・偶数w 半分は Ones(1,0))。
   SAT(2j+2)=SAT(26) 行は (4,24),(8,24) (n≡0(4), w=2j)。
5. **塔 j=1..12 の構造則 (メタ予想・未証明)**:
   B_j(n)=n+j+1+[n≡j(2)]、安定値=[n≡j(2)]、安定化 n+2j+2、
   階段行は w≢n(2) に載り (j=8..12 で明示確認)、型は n≡j(2)→Zeros(k,1)、
   n≢j(2)→Ones(k,0)、プラトー k=n−2⌈(j+1)/2⌉、プラトー開始 w=2j+4/2j+5、
   プラトー終端 w=n+2⌊j/2⌋+1、ステップ数 ⌊(j+1)/2⌋、最終段 w=n+2j+1、
   SAT 帯 {2,3,4} ∪ ({6..2j+3} \ {1 mod 4})、
   特殊 w = 1 mod 4・プラトー開始 (2j+4) 未満 (j=12: {1,5,9,13,17,21,25}・j=11 と同一)。
   例外数は F:3・G:6・I:13・J:10・L:16・M:23・N:26・P:32・Q:41・R:52・S:55・T:66
   (増加が 3 ステップ連続・52→55→66)。
   全 j での統一定理化が次課題。

## 証明 (飽和有限ケース検証、K3734〜K3746 と同じ手法)

1. **恒等式**: T_pred(親) = mex(T_pred(子たち)) を閉形式のみで全点検証
   (石子は T_pred(n−1,w−1,y)、1パイル子は S_pred(n,w−2,y+1) (K3746 正本)、
   z子は 1^T_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤28 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤30/36/42/70, y≤20/32/44/60) で
   シグネチャ 372 (277→303→342→372)、全窓 BAD=0 (合計 172,710 点)。
   エスカレーション n≤26 で +30 (402)・n≤30 で +18 (420)・n≤34 で +1 (421)・
   **n≤38 (378,594 点) で +0・n≤42 (478,674 点) で +0 → 421 飽和確定**
   (n≤34 の +1 の後 +0 が 2 窓連続・K3745 エスカレーション則どおり)。
4. **帰納**: 基底 R=0: T_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により T_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (T_pred vs engine) | n≤22, −8≤w≤68, y≤60 | 102,542 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤70, y≤60 | 172,710 |
| 飽和エスカレーション | n≤26/30/34/38/42 | 159,666 + 220,050 + 292,706 + 378,594 + 478,674 |
| ランダムスポット | n≤40, −10≤w≤94, y≤100 | 3,000 |
| automaton 再検証 | n≤12, −6≤w≤37, y≤89 | 47,268 |

## 発見の経緯

K3746 の直後に同じ手法を (n,1^13) に適用。行分類 (n≤22, −4≤w≤66, y≤150) で
**OTHER 行が 1 行もない**完全分解。メタ予想 (A)(B)(E)(F) との機械比較で
例外 66 点 (全 n≤11) を特定 (目視不使用)。K3746 で発見した準線形例外族則
(2k+w = 2j+4+[n奇]−2[n≡0,3(4)]) が j=12 でも完全に成立し、3 点確定。
j=11 で半分 (n≡3(4) 側) しか現れなかった SAT(2j+4) 反響行が j=12 では
6 点フルファミリーで復帰 (j=10 と同型)。w-congruence は j パリティで交互
(j 偶→w≡n(4), j 奇→w≡n+2(4))。シグネチャは 4 窓で 372、n≤26 で +30・
n≤30 で +18・n≤34 で +1 (421)・n≤38/42 で +0 — n≤34 の +1 が最後の
新規シグネチャで、K3745 エスカレーション則 (+0 2 窓連続) で飽和確定。
engine〜Smap は K3746 kit と同一 SHA (正本流用・MANIFEST で確認)。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) Tmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (421、n≤34 以降 n≤42 まで不変)、に依存する。
系 1・2・4・5 の全 j 拡張は有限パターンからの予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
