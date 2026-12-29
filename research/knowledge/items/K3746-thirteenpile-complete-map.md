---
id: K3746
title: 13パイル族 (n,1,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=11 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - thirteen-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - thirteen-pile complete map
  - S family closed form
  - j=11 reference row solution
relations:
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
  - research/experiments/cm7-thirteenpile-0240z-20261229/Smap.py
  - research/experiments/cm7-thirteenpile-0240z-20261229/verify_smap.py
  - research/experiments/cm7-thirteenpile-0240z-20261229/verify_sidentity.py
  - research/experiments/cm7-thirteenpile-0240z-20261229/verify_sextra.py
  - research/experiments/cm7-thirteenpile-0240z-20261229/verify_ssat38.py
  - research/experiments/cm7-thirteenpile-0240z-20261229/output/verify_smap.txt
  - research/experiments/cm7-thirteenpile-0240z-20261229/output/verify_sidentity.txt
  - research/experiments/cm7-thirteenpile-0240z-20261229/output/verify_sextra.txt
  - research/experiments/cm7-thirteenpile-0240z-20261229/output/verify_ssat38.txt
experiment: research/experiments/cm7-thirteenpile-0240z-20261229/
---

# K3746: 13パイル族 (n,1,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は Smap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。13パイル族を

S_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1^12) の子はちょうど:

- 石除去 (n≥2): (n−1,1^12) @ (R−1, z) → S_{w−1}(n−1, y)
- 1パイル除去: (n,1^11) @ (R−1, z+1) → R_{w−2}(n, y+1)   (R は K3745 定理R・既証明)
- z手 (y≥1): 1 ^ S_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

S_w(n,y) = mex( {S_{w−1}(n−1,y)} [n≥2] ∪ {R_{w−2}(n,y+1)} ∪ {1^S_w(n,y−1)} [y≥1] )

を engine に対して 45,108 セル検証、BAD=0。

## 定理 S (13パイル完全マップ)

[n odd]=n mod 2, B(n)=n+12+[n odd], R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 55 点 (全 n≤12)**:
  (1,3): Zeros(12,1) / (1,7): Zeros(10,1) / (1,11): Zeros(8,1) / (1,15): Zeros(6,1) /
  (1,19): Zeros(4,1) / (1,23): Zeros(2,1) /
  (2,4): Ones(11,0) / (2,6): C(0) / (2,8): Ones(9,0) / (2,10): C(0) /
  (2,12): Ones(7,0) / (2,16): Ones(5,0) / (2,20): Ones(3,0) / (2,24): Ones(1,0) /
  (3,5): SAT(B(3)) / (3,7): C(1) / (3,9): Zeros(8,1) / (3,11): C(1) / (3,13): Zeros(6,1) /
  (3,15): C(1) / (3,17): Zeros(4,1) / (3,21): Zeros(2,1) / (3,25): SAT(26) /
  (4,10): Ones(7,0) / (4,12): C(0) / (4,14): Ones(5,0) / (4,17): C(0) /
  (4,18): Ones(3,0) / (4,22): Ones(1,0) /
  (5,11): Zeros(8,1) / (5,15): Zeros(6,1) / (5,19): Zeros(4,1) / (5,23): Zeros(2,1) /
  (6,12): Ones(7,0) / (6,14): C(0) / (6,16): Ones(5,0) / (6,20): Ones(3,0) /
  (6,24): Ones(1,0) /
  (7,13): SAT(B(7)) / (7,15): C(1) / (7,17): Zeros(4,1) / (7,19): C(1) /
  (7,21): Zeros(2,1) / (7,25): SAT(26) /
  (8,18): Ones(3,0) / (8,21): C(0) / (8,22): Ones(1,0) /
  (9,19): Zeros(4,1) / (9,23): Zeros(2,1) /
  (10,20): Ones(3,0) / (10,24): Ones(1,0) /
  (11,21): SAT(B(11)) / (11,23): C(1) / (11,25): SAT(26) /
  (12,25): C(0)
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24}**:
  S = 2[R奇] (R<B(n)) / [n odd] (R≥B(n))
