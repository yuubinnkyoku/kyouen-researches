---
id: K3744
title: 11パイル族 (n,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=9 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - eleven-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - eleven-pile complete map
  - Q family closed form
  - j=9 reference row solution
relations:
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
  - research/experiments/cm7-elevenpile-0149z-20261229/Qmap.py
  - research/experiments/cm7-elevenpile-0149z-20261229/verify_qmap.py
  - research/experiments/cm7-elevenpile-0149z-20261229/verify_qidentity.py
  - research/experiments/cm7-elevenpile-0149z-20261229/verify_qextra.py
  - research/experiments/cm7-elevenpile-0149z-20261229/output/verify_qmap.txt
  - research/experiments/cm7-elevenpile-0149z-20261229/output/verify_qidentity.txt
  - research/experiments/cm7-elevenpile-0149z-20261229/output/verify_qextra.txt
experiment: research/experiments/cm7-elevenpile-0149z-20261229/
---

# K3744: 11パイル族 (n,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は Qmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。11パイル族を

Q_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1^10) の子はちょうど:

- 石除去 (n≥2): (n−1,1^10) @ (R−1, z) → Q_{w−1}(n−1, y)
- 1パイル除去: (n,1^9) @ (R−1, z+1) → P_{w−2}(n, y+1)   (P は K3743 定理P・既証明)
- z手 (y≥1): 1 ^ Q_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

Q_w(n,y) = mex( {Q_{w−1}(n−1,y)} [n≥2] ∪ {P_{w−2}(n,y+1)} ∪ {1^Q_w(n,y−1)} [y≥1] )

を engine に対して 37,389 セル検証、BAD=0。

## 定理 Q (11パイル完全マップ)

[n odd]=n mod 2, B(n)=n+10+[n odd], R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 41 点 (全 n≤11)**:
  (1,3): Zeros(10,1) / (1,7): Zeros(8,1) / (1,11): Zeros(6,1) / (1,15): Zeros(4,1) /
  (1,19): Zeros(2,1) / (2,4): Ones(9,0) / (2,6): C(0) / (2,8): Ones(7,0) /
  (2,10): C(0) / (2,12): Ones(5,0) / (2,13): C(0) / (2,16): Ones(3,0) /
  (2,20): Ones(1,0) / (3,5): SAT(B(3)) / (3,7): C(1) / (3,9): Zeros(6,1) /
  (3,11): C(1) / (3,13): Zeros(4,1) / (3,17): Zeros(2,1) / (3,21): SAT(22) /
  (4,10): Ones(5,0) / (4,12): C(0) / (4,14): Ones(3,0) / (4,18): Ones(1,0) /
  (5,11): Zeros(6,1) / (5,15): Zeros(4,1) / (5,19): Zeros(2,1) / (6,12): Ones(5,0) /
  (6,14): C(0) / (6,16): Ones(3,0) / (6,17): C(0) / (6,20): Ones(1,0) /
  (7,13): SAT(B(7)) / (7,15): C(1) / (7,17): Zeros(2,1) / (7,21): SAT(22) /
  (8,18): Ones(1,0) / (9,19): Zeros(2,1) / (10,20): Ones(1,0) / (10,21): C(0) /
  (11,21): SAT(22)
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12,14,15,16,18,19,20}**: Q = 2[R奇] (R<B(n)) / [n odd] (R≥B(n))
- **(B) 特殊 w∈{1,5,9,13,17,21}** (w=1+4i, i=0..5):
  n偶 → 1
  n奇 → 1 (y≤n+9−4i) / 2 (y=n+10−4i) / 0 (y≥n+11−4i)   [Ones(n+10−4i, 0)]
  (w=21 の Ones(n−10,0) は (E) のプラトー値と一致)
- **(E) n奇 (Zeros 型・偶数w)**:
  - 偶数w, 22≤w≤n+9: Q = 0 (y≤n−11) / 2 (y=n−10) / 1 (y≥n−9)
  - w=n+11: Q = 0 (y≤n−13) / 2 (y=n−12) / 1 (y≥n−11)
  - w=n+13: Q = 0 (y≤n−15) / 2 (y=n−14) / 1 (y≥n−13)
  - w=n+15: Q = 0 (y≤n−17) / 2 (y=n−16) / 1 (y≥n−15)
  - w=n+17: Q = 0 (y≤n−19) / 2 (y=n−18) / 1 (y≥n−17)
  - w=n+19: Q = 0 (y≤n−21) / 2 (y=n−20) / 1 (y≥n−19)
  - その他 (偶数w>n+19・奇数w≥23): Q = 1
- **(F) n偶 (Ones 型・奇数w)**:
  - 奇数w, 23≤w≤n+9: Q = 1 (y≤n−11) / 2 (y=n−10) / 0 (y≥n−9)
  - w=n+11: Q = 1 (y≤n−13) / 2 (y=n−12) / 0 (y≥n−11)
  - w=n+13: Q = 1 (y≤n−15) / 2 (y=n−14) / 0 (y≥n−13)
  - w=n+15: Q = 1 (y≤n−17) / 2 (y=n−16) / 0 (y≥n−15)
  - w=n+17: Q = 1 (y≤n−19) / 2 (y=n−18) / 0 (y≥n−17)
  - w=n+19: Q = 1 (y≤n−21) / 2 (y=n−20) / 0 (y≥n−19)
  - その他 (奇数w>n+19・偶数w≥22): Q = 0

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。基底 R=0 は (A) SAT で R=0<B(n) → 0 = H(0,X,z)。

