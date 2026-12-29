---
id: K3750
title: 16パイル族 (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=14 スライスの完全解、2j+3 の SAT 帯入り、STEP0 不出現、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - sixteen-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - sixteen-pile complete map
  - V family closed form
  - j=14 reference row solution
relations:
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
    target: K3749
artifacts:
  - research/experiments/cm7-sixteenpile-0424z-20261229/Vmap.py
  - research/experiments/cm7-sixteenpile-0424z-20261229/verify_vmap.py
  - research/experiments/cm7-sixteenpile-0424z-20261229/verify_videntity.py
  - research/experiments/cm7-sixteenpile-0424z-20261229/verify_vextra.py
  - research/experiments/cm7-sixteenpile-0424z-20261229/verify_vsat.py
  - research/experiments/cm7-sixteenpile-0424z-20261229/output/verify_vmap.txt
  - research/experiments/cm7-sixteenpile-0424z-20261229/output/verify_videntity.txt
  - research/experiments/cm7-sixteenpile-0424z-20261229/output/verify_vextra.txt
  - research/experiments/cm7-sixteenpile-0424z-20261229/output/verify_vsat.txt
experiment: research/experiments/cm7-sixteenpile-0424z-20261229/
---

# K3750: 16パイル族 (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は Vmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。16パイル族を

V_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1^15) の子はちょうど:

- 石除去 (n≥2): (n−1,1^15) @ (R−1, z) → V_{w−1}(n−1, y)
- 1パイル除去: (n,1^14) @ (R−1, z+1) → U_{w−2}(n, y+1)   (U は K3748 定理U・既証明)
- z手 (y≥1): 1 ^ V_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

V_w(n,y) = mex( {V_{w−1}(n−1,y)} [n≥2] ∪ {U_{w−2}(n,y+1)} ∪ {1^V_w(n,y−1)} [y≥1] )

を engine に対して 55,044 セル検証、BAD=0。

## 定理 V (16パイル完全マップ)

[n even]=1−n mod 2 (=安定値 c、j=14 偶)、B(n)=n+15+[n even]、R=y+w として、
全 R≥0, n≥1, y≥0:

- **例外 93 点 (全 n≤15・K3749 統一則 FAM/CROW/SATB から機械生成、
  STEP0 行ゼロ)**:
  FAM 57 行: w≡n(4)・2n+1≤w≤31・2k+w=32+[n奇]−2[n≡0,3(4)] の
  Zeros(k,1) (n偶) / Ones(k,0) (n奇)。代表点:
  (1,5):O(14) (1,9):O(12) (1,13):O(10) (1,17):O(8) (1,21):O(6) (1,25):O(4) (1,29):O(2) /
  (2,6):Z(13) (2,10):Z(11) (2,14):Z(9) (2,18):Z(7) (2,22):Z(5) (2,26):Z(3) (2,30):Z(1) /
  (3,7):O(12) (3,11):O(10) (3,15):O(8) (3,19):O(6) (3,23):O(4) (3,27):O(2) (3,31):O(0) /
  (4,12):Z(9) (4,16):Z(7) (4,20):Z(5) (4,24):Z(3) (4,28):Z(1) /
  (5,13):O(10) (5,17):O(8) (5,21):O(6) (5,25):O(4) (5,29):O(2) /
  (6,14):Z(9) (6,18):Z(7) (6,22):Z(5) (6,26):Z(3) (6,30):Z(1) /
  (7,15):O(8) (7,19):O(6) (7,23):O(4) (7,27):O(2) (7,31):O(0) /
  (8,20):Z(5) (8,24):Z(3) (8,28):Z(1) /
  (9,21):O(6) (9,25):O(4) (9,29):O(2) /
  (10,22):Z(5) (10,26):Z(3) (10,30):Z(1) /
  (11,23):O(4) (11,27):O(2) (11,31):O(0) /
  (12,28):Z(1) / (13,29):O(2) / (14,30):Z(1) / (15,31):O(0)。
  CROW 32 行: w≡n+2(4)・w≥2n・定数 C([n even]) (可視 SAT ランプ帯と
  非縮退特殊 w のみ例外化): (1,3),(1,7),(1,11),(1,15):C(0) /
  (2,4),(2,8),(2,12),(2,16):C(1) / (3,9),(3,13),(3,17):C(0) /
  (4,10),(4,14),(4,18):C(1) / (5,11),(5,15),(5,19):C(0) /
  (6,12),(6,16),(6,20):C(1) / (7,17),(7,21):C(0) /
  (8,18),(8,22):C(1) / (9,19),(9,23):C(0) /
  (10,20),(10,24):C(1) / (11,25):C(0) / (12,26):C(1) /
  (13,27):C(0) / (14,28):C(1)。
  SATB 4 行: (3,5),(7,13),(11,21),(15,29): SAT(B(n))
  (n≡3(4)・w=2n−1<B(n)・(15,29) は SAT(30)≡O(0) と価値一致)。
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12,14,15,16,18,19,20,22,23,24,26,27,28,30,31}**:
  V = 2[R奇] (R<B(n)) / [n even] (R≥B(n))