- **(B) 特殊 w∈{1,5,9,13,17,21,25}** (w=1+4i, i=0..6):
  n奇 → 1
  n偶 → 1 (y≤n+11−4i) / 2 (y=n+12−4i) / 0 (y≥n+13−4i)   [Ones(n+12−4i, 0)]
- **(E) n奇 (Zeros 型・偶数w)**:
  - 偶数w, 26≤w≤n+11: S = 0 (y≤n−13) / 2 (y=n−12) / 1 (y≥n−11)
  - w=n+13: S = 0 (y≤n−15) / 2 (y=n−14) / 1 (y≥n−13)
  - w=n+15: S = 0 (y≤n−17) / 2 (y=n−16) / 1 (y≥n−15)
  - w=n+17: S = 0 (y≤n−19) / 2 (y=n−18) / 1 (y≥n−17)
  - w=n+19: S = 0 (y≤n−21) / 2 (y=n−20) / 1 (y≥n−19)
  - w=n+21: S = 0 (y≤n−23) / 2 (y=n−22) / 1 (y≥n−21)
  - w=n+23: S = 0 (y≤n−25) / 2 (y=n−24) / 1 (y≥n−23)
  - その他 (偶数w>n+23・奇数w≥25): S = 1
- **(F) n偶 (Ones 型・奇数w)**:
  - 奇数w, 27≤w≤n+11: S = 1 (y≤n−13) / 2 (y=n−12) / 0 (y≥n−11)
  - w=n+13: S = 1 (y≤n−15) / 2 (y=n−14) / 0 (y≥n−13)
  - w=n+15: S = 1 (y≤n−17) / 2 (y=n−16) / 0 (y≥n−15)
  - w=n+17: S = 1 (y≤n−19) / 2 (y=n−18) / 0 (y≥n−17)
  - w=n+19: S = 1 (y≤n−21) / 2 (y=n−20) / 0 (y≥n−19)
  - w=n+21: S = 1 (y≤n−23) / 2 (y=n−22) / 0 (y≥n−21)
  - w=n+23: S = 1 (y≤n−25) / 2 (y=n−24) / 0 (y≥n−23)
  - その他 (奇数w>n+23・偶数w≥26): S = 0

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。基底 R=0 は (A) SAT で R=0<B(n) → 0 = H(0,X,z)。
k=0 の最終段 (w=n+23) は行分類上 SAT(w+1) ≡ Zeros(0,1)/Ones(0,0) に帰着する。

## 系

1. **安定化 (13パイル)**: w≥n+24 で S=[n odd] (階段最終段は w=n+23)。
   **塔の安定化境界 n+2j+2 が j≤11 で確認** (n+4, ..., n+24)。
2. **安定値 = [n≡j(2)] が j≤11 で確認** (j=11: [n odd])。
3. **j=11 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1^12) の値は S_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   転写定理の参照行側が j=11 まで閉じた。
4. **特殊 w が j=5 以来はじめて 2j+3=25 に到達** (1 mod 4 < 2j+4=26)。
   w=25 の特殊値 Ones(n−12,0) はプラトー値と一致 (j=5/j=7 と同型の併合)。
5. **例外行の準線形組織化 (j≤10 にない新構造)**:
   Zeros 行 (n奇) は w≡n+2 (mod 4)・2k+w=2j+5−2[n≡3(4)]、
   Ones 行 (n偶) は w≡n+2 (mod 4)・2k+w=2j+4−2[n≡0(4)]、
   SAT(B(n)) 行は (n,w)=(3,5),(7,13),(11,21) (n≡3(4), w=2n−1)、
   SAT(2j+4)=SAT(26) 反響行は (3,25),(7,25),(11,25) (n≡3(4), w=2j+3)。
   j=10 では 2k+w は n によらず 2 値 (2j+4/2j+5) だったが、j=11 では
   n mod 4 補正が偶数側にも現れ 4 値に分裂。
