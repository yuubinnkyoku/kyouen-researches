---
id: K3741
title: 8パイル族 (n,1,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=6 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - eight-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - eight-pile complete map
  - M family closed form
  - j=6 reference row solution
relations:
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
  - research/experiments/cm7-eightpile-0131z-20261229/Mmap.py
  - research/experiments/cm7-eightpile-0131z-20261229/verify_mmap.py
  - research/experiments/cm7-eightpile-0131z-20261229/verify_midentity.py
  - research/experiments/cm7-eightpile-0131z-20261229/verify_mextra.py
  - research/experiments/cm7-eightpile-0131z-20261229/output/verify_mmap.txt
  - research/experiments/cm7-eightpile-0131z-20261229/output/verify_midentity.txt
  - research/experiments/cm7-eightpile-0131z-20261229/output/verify_mextra.txt
experiment: research/experiments/cm7-eightpile-0131z-20261229/
---

# K3741: 8パイル族 (n,1,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は Mmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。8パイル族を

M_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1,1,1,1,1,1,1) の子はちょうど:

- 石除去 (n≥2): (n−1,1,1,1,1,1,1,1) @ (R−1, z) → M_{w−1}(n−1, y)
- 1パイル除去: (n,1,1,1,1,1,1) @ (R−1, z+1) → L_{w−2}(n, y+1)   (L は K3740 定理L・既証明)
- z手 (y≥1): 1 ^ M_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

M_w(n,y) = mex( {M_{w−1}(n−1,y)} [n≥2] ∪ {L_{w−2}(n,y+1)} ∪ {1^M_w(n,y−1)} [y≥1] )

を engine に対して 31,449 セル検証、BAD=0。

## 定理 M (8パイル完全マップ)

[n even]=1−n mod 2, B(n)=n+7+[n even], R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 23 点 (全 n≤7)**:
  (1,3): C(0) / (1,5): Ones(6,0) / (1,7): C(0) / (1,9): Ones(4,0) / (1,13): Ones(2,0) /
  (2,4): C(1) / (2,6): Zeros(5,1) / (2,8): C(1) / (2,10): Zeros(3,1) / (2,14): Zeros(1,1) /
  (3,5): SAT(B(3)) / (3,7): Ones(4,0) / (3,9): C(0) / (3,11): Ones(2,0) / (3,15): Ones(0,0) /
  (4,10): C(1) / (4,12): SAT(14) / (5,11): C(0) / (5,13): Ones(2,0) /
  (6,12): C(1) / (6,14): SAT(16) / (7,13): Ones(0,0) / (7,15): Ones(0,0)
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12,14,15}**: M = 2[R奇] (R<B(n)) / [n even] (R≥B(n))
- **(B) 特殊 w∈{1,5,9,13}** (w=1+4k, k=0..3):
  n奇 → 1 (y≤n+6−4k) / 2 (y=n+7−4k) / 0 (y≥n+8−4k)   [Ones(n+7−4k, 0)]
  n偶 → 1
- **(E) n奇**:
  - 偶数w, 16≤w≤n+7: M = 1 (y≤n−9) / 2 (y=n−8) / 0 (y≥n−7)
  - w=n+9: M = 1 (y≤n−11) / 2 (y=n−10) / 0 (y≥n−9)
  - w=n+11: M = 1 (y≤n−13) / 2 (y=n−12) / 0 (y≥n−11)
  - w=n+13: M = 1 (y≤n−15) / 2 (y=n−14) / 0 (y≥n−13)
  - その他 (偶数w>n+13・奇数w≥17): M = 0
- **(F) n偶**:
  - 奇数w, 17≤w≤n+7: M = 0 (y≤n−9) / 2 (y=n−8) / 1 (y≥n−7)
  - w=n+9: M = 0 (y≤n−11) / 2 (y=n−10) / 1 (y≥n−9)
  - w=n+11: M = 0 (y≤n−13) / 2 (y=n−12) / 1 (y≥n−11)
  - w=n+13: M = 0 (y≤n−15) / 2 (y=n−14) / 1 (y≥n−13)
  - その他 (奇数w>n+13・偶数w≥16): M = 1

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。(3,15)/(7,13)/(7,15) の Ones(0,0) は
SAT(16)/SAT(14) の tail 0 と同値。

## 系

1. **安定化 (8パイル)**: w≥n+14 で M=[n even] (階段最終段は w=n+13)。
   **塔の安定化境界 n+2j+2 が j≤6 で確認** (n+4, n+6, n+8, n+10, n+12, n+14)。
