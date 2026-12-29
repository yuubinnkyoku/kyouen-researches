---
id: K3745
title: 12パイル族 (n,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=10 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - twelve-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - twelve-pile complete map
  - R family closed form
  - j=10 reference row solution
relations:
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
  - research/experiments/cm7-twelvepile-0156z-20261229/Rmap.py
  - research/experiments/cm7-twelvepile-0156z-20261229/verify_rmap.py
  - research/experiments/cm7-twelvepile-0156z-20261229/verify_ridentity.py
  - research/experiments/cm7-twelvepile-0156z-20261229/verify_rextra.py
  - research/experiments/cm7-twelvepile-0156z-20261229/verify_resat38.py
  - research/experiments/cm7-twelvepile-0156z-20261229/output/verify_rmap.txt
  - research/experiments/cm7-twelvepile-0156z-20261229/output/verify_ridentity.txt
  - research/experiments/cm7-twelvepile-0156z-20261229/output/verify_rextra.txt
  - research/experiments/cm7-twelvepile-0156z-20261229/output/verify_resat38.txt
experiment: research/experiments/cm7-twelvepile-0156z-20261229/
---

# K3745: 12パイル族 (n,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は Rmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。12パイル族を

R_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1^11) の子はちょうど:

- 石除去 (n≥2): (n−1,1^11) @ (R−1, z) → R_{w−1}(n−1, y)
- 1パイル除去: (n,1^10) @ (R−1, z+1) → Q_{w−2}(n, y+1)   (Q は K3744 定理Q・既証明)
- z手 (y≥1): 1 ^ R_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

R_w(n,y) = mex( {R_{w−1}(n−1,y)} [n≥2] ∪ {Q_{w−2}(n,y+1)} ∪ {1^R_w(n,y−1)} [y≥1] )

を engine に対して 42,948 セル検証、BAD=0。

## 定理 R (12パイル完全マップ)

[n even]=1−n mod 2, B(n)=n+11+[n even], R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 52 点 (全 n≤11)**:
  (1,3): C(0) / (1,5): Ones(10,0) / (1,7): C(0) / (1,9): Ones(8,0) / (1,11): C(0) /
  (1,13): Ones(6,0) / (1,17): Ones(4,0) / (1,21): Ones(2,0) / (2,4): C(1) /
  (2,6): Zeros(9,1) / (2,8): C(1) / (2,10): Zeros(7,1) / (2,12): C(1) /
  (2,14): Zeros(5,1) / (2,18): Zeros(3,1) / (2,22): SAT(24) / (3,5): SAT(B(3)) /
  (3,7): Ones(8,0) / (3,9): C(0) / (3,11): Ones(6,0) / (3,13): C(0) /
  (3,15): Ones(4,0) / (3,19): Ones(2,0) / (3,23): SAT(24) / (4,10): C(1) /
  (4,12): Zeros(5,1) / (4,14): C(1) / (4,16): Zeros(3,1) / (4,20): SAT(22) /
  (5,11): C(0) / (5,13): Ones(6,0) / (5,15): C(0) / (5,17): Ones(4,0) / (5,21): Ones(2,0) /
  (6,12): C(1) / (6,14): Zeros(5,1) / (6,16): C(1) / (6,18): Zeros(3,1) / (6,22): SAT(24) /
  (7,13): SAT(B(7)) / (7,15): Ones(4,0) / (7,17): C(0) / (7,19): Ones(2,0) / (7,23): SAT(24) /
  (8,18): C(1) / (8,20): SAT(22) / (9,19): C(0) / (9,21): Ones(2,0) /
  (10,20): C(1) / (10,22): SAT(24) / (11,21): SAT(22) / (11,23): SAT(24)
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23}**: R = 2[R奇] (R<B(n)) / [n even] (R≥B(n))
- **(B) 特殊 w∈{1,5,9,13,17,21}** (w=1+4i, i=0..5):
  n偶 → 1
  n奇 → 1 (y≤n+10−4i) / 2 (y=n+11−4i) / 0 (y≥n+12−4i)   [Ones(n+11−4i, 0)]
- **(E) n偶 (Zeros 型・奇数w)**:
  - 奇数w, 25≤w≤n+11: R = 0 (y≤n−13) / 2 (y=n−12) / 1 (y≥n−11)
  - w=n+13: R = 0 (y≤n−15) / 2 (y=n−14) / 1 (y≥n−13)
  - w=n+15: R = 0 (y≤n−17) / 2 (y=n−16) / 1 (y≥n−15)
  - w=n+17: R = 0 (y≤n−19) / 2 (y=n−18) / 1 (y≥n−17)
  - w=n+19: R = 0 (y≤n−21) / 2 (y=n−20) / 1 (y≥n−19)
  - w=n+21: R = 0 (y≤n−23) / 2 (y=n−22) / 1 (y≥n−21)
  - その他 (奇数w>n+21・偶数w≥24): R = 1
