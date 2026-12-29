---
id: K3739
title: 6パイル族 (n,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=4 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - six-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - six-pile complete map
  - J family closed form
  - j=4 reference row solution
relations:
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
  - research/experiments/cm7-sixpile-0116z-20261229/jmap.py
  - research/experiments/cm7-sixpile-0116z-20261229/verify_jmap.py
  - research/experiments/cm7-sixpile-0116z-20261229/verify_jidentity.py
  - research/experiments/cm7-sixpile-0116z-20261229/verify_jextra.py
  - research/experiments/cm7-sixpile-0116z-20261229/output/verify_jmap.txt
  - research/experiments/cm7-sixpile-0116z-20261229/output/verify_jidentity.txt
  - research/experiments/cm7-sixpile-0116z-20261229/output/verify_jextra.txt
experiment: research/experiments/cm7-sixpile-0116z-20261229/
---

# K3739: 6パイル族 (n,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は jmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。6パイル族を

J_w(n,y) = H(y+w, (n,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1,1,1,1,1) の子はちょうど:

- 石除去 (n≥2): (n−1,1,1,1,1,1) @ (R−1, z) → J_{w−1}(n−1, y)
- 1パイル除去: (n,1,1,1,1) @ (R−1, z+1) → I_{w−2}(n, y+1)   (I は K3738 定理I・既証明)
- z手 (y≥1): 1 ^ J_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

J_w(n,y) = mex( {J_{w−1}(n−1,y)} [n≥2] ∪ {I_{w−2}(n,y+1)} ∪ {1^J_w(n,y−1)} [y≥1] )

を engine に対して 29,469 セル検証、BAD=0。

## 定理 J (6パイル完全マップ)

[n even]=1−n mod 2, B(n)=n+5+[n even], R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 10 点**:
  (1,3): C(0) / (1,5): Ones(4,0) / (1,9): Ones(2,0) / (2,4): C(1) /
  (2,6): Zeros(3,1) / (2,10): SAT(12) / (3,5): SAT(B(3)) / (3,7): Ones(2,0) /
  (3,9): C(0) / (3,11): SAT(12)
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11}**: J = 2[R奇] (R<B(n)) / [n even] (R≥B(n))
- **(B) w=1**: n奇 → 1 (y≤n+4) / 2 (y=n+5) / 0 (y≥n+6) / n偶 → 1
- **(C) w=5**: n奇 → 1 (y≤n) / 2 (y=n+1) / 0 (y≥n+2) / n偶 → 1
- **(D) w=9**: n奇 → 1 (y≤n−4) / 2 (y=n−3) / 0 (y≥n−2) / n偶 → 1
- **(E) n奇**:
  - 偶数w, 12≤w≤n+5: J = 1 (y≤n−7) / 2 (y=n−6) / 0 (y≥n−5)
  - w=n+7: J = 1 (y≤n−9) / 2 (y=n−8) / 0 (y≥n−7)
  - w=n+9: J = 1 (y≤n−11) / 2 (y=n−10) / 0 (y≥n−9)
  - その他: J = 0
- **(F) n偶**:
  - 奇数w, 13≤w≤n+5: J = 0 (y≤n−7) / 2 (y=n−6) / 1 (y≥n−5)
  - w=n+7: J = 0 (y≤n−9) / 2 (y=n−8) / 1 (y≥n−7)
  - w=n+9: J = 0 (y≤n−11) / 2 (y=n−10) / 1 (y≥n−9)
  - その他: J = 1

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。

## 系

1. **安定化 (6パイル)**: w≥n+10 で J=[n even] (階段最終段は w=n+9)。
   **塔の安定化境界 n+2j+2 が j≤4 で確認** (n+4, n+6, n+8, n+10)。
2. **安定値 = [n≡j(2)] が j≤4 で確認** (j=1: [n奇]・j=2: [n偶]・j=3: [n奇]・j=4: [n偶])。
3. **j=4 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1,1,1,1,1) の値は J_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   転写定理の参照行側が j=4 まで閉じた。
4. **塔 j=1..4 の構造則 (メタ予想・未証明)**:
   B_j(n)=n+j+1+[n≡j(2)]、安定値=[n≡j(2)]、安定化 n+2j+2、
   階段は w≡n+1 (2) で Zeros/Ones(k, stable)、SAT 帯は
   {2,3,4} ∪ ({6..2j+3} \ {1 mod 4 の特殊 w})、特殊 w∈{1,5,9,...} (≤2j+3)。
   例外数は F:3・G:6・I:13・J:10 (I から減少 — 階段×帯衝突の一部が帯内に吸収)。
   全 j での統一定理化が次課題。

## 証明 (飽和有限ケース検証、K3734〜K3738 と同じ手法)

1. **恒等式**: J_pred(親) = mex(J_pred(子たち)) を閉形式のみで全点検証
   (石子は J_pred(n−1,w−1,y)、1パイル子は I_pred(n,w−2,y+1) (K3738 正本)、
   z子は 1^J_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤12 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤16/22/28/38, y≤20/32/44/60) で
   シグネチャ集合は 336 で飽和 (n≤10: 311、n≤14: 333、n≤18: 336、以降不変)。
   全窓で恒等式 BAD=0 (合計 109,018 点)。拡大窓 n≤26, w≤44, y≤70
   (96,902 点) でも 336 不変・BAD=0。
4. **帰納**: 基底 R=0: J_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により J_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (J_pred vs engine) | n≤22, −8≤w≤38, y≤60 | 62,282 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤38, y≤60 | 109,018 |
| 拡大飽和窓 | n≤26, −8≤w≤44, y≤70 | 96,902 |
| ランダムスポット | n≤40, −10≤w≤60, y≤100 | 3,000 |
| automaton 再検証 | n≤11, −6≤w≤23, y≤89 | 29,469 |

## 発見の経緝

K3738 の直後に同じ手法を (n,1,1,1,1,1) に適用。行分類 (n≤22, −4≤w≤36, y≤150) で
**OTHER 行が 1 行もない**完全分解 (K3738 と同様)。SAT 帯は {2,3,4,6,7,8,10,11}
(w=9 が特殊 w として抜ける)、特殊 w∈{1,5,9}、階段は 3 段
(Ones/Zeros(n−6) プラトー、(n−8) at w=n+7、(n−10) at w=n+9)。
空ランプ SAT (w≥B(n)) が C(stable) に縮退する点を分類上 C と区別する必要が
あること、分類器の SAT/Ones/Zeros 優先順位による二重表記 (Zeros(0,1)≡SAT(B'))
4 箇所を手計算で同一値確認済み。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) jmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (336、n≤18 以降不変)、に依存する。
系 1・2・4 の全 j 拡張は有限パターンからの予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
