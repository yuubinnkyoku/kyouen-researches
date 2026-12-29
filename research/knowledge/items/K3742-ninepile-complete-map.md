---
id: K3742
title: 9パイル族 (n,1,1,1,1,1,1,1,1) の完全閉形式マップ (対角座標): 参照行 j=7 スライスの完全解、飽和有限ケース検証による全称証明
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - nine-pile-family
  - closed-form
  - saturated-finite-case-verification
  - line-family-reference-rows
aliases:
  - nine-pile complete map
  - N family closed form
  - j=7 reference row solution
relations:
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
  - research/experiments/cm7-ninepile-0138z-20261229/Nmap.py
  - research/experiments/cm7-ninepile-0138z-20261229/verify_nmap.py
  - research/experiments/cm7-ninepile-0138z-20261229/verify_nidentity.py
  - research/experiments/cm7-ninepile-0138z-20261229/verify_nextra.py
  - research/experiments/cm7-ninepile-0138z-20261229/output/verify_nmap.txt
  - research/experiments/cm7-ninepile-0138z-20261229/output/verify_nidentity.txt
  - research/experiments/cm7-ninepile-0138z-20261229/output/verify_nextra.txt
experiment: research/experiments/cm7-ninepile-0138z-20261229/
---

# K3742: 9パイル族 (n,1,1,1,1,1,1,1,1) の完全閉形式マップ

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内の全称命題。機械検証証明 (飽和有限ケース検証 + R 強帰納)。
証明の正当性は Nmap.py の決定木列挙の完全性とシグネチャ設計・飽和に依存する
(下記「証明」および kit NOTES.md)。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。9パイル族を

N_w(n,y) = H(y+w, (n,1,1,1,1,1,1,1,1), y)

とおく。engine (pin 447f639d) の移動セマンティクスより、X=(n,1,1,1,1,1,1,1,1) の子はちょうど:

- 石除去 (n≥2): (n−1,1,1,1,1,1,1,1,1) @ (R−1, z) → N_{w−1}(n−1, y)
- 1パイル除去: (n,1,1,1,1,1,1,1) @ (R−1, z+1) → M_{w−2}(n, y+1)   (M は K3741 定理M・既証明)
- z手 (y≥1): 1 ^ N_w(n, y−1)

の 3 種 (値重複パイルは engine が dedup、n=1 は石除去なし)。automaton 恒等式

N_w(n,y) = mex( {N_{w−1}(n−1,y)} [n≥2] ∪ {M_{w−2}(n,y+1)} ∪ {1^N_w(n,y−1)} [y≥1] )

を engine に対して 33,429 セル検証、BAD=0。

## 定理 N (9パイル完全マップ)

[n odd]=n mod 2, B(n)=n+8+[n odd], R=y+w として、全 R≥0, n≥1, y≥0:

- **例外 26 点 (全 n≤8)**:
  (1,3): Zeros(8,1) / (1,7): Zeros(6,1) / (1,11): Zeros(4,1) / (1,15): Zeros(2,1) /
  (2,4): Ones(7,0) / (2,6): C(0) / (2,8): Ones(5,0) / (2,12): Ones(3,0) /
  (2,16): Ones(1,0) / (3,5): SAT(B(3)) / (3,7): C(1) / (3,9): Zeros(4,1) /
  (3,11): C(1) / (3,13): Zeros(2,1) / (3,17): SAT(18) / (4,10): Ones(3,0) /
  (4,13): C(0) / (4,14): Ones(1,0) / (5,11): Zeros(4,1) / (5,15): Zeros(2,1) /
  (6,12): Ones(3,0) / (6,16): Ones(1,0) / (7,13): SAT(B(7)) / (7,15): C(1) /
  (7,17): SAT(18) / (8,17): C(0)
- **(A) w≤0 または w∈{2,3,4,6,7,8,10,11,12,14,15,16}**: N = 2[R奇] (R<B(n)) / [n odd] (R≥B(n))
- **(B) 特殊 w∈{1,5,9,13,17}** (w=1+4i, i=0..4):
  n奇 → 1
  n偶 → 1 (y≤n+7−4i) / 2 (y=n+8−4i) / 0 (y≥n+9−4i)   [Ones(n+8−4i, 0)]
- **(E) n奇**:
  - 偶数w, 18≤w≤n+7: N = 0 (y≤n−9) / 2 (y=n−8) / 1 (y≥n−7)
  - w=n+9: N = 0 (y≤n−11) / 2 (y=n−10) / 1 (y≥n−9)
  - w=n+11: N = 0 (y≤n−13) / 2 (y=n−12) / 1 (y≥n−11)
  - w=n+13: N = 0 (y≤n−15) / 2 (y=n−14) / 1 (y≥n−13)
  - w=n+15: N = 0 (y≤n−17) / 2 (y=n−16) / 1 (y≥n−15)
  - その他 (偶数w>n+15・奇数w≥19): N = 1
- **(F) n偶**:
  - 奇数w, 19≤w≤n+7: N = 1 (y≤n−9) / 2 (y=n−8) / 0 (y≥n−7)
  - w=n+9: N = 1 (y≤n−11) / 2 (y=n−10) / 0 (y≥n−9)
  - w=n+11: N = 1 (y≤n−13) / 2 (y=n−12) / 0 (y≥n−11)
  - w=n+13: N = 1 (y≤n−15) / 2 (y=n−14) / 0 (y≥n−13)
  - w=n+15: N = 1 (y≤n−17) / 2 (y=n−16) / 0 (y≥n−15)
  - その他 (奇数w>n+15・偶数w≥18): N = 0