## 系

1. **安定化 (11パイル)**: w≥n+20 で Q=[n odd] (階段最終段は w=n+19)。
   **塔の安定化境界 n+2j+2 が j≤9 で確認** (n+4, ..., n+20)。
2. **安定値 = [n≡j(2)] が j≤9 で確認** (j=9: [n odd])。
3. **j=9 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1^10) の値は Q_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   転写定理の参照行側が j=9 まで閉じた。
4. **塔 j=1..9 の構造則 (メタ予想・未証明)**:
   B_j(n)=n+j+1+[n≡j(2)]、安定値=[n≡j(2)]、安定化 n+2j+2、
   階段は w≢n(2) で Zeros/Ones 型 (n≡j(2)→Zeros(k,1)、n≢j(2)→Ones(k,0))、
   プラトー k=n−2⌈(j+1)/2⌉、プラトー終端 w=n+2⌊j/2⌋+1、ステップ数 ⌊(j+1)/2⌋、
   最終段 w=n+2j+1、SAT 帯 {2,3,4} ∪ ({6..2j+3} \ {1 mod 4})、
   特殊 w = 1 mod 4・プラトー開始 (2j+4/2j+5) 未満 (≤2j+3)。
   j=9 で特殊 w が初めて 2j+3=21 に達し、K3742 で破綻した旧則「≤2j+1」に代わる
   修正則「1 mod 4 かつプラトー開始未満」を再確認。
   例外数は F:3・G:6・I:13・J:10・L:16・M:23・N:26・P:32・Q:41 (単調でない)。
   全 j での統一定理化が次課題。

## 証明 (飽和有限ケース検証、K3734〜K3743 と同じ手法)

1. **恒等式**: Q_pred(親) = mex(Q_pred(子たち)) を閉形式のみで全点検証
   (石子は Q_pred(n−1,w−1,y)、1パイル子は P_pred(n,w−2,y+1) (K3743 正本)、
   z子は 1^Q_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤22 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤24/30/36/62, y≤20/32/44/60) で
   シグネチャ 377 (273→312→350→377)、全窓 BAD=0 (合計 153,082 点)。
   **n≤26 窓で最終段 w=n+19 のシグネチャ群が +7 (384)** — 最終段は
   w 窓上限が n+19 に達する n で初めて現れるため。飽和エスカレーションで
   n≤30 (190,890 点)・n≤34 (255,578 点) でも 384 不変・BAD=0 (飽和確定)。
4. **帰納**: 基底 R=0: Q_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により Q_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (Q_pred vs engine) | n≤22, −8≤w≤60, y≤60 | 91,806 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤62, y≤60 | 153,082 |
| 飽和エスカレーション | n≤26/30/34, w≤66/70/74 | 137,514 + 190,890 + 255,578 |
| ランダムスポット | n≤40, −10≤w≤82, y≤100 | 3,000 |
| automaton 再検証 | n≤11, −6≤w≤31, y≤89 | 37,389 |

## 発見の経緯

K3743 の直後に同じ手法を (n,1^10) に適用。行分類 (n≤22, −4≤w≤56, y≤150) で
**OTHER 行が 1 行もない**完全分解 (K3738〜K3743 と同様)。SAT 帯は
{2,3,4,6,7,8,10,11,12,14,15,16,18,19,20}、特殊 w∈{1,5,9,13,17,21} (j=9 で
初めて w=2j+3=21 が特殊帯に入る)、階段は 6 段
(Zeros/Ones(n−10) プラトー、(n−12) at w=n+11、(n−14) at w=n+13、
(n−16) at w=n+15、(n−18) at w=n+17、(n−20) at w=n+19)。
初期の例外表は 46 点を数えたが、**w=21 の (3,21)/(7,21)/(11,21) が
SAT(22) に、(10,21) が C(0) に帰着する特殊 w=21 構造の見落とし**を
find_qexc.py の機械比較が検出し、正しくは 41 点に修正した (目視不使用)。
探索・例外特定は find_qexc.py / dump_qexc.py による機械比較。
**verify_qextra.py の automaton 節を sed で流用した際に石子のパイル数が
(1,)*9 のまま残るバグがあり、automaton 再検験が BAD=31,262 で捕捉・
(1,)*10 に修正して BAD=0** (検証器の独立性が実効した事例)。
n≤26 窓でのシグネチャ +7 (最終段 w=n+19 群) は飽和エスカレーション
(n≤30/n≤34) で 384 不変を確認して飽和と判定した。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) Qmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (384、n≤26 以降 n≤34 まで不変)、に依存する。
系 1・2・4 の全 j 拡張は有限パターンからの予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