- **(B) 特殊 w∈{1,5,9,13,17,21,25,29}** (w=1+4i, i=0..7):
  n偶 → 1
  n奇 → 1 (y≤n+14−4i) / 2 (y=n+15−4i) / 0 (y≥n+16−4i)   [Ones(n+15−4i, 0)]
- **(E) n偶 (Zeros 型・奇数w), w≥33 奇数w**:
  - 奇数w, 33≤w≤n+15: V = 0 (y≤n−17) / 2 (y=n−16) / 1 (y≥n−15)
  - w=n+17/19/21/23/25/27/29: Zeros(n−18/−20/−22/−24/−26/−28/−30, 1)
  - その他: V = 1
- **(F) n奇 (Ones 型・偶数w), w≥32 偶数w**:
  - 偶数w, 32≤w≤n+15: V = 1 (y≤n−17) / 2 (y=n−16) / 0 (y≥n−15)
  - w=n+17/19/21/23/25/27/29: Ones(n−18/−20/−22/−24/−26/−28/−30, 0)
  - その他: V = 0

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。基底 R=0 は (A) SAT で R=0<B(n) → 0 = H(0,X,z)。

## 系

1. **安定化 (16パイル)**: w≥n+30 で V=[n even] (階段最終段は w=n+29)。
   **塔の安定化境界 n+2j+2 が j≤14 で確認** (n+4, ..., n+30)。
   安定化 13,200 セル engine 直接検証 BAD=0。
2. **安定値 = [n≡j(2)] が j≤14 で確認** (j=14: [n even])。
3. **j=14 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1^15) の値は V_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
4. **2j+3=31 が SAT 帯に初めて入る** (j≤13 では 2j+3 は 1 mod 4 で特殊帯側;
   j=14 は 2j+3≡3(4)。以後 j≡0,2(4) で 2j+3 が帯に入り、j≡1,3(4) で
   特殊帯に 2j+3 が到達する)。
5. **STEP0 行が j=14 でも不出現** (j偶・k=0 特殊行 n≡1(4) は FAM 残差に吸収:
   (1,17),(5,21),(9,25),(13,29) は FAM 値で上書き) — K3749 予想どおり。
6. **準線形例外族則が 5 点 (j=10,11,12,13,14) で確定**。
7. **例外数 93** (F:3・G:6・I:13・J:10・L:16・M:23・N:26・P:32・Q:41・R:52・
   S:55・T:66・U:76・V:93) — 増加 5 ステップ連続・76→93 は過去最大ジャンプ。
   93 = 57 FAM + 32 CROW + 4 SATB + 0 STEP0 が則の領域計算と正確一致 (K3751)。

## 証明 (飽和有限ケース検証、K3734〜K3748 と同じ手法)

1. **恒等式**: V_pred(親) = mex(V_pred(子たち)) を閉形式のみで全点検証
   (石子は V_pred(n−1,w−1,y)、1パイル子は U_pred(n,w−2,y+1) (K3748 正本)、
   z子は 1^V_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤32 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤34/40/46/76, y≤20/32/44/60) で
   シグネチャ 350 (264→294→323→350)、全窓 BAD=0 (合計 186,690 点)。
   エスカレーション n≤26 で +18 (386)・n≤30 で +7 (393)・
   **n≤38 (440,002 点) で +0・n≤42 (562,590 点) で +0 → 393 飽和確定**
   (+0 が 2 窓連続・K3745 エスカレーション則どおり)。
4. **帰納**: 基底 R=0: V_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により V_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (V_pred vs engine) | n≤22, −8≤w≤74, y≤60 | 110,594 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤76, y≤60 | 186,690 |
| 飽和エスカレーション | n≤26/30/34/38/42 | 178,126 + 249,210 + 336,022 + 440,002 + 562,590 |
| ランダムスポット | n≤40, −10≤w≤100, y≤100 | 3,000 |
| automaton 再検証 | n≤12, −6≤w≤41, y≤95 | 55,044 |
| 安定化 w≥n+30 | n≤22, n+30≤w≤n+44, y≤40 | 13,200 |
| 階段法則 n=18..22 | w=n+17..n+29, y≤40 | 1,400 |

## 発見の経緯

K3748 の直後に同じ手法を (n,1^15) に適用。行分類 (n≤22, −4≤w≤70, y≤150) で
**OTHER 行が 1 行もない**完全分解。初回の generic 比較で 197「例外」を検出したが、
これは比較器の 3 バグ (SAT 帯に 2j+3=31 の取りこぼし・(E)/(F) のパリティ転置
(K3743 転置ミスの再発)・退化 SAT ランプの未処理) で、セルレベル比較に切り替えて
93 点に確定 — 93 は K3749 則の領域計算 (57+32+4+0) と正確一致。
例外表は則から機械生成 (gen_vmap.py・全行 engine assert)。
j=14 は STEP0 不出現・2j+3 の帯入り・例外数 93 の 3 点すべてが
K3749 の j≥14 予想どおり (K3751 で価値検証)。
engine〜Umap は K3748 kit と同一内容 (正本流用・MANIFEST で確認)。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) Vmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (393、n≤38 以降 n≤42 まで不変)、に依存する。
系 1〜7 の全 j 拡張は有限パターンからの予想であり未証明
(K3749/K3751 は j=1..14 までを engine 直接検証)。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
