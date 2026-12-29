---
id: K3754
title: 参照行塔 (n,1^{j+1}) の例外数列 count(j) の周期 4 準多項式閉形式: K3749 則の領域計算からの engine-free 導出、j∈{2,4..25} の 22 点正確一致 (j=20..25 は窓内 engine 検証で条項別 24 数値も完全一致)、次点予測 count(26)=288
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - line-family-reference-rows
  - unified-exception-family-law
  - quasipolynomial-closed-form
aliases:
  - exception count closed form
  - law-count quasipolynomial
relations:
  - type: extends
    target: K3749
  - type: extends
    target: K3751
  - type: extends
    target: K3753
  - type: related
    target: K3752
  - type: supports
    target: K3732
  - type: related
    target: K3755
  - type: related
    target: K3756
  - type: related
    target: K3757
artifacts:
  - research/experiments/cm7-exccount-0455z-20261229/exc_count.py
  - research/experiments/cm7-exccount-0455z-20261229/verify_exccount.py
  - research/experiments/cm7-exccount-0455z-20261229/output/verify_exccount.txt
  - research/experiments/tower-j2025-0930z-20261229/output/verify_j2025.txt
experiment: research/experiments/cm7-exccount-0455z-20261229/
---

# K3754: 参照行塔の例外数列の閉形式

**スコープの区分 (重要)**: 本項は 3 層に分かれる。
(a) K3749 統一例外族則の領域計算から導かれる **law-count** の閉形式は
初等整数計算であり j=1..200 を機械検証済み (定理)。
(b) 「law-count = 実際の例外表サイズ」は法則+generic 構造が j で成立する
ことに条件付き (j≤15 は各 map で全称証明・j∈{2,4..25} の 22 点で
engine 検証例外表と正確一致)。
(c) j≥26 の count は**予測** (法則自体が j≥26 で未証明)。
pinned engine model 447f639d 内の命題。11×11 空盤は管轄外 (UNKNOWN 不変)。

## 主張

K3749 の統一例外族則 (FAM/CROW/SATB/STEP0 + generic 句) の各行の
可視領域を j のみの関数として機械積分すると、参照行塔 (n,1^{j+1}) の
例外表サイズ count(j) は周期 4 の二次準多項式になる:

- **j≡0 (mod 4)**: count(j) = j(3j+8)/8
- **j≡1 (mod 4)**: count(j) = (11j²+38j+79)/32
- **j≡2 (mod 4)**: count(j) = (3j²+10j+16)/8
- **j≡3 (mod 4)**: count(j) = (11j²+34j+55)/32

条項別も閉形式を持つ (すべて j=1..60 で exact fit):

- FAM(j): j²/4 + (j/2)[j≡0,2(4)] + (3j/4)[j≡1,3(4)] + {0,1,1,1/2}[j mod 4]
- CROWvis(j): j²/8 + {j/4, −j/16, j/2, −3j/16}[j mod 4]
  + {0, −1/32, 1/2, 23/32}[j mod 4]
- SATB(j) = ⌊(j+3)/4⌋
- STEP0(j) = [j奇]·⌊(j+3)/4⌋

## 出版例外表との照合 (22 点正確一致)

engine 検証済みの例外数列 (j=1..25):
3, 6, 13, 10, 16, 23, 26, 32, 41, 52, 55, 66, 76, 93, 95, 112, 122,
146, 146, 170, 179, 211, 208, 240, 247。

law-count は j∈{2,4,6..25} の **22 点で正確一致**。j=1,3,5 の偏差は
K3749 で文書済み:

- **law-only 行**: (2,5)@j=1, (4,9)@j=3, (6,13)@j=5。法則には載るが
  当該 j では generic 句が同じ値を与えるため例外表に現れない
  (j=1: 4−1=3・j=5: 17−1=16)。
- **j=3 の追加偏差**: I map の冗長 6 行 (8−1+6=13)。

## 予測 (反証可能)

count(26)=288 (= FAM 183 + CROWvis 98 + SATB 7 + STEP0 0・j≡2(4) 句)。
数列は非単調 (13→10・211→208 の 2 下降)・j=18,19 で同値対。
j=26 ステップ (27パイル族) の窓内 engine 検証で直接反証可能。

