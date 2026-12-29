---
id: K3740
title: 7パイル族 (n,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=5 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - seven-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - seven-pile complete map
  - L family closed form
  - j=5 reference row solution
relations:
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
  - research/experiments/cm7-sevenpile-0121z-20261229/lmap.py
  - research/experiments/cm7-sevenpile-0121z-20261229/verify_lmap.py
  - research/experiments/cm7-sevenpile-0121z-20261229/verify_lidentity.py
  - research/experiments/cm7-sevenpile-0121z-20261229/verify_lextra.py
  - research/experiments/cm7-sevenpile-0121z-20261229/output/verify_lmap.txt
  - research/experiments/cm7-sevenpile-0121z-20261229/output/verify_lidentity.txt
  - research/experiments/cm7-sevenpile-0121z-20261229/output/verify_lextra.txt
experiment: research/experiments/cm7-sevenpile-0121z-20261229/
---

# K3740: 7パイル族 (n,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は lmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。7パイル族を

L_w(n,y) = H(y+w, (n,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1,1,1,1,1,1) の子はちょうど:

- 石除去 (n≥2): (n−1,1,1,1,1,1,1) @ (R−1, z) → L_{w−1}(n−1, y)
- 1パイル除去: (n,1,1,1,1,1) @ (R−1, z+1) → J_{w−2}(n, y+1)   (J は K3739 定理J・既証明)
- z手 (y≥1): 1 ^ L_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

L_w(n,y) = mex( {L_{w−1}(n−1,y)} [n≥2] ∪ {J_{w−2}(n,y+1)} ∪ {1^L_w(n,y−1)} [y≥1] )

を engine に対して 29,469 セル検証、BAD=0。

## 定理 L (7パイル完全マップ)

[n odd]=n mod 2, B(n)=n+6+[n odd], R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 16 点**:
  (1,3): Zeros(6,1) / (1,7): Zeros(4,1) / (1,11): Zeros(2,1) /
  (2,4): Ones(5,0) / (2,6): C(0) / (2,8): Ones(3,0) / (2,9): C(0) /
  (2,12): Ones(1,0) / (3,5): SAT(B(3)) / (3,7): C(1) / (3,9): Zeros(2,1) /
  (3,13): SAT(14) / (4,10): Ones(1,0) / (5,11): Zeros(2,1) /
  (6,12): Ones(1,0) / (7,13): SAT(B(7))
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12}**: L = 2[R奇] (R<B(n)) / [n odd] (R≥B(n))
- **(B) w=1**: n奇 → 1 / n偶 → 1 (y≤n+5) / 2 (y=n+6) / 0 (y≥n+7)
- **(C) w=5**: n奇 → 1 / n偶 → 1 (y≤n+1) / 2 (y=n+2) / 0 (y≥n+3)
- **(D) w=9**: n奇 → 1 / n偶 → 1 (y≤n−3) / 2 (y=n−2) / 0 (y≥n−1)
- **(E) n奇**:
  - 偶数w, 14≤w≤n+5: L = 0 (y≤n−7) / 2 (y=n−6) / 1 (y≥n−5)
  - w=n+7: L = 0 (y≤n−9) / 2 (y=n−8) / 1 (y≥n−7)
  - w=n+9: L = 0 (y≤n−11) / 2 (y=n−10) / 1 (y≥n−9)
  - w=n+11: L = 0 (y≤n−13) / 2 (y=n−12) / 1 (y≥n−11)
  - その他: L = 1
- **(F) n偶**:
  - 奇数w, 13≤w≤n+5: L = 1 (y≤n−7) / 2 (y=n−6) / 0 (y≥n−5)
  - w=n+7: L = 1 (y≤n−9) / 2 (y=n−8) / 0 (y≥n−7)
  - w=n+9: L = 1 (y≤n−11) / 2 (y=n−10) / 0 (y≥n−9)
  - w=n+11: L = 1 (y≤n−13) / 2 (y=n−12) / 0 (y≥n−11)
  - その他: L = 0

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。

## 系

1. **安定化 (7パイル)**: w≥n+12 で L=[n odd] (階段最終段は w=n+11)。
   **塔の安定化境界 n+2j+2 が j≤5 で確認** (n+4, n+6, n+8, n+10, n+12)。
2. **安定値 = [n≡j(2)] が j≤5 で確認** (j=1: [n奇]・j=2: [n偶]・j=3: [n奇]・j=4: [n偶]・j=5: [n奇])。
3. **j=5 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1,1,1,1,1,1) の値は L_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   転写定理の参照行側が j=5 まで閉じた。
4. **塔 j=1..5 の構造則 (メタ予想・未証明)**:
   B_j(n)=n+j+1+[n≡j(2)]、安定値=[n≡j(2)]、安定化 n+2j+2、
   階段は w≢n(2) で Zeros/Ones(k, stable) 型、プラトー k=n−2⌈(j+1)/2⌉、
   プラトー終端 w=n+2⌊j/2⌋+1、ステップ数 ⌊(j+1)/2⌋、最終段 w=n+2j+1、
   SAT 帯 {2,3,4} ∪ ({6..2j+2+[j偶]} \ {1 mod 4 の特殊 w})、
   特殊 w∈{1,5,9,...} (≤2j+3): n≢j(2) 側は Ones(n+j+1−4i, 0)、n≡j(2) 側は C(stable)。
   例外数は F:3・G:6・I:13・J:10・L:16 (単調でない・一般則が全 j 定理化の鍵)。
   全 j での統一定理化が次課題。

