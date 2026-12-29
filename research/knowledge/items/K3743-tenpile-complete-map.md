---
id: K3743
title: 10パイル族 (n,1,1,1,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=8 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - ten-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - ten-pile complete map
  - P family closed form
  - j=8 reference row solution
relations:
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
  - research/experiments/cm7-tenpile-0143z-20261229/Pmap.py
  - research/experiments/cm7-tenpile-0143z-20261229/verify_pmap.py
  - research/experiments/cm7-tenpile-0143z-20261229/verify_pidentity.py
  - research/experiments/cm7-tenpile-0143z-20261229/verify_pextra.py
  - research/experiments/cm7-tenpile-0143z-20261229/output/verify_pmap.txt
  - research/experiments/cm7-tenpile-0143z-20261229/output/verify_pidentity.txt
  - research/experiments/cm7-tenpile-0143z-20261229/output/verify_pextra.txt
experiment: research/experiments/cm7-tenpile-0143z-20261229/
---

# K3743: 10パイル族 (n,1,1,1,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は Pmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。10パイル族を

P_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1^9) の子はちょうど:

- 石除去 (n≥2): (n−1,1^9) @ (R−1, z) → P_{w−1}(n−1, y)
- 1パイル除去: (n,1^8) @ (R−1, z+1) → N_{w−2}(n, y+1)   (N は K3742 定理N・既証明)
- z手 (y≥1): 1 ^ P_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

P_w(n,y) = mex( {P_{w−1}(n−1,y)} [n≥2] ∪ {N_{w−2}(n,y+1)} ∪ {1^P_w(n,y−1)} [y≥1] )

を engine に対して 35,409 セル検証、BAD=0。

## 定理 P (10パイル完全マップ)

[n even]=1−n mod 2, B(n)=n+9+[n even], R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 32 点 (全 n≤7)**:
  (1,3): C(0) / (1,5): Ones(8,0) / (1,7): C(0) / (1,9): Ones(6,0) / (1,13): Ones(4,0) /
  (1,17): Ones(2,0) / (2,4): C(1) / (2,6): Zeros(7,1) / (2,8): C(1) / (2,10): Zeros(5,1) /
  (2,14): Zeros(3,1) / (2,18): Zeros(1,1) / (3,5): SAT(B(3)) / (3,7): Ones(6,0) /
  (3,9): C(0) / (3,11): Ones(4,0) / (3,13): C(0) / (3,15): Ones(2,0) / (3,19): SAT(20) /
  (4,10): C(1) / (4,12): Zeros(3,1) / (4,16): SAT(18) / (5,11): C(0) / (5,13): Ones(4,0) /
  (5,17): Ones(2,0) / (6,12): C(1) / (6,14): Zeros(3,1) / (6,18): SAT(20) /
  (7,13): SAT(B(7)) / (7,15): Ones(2,0) / (7,17): C(0) / (7,19): SAT(20)
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12,14,15,16,18,19}**: P = 2[R奇] (R<B(n)) / [n even] (R≥B(n))
- **(B) 特殊 w∈{1,5,9,13,17}** (w=1+4i, i=0..4):
  n偶 → 1
  n奇 → 1 (y≤n+8−4i) / 2 (y=n+9−4i) / 0 (y≥n+10−4i)   [Ones(n+9−4i, 0)]
- **(E) n奇 (Ones 型・偶数w)**:
  - 偶数w, 20≤w≤n+9: P = 1 (y≤n−11) / 2 (y=n−10) / 0 (y≥n−9)
  - w=n+11: P = 1 (y≤n−13) / 2 (y=n−12) / 0 (y≥n−11)
  - w=n+13: P = 1 (y≤n−15) / 2 (y=n−14) / 0 (y≥n−13)
  - w=n+15: P = 1 (y≤n−17) / 2 (y=n−16) / 0 (y≥n−15)
  - w=n+17: P = 1 (y≤n−19) / 2 (y=n−18) / 0 (y≥n−17)
  - その他 (偶数w>n+17・奇数w≥21): P = 0
- **(F) n偶 (Zeros 型・奇数w)**:
  - 奇数w, 21≤w≤n+9: P = 0 (y≤n−11) / 2 (y=n−10) / 1 (y≥n−9)
  - w=n+11: P = 0 (y≤n−13) / 2 (y=n−12) / 1 (y≥n−11)
  - w=n+13: P = 0 (y≤n−15) / 2 (y=n−14) / 1 (y≥n−13)
  - w=n+15: P = 0 (y≤n−17) / 2 (y=n−16) / 1 (y≥n−15)
  - w=n+17: P = 0 (y≤n−19) / 2 (y=n−18) / 1 (y≥n−17)
  - その他 (奇数w>n+17・偶数w≥20): P = 1

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。基底 R=0 は (A) SAT で R=0<B(n) → 0 = H(0,X,z)。