**追記 (2026-12-29・K3755/K3756/K3757 で確認)**: count(16)=112 は engine 検証済み。
18パイル族 (n,1^17) の例外表は正確に 112 行 = FAM 72 + CROW 36 + SATB 4 +
STEP0 0 で、条項別の準多項式予測 (FAM(16)=72・CROWvis(16)=36・SATB(16)=4・
STEP0(16)=0) もすべて正確一致。さらに **K3757 の統一構造による窓内 engine
検証で j=17,18,19 の 3 新点もすべて正確成立**: count(17)=122 = FAM 86 +
CROW 26 + SATB 5 + STEP0 5 (STEP0 の j奇復帰を確認)・count(18)=146 =
FAM 91 + CROW 50 + SATB 5 + STEP0 0・count(19)=146 = FAM 105 + CROW 31 +
SATB 5 + STEP0 5 (**j=18,19 で数列初の同値対を確認**)。条項別予測 12 数値
すべて一致。閉形式は 4 連続新点 (j=16..19) を通過。

**追記 2 (2026-12-29・0930z 高速レーン・j=20..25 窓内検証)**:
**count(20)=170・count(21)=179・count(22)=211・count(23)=208・
count(24)=240・count(25)=247 が 6 新点すべて engine 窓内検証で正確成立**
(K3757 統一構造との比較 BAD=0・法則集合==発見集合・set equality)。
条項別予測も 24 数値すべて一致:
j=20: FAM 110/CROW 55/SATB 5/STEP0 0・j=21: 127/40/6/6・
j=22: 133/72/6/0・j=23: 150/46/6/6・j=24: 156/78/6/0・j=25: 176/57/7/7。
閉形式は **10 連続新点 (j=16..25) を通過**・照合は 22 点正確一致に更新。
2 番目の非単調下降 211→208 (j=22→23) を確認。残る予測は j≥26
(count(26)=288 が次点・j≡2(4) 句)。

## 導出の要点 (kit NOTES.md 参照)

- **FAM**: w≡n+2[j奇](4)・2n+[j偶]≤w≤min(2j+3, s(n,j))・
  s=2j+4+[n奇]−2[n≡0,3(4)] (k≥0 ⟺ w≤s・積分性は残差から自動)。
- **CROWvis**: 帯行 (w≢1(4), w≤2j+3) は w<B(n) で可視・
  特殊行 (w≡1(4)) は j偶のみ (残差が n≡3(4) を強制)。
  **可視条件は k=n+j+2−w≥0 ⟺ w≤n+j+2 (n+j+1 でない)** —
  この修正で j=4,8,12 の不一致が解消した。
  プラトー/階段行は族残差 (すべて w≡n(2)) と衝突しない。
- **SATB**: n≡3(4)・n≤j+1+[j奇]。**STEP0**: j奇のみ・
  n≡−j−1(4)・n≤j+1。

## 検証 (kit output/verify_exccount.txt、全 green)

| チェック | 範囲 | 結果 |
|---|---|---|
| 準多項式 vs 領域計算 | j=1..200 | 全点一致 (0 mismatch) |
| 条項別準多項式 fit | j=1..60 | 全 exact |
| 出版例外表照合 | j=1..15 | 12 正確一致・3 偏差は既知原因 |
| 窓内 engine 検証 (K3757 経由) | j=16..25 | 10 新点すべて正確一致 (条項別も) |

## 意義

- 例外数列が j についての準多項式であることが法則の直接帰結として
  導かれ、K3732 (参照行塔の構造) の定量的裏付けとなる。
- 新 j ステップの検証が「閉形式 vs 実測例外表」の一点比較に圧縮される
  (j=17..25 の 9 ステップで実証・次は j=26・count(26)=288)。
- 統一 generic 構造の定式化に必要な可視条件 (w≤n+j+2) が確定した。

## エピステミック定型

本項の閉形式導出は初等整数計算 (j=1..200 機械検証) だが、
「law-count = 実際の例外表サイズ」は j≤15 の全称証明と 22 点の
engine 検証正確一致 (j∈{2,4..25}) に基づく条件付き命題
(j=17..25 は窓内検証・j=20..25 は法則集合==発見集合まで確認)。
j≥26 の count は予測 (法則自体が j≥26 で未証明)。
pinned engine model 447f639d 内の命題。11×11 空盤は管轄外 (UNKNOWN 不変)。
verdicts 不消費。adoption-pending scratch。WIN/LOSS 判定は chain-owner 専権。
check.py / build.py 未実行 (PC 到達不可・scheduled task)。