6. **塔 j=1..11 の構造則 (メタ予想・未証明)**:
   B_j(n)=n+j+1+[n≡j(2)]、安定値=[n≡j(2)]、安定化 n+2j+2、
   階段行は w≢n(2) に載り (j=8/9/10/11 で明示確認)、型は n≡j(2)→Zeros(k,1)、
   n≢j(2)→Ones(k,0)、プラトー k=n−2⌈(j+1)/2⌉、プラトー開始 w=2j+4/2j+5、
   プラトー終端 w=n+2⌊j/2⌋+1、ステップ数 ⌊(j+1)/2⌋、最終段 w=n+2j+1、
   SAT 帯 {2,3,4} ∪ ({6..2j+3} \ {1 mod 4})、
   特殊 w = 1 mod 4・プラトー開始 (2j+4) 未満 (j=11: {1,5,9,13,17,21,25})。
   例外数は F:3・G:6・I:13・J:10・L:16・M:23・N:26・P:32・Q:41・R:52・S:55
   (j≥3 で非単調だった列が j=10→11 で増加継続・初の 2 ステップ連続増加)。
   全 j での統一定理化が次課題。

## 証明 (飽和有限ケース検証、K3734〜K3745 と同じ手法)

1. **恒等式**: S_pred(親) = mex(S_pred(子たち)) を閉形式のみで全点検証
   (石子は S_pred(n−1,w−1,y)、1パイル子は R_pred(n,w−2,y+1) (K3745 正本)、
   z子は 1^S_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤26 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤28/34/40/68, y≤20/32/44/60) で
   シグネチャ 401 (295→322→371→401)、全窓 BAD=0 (合計 166,862 点)。
   エスカレーション n≤26 で +27 (428)・n≤30 で +7 (435)・**n≤34 で +0・
   n≤38 (363,242 点) で +0・n≤42 (460,026 点) で +0 → 435 飽和確定**
   (+0 が 3 窓連続・K3745 のエスカレーション則を上回る確認)。
4. **帰納**: 基底 R=0: S_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により S_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (S_pred vs engine) | n≤22, −8≤w≤64, y≤60 | 97,174 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤68, y≤60 | 166,862 |
| 飽和エスカレーション | n≤26/30/34/38/42 | 152,282 + 210,330 + 280,330 + 363,242 + 460,026 |
| ランダムスポット | n≤40, −10≤w≤90, y≤100 | 3,000 |
| automaton 再検証 | n≤12, −6≤w≤35, y≤89 | 45,108 |

## 発見の経緯

K3745 の直後に同じ手法を (n,1^12) に適用。行分類 (n≤22, −4≤w≤62, y≤150) で
**OTHER 行が 1 行もない**完全分解。メタ予想 (A)(B)(E)(F) との機械比較で
例外 55 点 (全 n≤12) を特定 (目視不使用)。前回ログの予想「プラトー 26≤w≤n+13」は
実際にはプラトー終端 n+11・階段 w=n+13..n+23 であった (データが優先)。
j=10 までの例外 (C(0)/C(1) 交互の小 n 行) と異なり、j=11 の例外行は
Zeros/Ones 準線形族に組織化されていることが新しい観察 (系 5)。
シグネチャは 4 窓で 401、n≤26 で +27・n≤30 で +7 (435)・n≤34/38/42 で +0 —
**+0 が 3 窓連続で飽和宣言は K3745 の則 (2 窓連続) を上回る確認を行った**。
engine〜Rmap は K3745 kit と同一 SHA (正本流用・MANIFEST で確認)。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) Smap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (435、n≤30 以降 n≤42 まで不変)、に依存する。
系 1・2・5・6 の全 j 拡張は有限パターンからの予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