## 系

1. **安定化 (10パイル)**: w≥n+18 で P=[n even] (階段最終段は w=n+17)。
   **塔の安定化境界 n+2j+2 が j≤8 で確認** (n+4, ..., n+18)。
2. **安定値 = [n≡j(2)] が j≤8 で確認** (j=8: [n even])。
3. **j=8 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1^9) の値は P_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   転写定理の参照行側が j=8 まで閉じた。
4. **塔 j=1..8 の構造則 (メタ予想・未証明)**:
   B_j(n)=n+j+1+[n≡j(2)]、安定値=[n≡j(2)]、安定化 n+2j+2、
   階段は w≢n(2) で Zeros/Ones 型 (**n≡j(2)→Zeros(k,1)、n≢j(2)→Ones(k,0)**
   — K3740 の原本表現が正しく、K3741/K3742 item のメタ節の表現は転置ミス。
   j=8 のデータが原本表現を再確認。訂正は本項出版後の修正コミットで対応)、
   プラトー k=n−2⌈(j+1)/2⌉、プラトー終端 w=n+2⌊j/2⌋+1、ステップ数 ⌊(j+1)/2⌋、
   最終段 w=n+2j+1、SAT 帯 {2,3,4} ∪ ({6..2j+3} \ {1 mod 4})、
   特殊 w = 1 mod 4・プラトー開始 (2j+4/2j+5) 未満。
   例外数は F:3・G:6・I:13・J:10・L:16・M:23・N:26・P:32 (単調でない)。
   全 j での統一定理化が次課題。

## 証明 (飽和有限ケース検証、K3734〜K3742 と同じ手法)

1. **恒等式**: P_pred(親) = mex(P_pred(子たち)) を閉形式のみで全点検証
   (石子は P_pred(n−1,w−1,y)、1パイル子は N_pred(n,w−2,y+1) (K3742 正本)、
   z子は 1^P_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤20 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤22/28/34/58, y≤20/32/44/60) で
   シグネチャ 344 (257→296→324→344)、全窓 BAD=0 (合計 144,750 点)。
   **n≤26 窓で最終段 w=n+17 のシグネチャが +1 (345)** — 最終段は
   w 窓上限が n+17 に達する n で初めて現れるため。飽和エスカレーションで
   n≤30 (181,170 点)・n≤34 (243,202 点) でも 345 不変・BAD=0 (飽和確定)。
4. **帰納**: 基底 R=0: P_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により P_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (P_pred vs engine) | n≤22, −8≤w≤56, y≤60 | 86,438 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤58, y≤60 | 144,750 |
| 飽和エスカレーション | n≤26/30/34, w≤62/66/70 | 130,130 + 181,170 + 243,202 |
| ランダムスポット | n≤40, −10≤w≤76, y≤100 | 3,000 |
| automaton 再検証 | n≤11, −6≤w≤29, y≤89 | 35,409 |

## 発見の経緯

K3742 の直後に同じ手法を (n,1^9) に適用。行分類 (n≤22, −4≤w≤56, y≤150) で
**OTHER 行が 1 行もない**完全分解 (K3738〜K3742 と同様)。SAT 帯は
{2,3,4,6,7,8,10,11,12,14,15,16,18,19}、特殊 w∈{1,5,9,13,17}、階段は 5 段
(Ones/Zeros(n−10) プラトー、(n−12) at w=n+11、(n−14) at w=n+13、
(n−16) at w=n+15、(n−18) at w=n+17)。例外は 32 点で N の 26 から増加:
(3,19)/(6,18)/(7,19) の SAT(20)=SAT(2j+4) 型・(4,16) の SAT(18) 型が新登場。
**過程で K3741/K3742 のメタ節の階段型規則の転置ミスを検出**
(j=8 の一般則適用が 142 例外の系統的破綻を生じ、実際の行 (n=21/22) との
照合で K3740 の原本表現「n≡j(2)→Zeros(k,1)、n≢j(2)→Ones(k,0)」が正しいと確認。
Mmap.py/Nmap.py のマップ本体・証明は最初から正しく BAD=0 のまま)。
探索・例外特定は find_pexc.py による機械比較 (目視不使用)。
n≤26 窓でのシグネチャ +1 (最終段 O18/Z18) は飽和エスカレーション
(n≤30/n≤34) で 345 不変を確認して飽と判定した。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) Pmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (345、n≤26 以降 n≤34 まで不変)、に依存する。
系 1・2・4 の全 j 拡張は有限パターンからの予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