負の k の Ones(k)/Zeros(k) と空ランプの SAT (w≥B(n)) は自然に定数末尾に縮退し、
小 n の定数ケースと整合する。基底 R=0 は (A) SAT で R=0<B(n) → 0 = H(0,X,z)。

## 系

1. **安定化 (9パイル)**: w≥n+16 で N=[n odd] (階段最終段は w=n+15)。
   **塔の安定化境界 n+2j+2 が j≤7 で確認** (n+4, n+6, ..., n+16)。
2. **安定値 = [n≡j(2)] が j≤7 で確認** (j=7: [n odd])。
3. **j=7 参照行の完全解**: ライン族 (m,b,1^j) の反対角線転写 (K3732/K3733) の
   参照行 (k−1,1,1,1,1,1,1,1,1) の値は N_{R−z}(k−1,z) として全 (k,R,z) で閉形式化。
   転写定理の参照行側が j=7 まで閉じた。
4. **塔 j=1..7 の構造則 (メタ予想・未証明)**:
   B_j(n)=n+j+1+[n≡j(2)]、安定値=[n≡j(2)]、安定化 n+2j+2、
   階段は w≢n(2) で Zeros/Ones(k, stable) 型、プラトー k=n−2⌈(j+1)/2⌉、
   プラトー終端 w=n+2⌊j/2⌋+1、ステップ数 ⌊(j+1)/2⌋、最終段 w=n+2j+1、
   SAT 帯 {2,3,4} ∪ ({6..2j+3} \ {1 mod 4 の特殊 w})。
   **特殊 w の則が j=7 で修正された**: 従来の「1 mod 4, ≤2j+1」は j=7 で破綻
   (N は 17=2j+3 まで特殊)。正しい則は「1 mod 4 かつプラトー開始 (2j+4/2j+5)
   未満」で、j=5 では w=13 の特殊値 Ones(n−6) がプラトー値と一致して併合、
   j=6 では w=17 の特殊値 Ones(n−9) がプラトー値 Zeros(n−8) と不一致のため
   13 で止まり、j=7 では w=17 の特殊値 Ones(n−8) がプラトー値と再一致する。
   例外数は F:3・G:6・I:13・J:10・L:16・M:23・N:26 (単調でない)。
   全 j での統一定理化が次課題。

## 証明 (飽和有限ケース検証、K3734〜K3741 と同じ手法)

1. **恒等式**: N_pred(親) = mex(N_pred(子たち)) を閉形式のみで全点検証
   (石子は N_pred(n−1,w−1,y)、1パイル子は M_pred(n,w−2,y+1) (K3741 正本)、
   z子は 1^N_pred(w,n,y−1))。
2. **シグネチャ**: 恒等式の真偽は (親と 3 子の決定パス, (n,w,y) のパリティ) の
   みで決まる。葉の式はパスが決まればパリティの純関数、子のパリティは親から決まる。
   分岐条件の定数はすべて |c|≤18 で有界。
3. **飽和**: 拡大窓 4 段階 (n≤10/14/18/22, w≤20/26/32/52, y≤20/32/44/60) で
   シグネチャ集合は 341 で飽和 (n≤10: 258、n≤14: 305、n≤18: 331、n≤22: 341)。
   全窓で恒等式 BAD=0 (合計 133,734 点)。拡大窓 n≤26, −8≤w≤56, y≤70
   (119,054 点) でも 341 不変・BAD=0 (飽和確定)。
4. **帰納**: 基底 R=0: N_pred=0 (SAT 帯で 2[R奇]=0) = H(0,X,z)。
   R 強帰納により N_pred = H が全 (R,n,z) で成立。

## 検証 (kit output/、全 BAD=0)

| チェック | 窓 | 点数 |
|---|---|---|
| 直接アンカー (N_pred vs engine) | n≤22, −8≤w≤50, y≤60 | 78,386 |
| 恒等式+飽和 (4 窓) | 最大 n≤22, −8≤w≤52, y≤60 | 133,734 |
| 拡大飽和窓 | n≤26, −8≤w≤56, y≤70 | 119,054 |
| ランダムスポット | n≤40, −10≤w≤70, y≤100 | 3,000 |
| automaton 再検証 | n≤11, −6≤w≤27, y≤89 | 33,429 |

## 発見の経緯

K3741 の直後に同じ手法を (n,1,1,1,1,1,1,1,1) に適用。行分類 (n≤22, −4≤w≤50, y≤150) で
**OTHER 行が 1 行もない**完全分解 (K3738〜K3741 と同様)。SAT 帯は
{2,3,4,6,7,8,10,11,12,14,15,16}、特殊 w∈{1,5,9,13,17}、階段は 5 段
(Zeros/Ones(n−8) プラトー、(n−10) at w=n+9、(n−12) at w=n+11、
(n−14) at w=n+13、(n−16) at w=n+15)。例外は 26 点で M の 23 から増加:
(3,17)/(7,17) の SAT(18)=SAT(2j+4) 型と (2,16)/(4,14)/(6,16)/(8,17) の
特殊 w=17 の小 n 縮退型が新登場。**特殊 w の「≤2j+1」則の破綻を j=7 で初めて検出**
(メタ予想の修正: プラトー開始未満の 1 mod 4)。探索は find_nexc.py による
一般則との機械比較で 26 例外行を特定 (目視読み取り不使用)。

## エピステミック定型

本項は pinned engine model 447f639d 内の全称命題・機械検証証明である。
証明の正当性は (a) Nmap.py の決定木がマップの全ケースを漏れなく実装していること、
(b) シグネチャ (親+3子のパス+パリティ) で恒等式の真偽が決まること、
(c) シグネチャ集合の飽和 (341、n≤26 拡大窓で不変)、に依存する。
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