- **(F) n奇 (Ones 型・偶数w)**:
  - 偶数w, 24≤w≤n+11: R = 1 (y≤n−13) / 2 (y=n−12) / 0 (y≥n−11)
  - w=n+13: R = 1 (y≤n−15) / 2 (y=n−14) / 0 (y≥n−13)
  - w=n+15: R = 1 (y≤n−17) / 2 (y=n−16) / 0 (y≥n−15)
  - w=n+17: R = 1 (y≤n−19) / 2 (y=n−18) / 0 (y≥n−17)
  - w=n+19: R = 1 (y≤n−21) / 2 (y=n−20) / 0 (y≥n−19)
  - w=n+21: R = 1 (y≤n−23) / 2 (y=n−22) / 0 (y≥n−21)
  - その他 (偶数w>n+21・奇数w≥25): R = 0

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。基底 R=0 は (A) SAT で R=0<B(n) → 0 = H(0,X,z)。
k=0 の最終段 (w=n+21) は行分類上 SAT(w+1) ≡ Zeros(0,1)/Ones(0,0) に帰着する。

## 系

1. **安定化 (12パイル)**: w≥n+22 で R=[n even] (階段最終段は w=n+21)。
   **塔の安定化境界 n+2j+2 が j≤10 で確認** (n+4, ..., n+22)。
2. **安定値 = [n≡j(2)] が j≤10 で確認** (j=10: [n even])。
3. **j=10 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1^11) の値は R_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   転写定理の参照行側が j=10 まで閉じた。
4. **塔 j=1..10 の構造則 (メタ予想・未証明)**:
   B_j(n)=n+j+1+[n≡j(2)]、安定値=[n≡j(2)]、安定化 n+2j+2、
   階段行は w≢n(2) に載り (j=8/9/10 で明示確認)、型は n≡j(2)→Zeros(k,1)、
   n≢j(2)→Ones(k,0)、プラトー k=n−2⌈(j+1)/2⌉、プラトー開始 w=2j+4/2j+5、
   プラトー終端 w=n+2⌊j/2⌋+1、ステップ数 ⌊(j+1)/2⌋、最終段 w=n+2j+1、
   SAT 帯 {2,3,4} ∪ ({6..2j+3} \ {1 mod 4})、
   特殊 w = 1 mod 4・プラトー開始 (2j+4) 未満 (j=10 でも {1,5,9,13,17,21}・j=9 と同一)。
   例外数は F:3・G:6・I:13・J:10・L:16・M:23・N:26・P:32・Q:41・R:52 (単調でない)。
   全 j での統一定理化が次課題。

## 証明 (飽和有限ケース検証、K3734〜K3744 と同じ手法)

1. **恒等式**: R_pred(親) = mex(R_pred(子たち)) を閉形式のみで全点検証
   (石子は R_pred(n−1,w−1,y)、1パイル子は Q_pred(n,w−2,y+1) (K3744 正本)、
   z子は 1^R_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤24 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤26/32/38/66, y≤20/32/44/60) で
   シグネチャ 361 (259→294→331→361)、全窓 BAD=0 (合計 161,414 点)。
   エスカレーション n≤26 で +18 (379)・n≤30 で +1 (380)・n≤34 で +0・
   **n≤38 (347,890 点) でも +0 → 380 飽和確定**。
4. **帰納**: 基底 R=0: R_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により R_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (R_pred vs engine) | n≤22, −8≤w≤64, y≤60 | 97,174 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤66, y≤60 | 161,414 |
| 飽和エスカレーション | n≤26/30/34/38 | 144,898 + 200,610 + 267,954 + 347,890 |
| ランダムスポット | n≤40, −10≤w≤86, y≤100 | 3,000 |
| automaton 再検証 | n≤12, −6≤w≤33, y≤89 | 42,948 |

## 発見の経緯

K3744 の直後に同じ手法を (n,1^11) に適用。行分類 (n≤26, −4≤w≤70, y≤150) で
**OTHER 行が 1 行もない**完全分解。最初の find_rexc.py は塔則の階段パリティを
「n偶→偶数w」と実装してしまい (13,24)〜(22,33) の系統的ブロックを含む
107 例外を数えたが、**行分類プローブでプラトーが奇数w に載っていることを確認**、
正しい則「階段行は w≢n(2)」(j=8/j=9 の実装と同一) に修正すると
例外は 52 点 (全 n≤11) に縮減した (K3743 の転置ミスの教訓が今度は
適用段階で効いた事例)。探索・例外特定は find_rexc.py / dump_rexc.py による
機械比較 (目視不使用)。
**経緯中に (20,43) 行が「SAT(44) 反響」と読める分類出力が一度観測されたが、
これは n=20 と n=22 のブロック読み違えだった**: 再実行 2 回が完全一致・
直接値確認 (5 プロセス) で (20,43)=C(1) と確定。n=22 w=43 の SAT(44) は
最終段 k=0 の正規分類 (SAT(w+1)≡Zeros(0,1)) であり矛盾しない。
engine の決定性は二重再実行で確認済み。
j=10 の例外の新顔は SAT(24)=SAT(2j+4) 反響行 6 点
((2,22),(3,23),(6,22),(7,23),(10,22),(11,23)・n≡2,3 mod 4 サイクル) と
SAT(22)=SAT(2j+2) 行 3 点 ((4,20),(8,20),(11,21))。
シグネチャは 4 窓で 361、n≤26 で +18・n≤30 で +1 (380)・n≤34/n≤38 で +0 —
**n≤30 での +1 が初めて現れたため飽和宣言に n≤38 窓を追加**して
380 不変を確認した (最終段シグネチャの初出現に対するエスカレーション則の拡張適用)。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) Rmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (380、n≤30 以降 n≤38 まで不変)、に依存する。
系 1・2・4 の全 j 拡張は有限パターンからの予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