2. **安定値 = [n≡j(2)] が j≤6 で確認** (j=1: [n奇]・j=2: [n偶]・j=3: [n奇]・
   j=4: [n偶]・j=5: [n奇]・j=6: [n偶])。
3. **j=6 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1,1,1,1,1,1,1) の値は M_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   転写定理の参照行側が j=6 まで閉じた。
4. **塔 j=1..6 の構造則 (メタ予想・未証明)**:
   B_j(n)=n+j+1+[n≡j(2)]、安定値=[n≡j(2)]、安定化 n+2j+2、
   階段は w≢n(2) で Zeros/Ones(k, stable) 型、プラトー k=n−2⌈(j+1)/2⌉、
   プラトー終端 w=n+2⌊j/2⌋+1、ステップ数 ⌊(j+1)/2⌋、最終段 w=n+2j+1、
   SAT 帯 {2,3,4} ∪ ({6..2j+2+[j偶]} \ {1 mod 4 の特殊 w})、
   特殊 w∈{1,5,9,...} (≤2j+1): n≢j(2) 側は Ones(n+j+1−4i, 0)、n≡j(2) 側は C(stable)。
   例外数は F:3・G:6・I:13・J:10・L:16・M:23 (単調でない・一般則が全 j 定理化の鍵)。
   j=6 で全パターン (B_j・帯・特殊 w・プラトー・階段・安定化) がメタ予想どおり
   であることを確認。全 j での統一定理化が次課題。

## 証明 (飽和有限ケース検証、K3734〜K3740 と同じ手法)

1. **恒等式**: M_pred(親) = mex(M_pred(子たち)) を閉形式のみで全点検証
   (石子は M_pred(n−1,w−1,y)、1パイル子は L_pred(n,w−2,y+1) (K3740 正本)、
   z子は 1^M_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤16 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤18/24/30/46, y≤20/32/44/60) で
   シグネチャ集合は 358 で飽和 (n≤10: 297、n≤14: 333、n≤18: 355、n≤22: 358)。
   全窓で恒等式 BAD=0 (合計 122,718 点)。拡大窓 n≤26, −8≤w≤50, y≤70
   (107,978 点) でも 358 不変・BAD=0 (飽和確定)。
4. **帰納**: 基底 R=0: M_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により M_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (M_pred vs engine) | n≤22, −8≤w≤44, y≤60 | 70,334 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤46, y≤60 | 122,718 |
| 拡大飽和窓 | n≤26, −8≤w≤50, y≤70 | 107,978 |
| ランダムスポット | n≤40, −10≤w≤64, y≤100 | 3,000 |
| automaton 再検証 | n≤11, −6≤w≤25, y≤89 | 31,449 |

## 発見の経緝

K3740 の直後に同じ手法を (n,1,1,1,1,1,1,1) に適用。行分類 (n≤22, −4≤w≤44, y≤150) で
**OTHER 行が 1 行もない**完全分解 (K3738/K3739/K3740 と同様)。SAT 帯は
{2,3,4,6,7,8,10,11,12,14,15} (w=13 が特殊 w として抜ける)、特殊 w∈{1,5,9,13}、
階段は 4 段 (Ones/Zeros(n−8) プラトー、(n−10) at w=n+9、(n−12) at w=n+11、
(n−14) at w=n+13)。例外は 23 点で L の 16 から増加: (4,12)・(6,14) の
SAT(B') 型中 n 衝突と (7,13)/(7,15) の Ones(0,0) 型が新登場
(dense 出力の目視読み取りは n=4 w=14 と (6,12) を誤読しかけた —
機械整形で読み、アンカー BAD=0 で最終確認)。
空ランプ SAT (w≥B(n)) が C(stable) に縮退する点・分類器の SAT/Ones/Zeros 優先順位に
よる二重表記 (Ones(0,0)≡SAT(B') tail 0) は手計算で同一値確認済み。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) Mmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (358、n≤26 拡大窓で不変)、に依存する。
系 1・2・4 の全 j 拡張は有限パターンからの予想であり未証明。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。

## 訂正 (2026-12-29・K3743 探索で検出)

kit NOTES.md の塔構造則メタ節の階段型規則が転置していた
(誤: n≢j(2)→Zeros(k,1)、n≡j(2)→Ones(k,0))。
正: **n≡j(2)→Zeros(k,1)、n≢j(2)→Ones(k,0)** (K3740 の原本表現が正しく、
j=8 (K3743) のデータで再確認)。系 4 の本文は方向を特定していなかったため無傷。
定理のマップ本体 (Mmap.py/Nmap.py)・証明・検証 (全 BAD=0) は最初から正しく、
影響はメタ予想の記述のみ。kit NOTES.md は訂正済み (MANIFEST 更新含む)。