## 証明 (飽和有限ケース検証、K3734〜K3739 と同じ手法)

1. **恒等式**: L_pred(親) = mex(L_pred(子たち)) を閉形式のみで全点検証
   (石子は L_pred(n−1,w−1,y)、1パイル子は J_pred(n,w−2,y+1) (K3739 正本)、
   z子は 1^L_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤13 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤16/22/28/40, y≤20/32/44/60) で
   シグネチャ集合は 366 で飽和 (n≤10: 325、n≤14: 349、n≤18: 366、以降不変)。
   全窓で恒等式 BAD=0 (合計 111,702 点)。拡大窓 n≤26, w≤46, y≤70
   (100,594 点) でも 366 不変・BAD=0。
4. **帰納**: 基底 R=0: L_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により L_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (L_pred vs engine) | n≤22, −8≤w≤40, y≤60 | 64,966 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤40, y≤60 | 111,702 |
| 拡大飽和窓 | n≤26, −8≤w≤46, y≤70 | 100,594 |
| ランダムスポット | n≤40, −10≤w≤60, y≤100 | 3,000 |
| automaton 再検証 | n≤11, −6≤w≤23, y≤89 | 29,469 |

## 発見の経緝

K3739 の直後に同じ手法を (n,1,1,1,1,1,1) に適用。行分類 (n≤22, −4≤w≤40, y≤150) で
**OTHER 行が 1 行もない**完全分解 (K3738/K3739 と同様)。SAT 帯は {2,3,4,6,7,8,10,11,12}
(w=9 が特殊 w として抜ける)、特殊 w∈{1,5,9}、階段は 4 段
(Zeros/Ones(n−6) プラトー、(n−8) at w=n+7、(n−10) at w=n+9、(n−12) at w=n+11)。
例外は 16 点で J の 10 から増加: (5,11)・(6,12)・(7,13) といった中 n の
階段×帯衝突が新登場 (dense 出力の目視読み取りは (5,13) 誤読リスク大 —
機械整形で読み、アンカー BAD=0 で最終確認)。
空ランプ SAT (w≥B(n)) が C(stable) に縮退する点・分類器の SAT/Ones/Zeros 優先順位に
よる二重表記 (Zeros(0,1)≡SAT(B')) は手計算で同一値確認済み。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) lmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (366、n≤18 以降不変)、に依存する。
系 1・2・4 の全 j 拡張は有限パターンからの予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
