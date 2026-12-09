---
id: K1993
title: "E4 95候補分岐のε'台帳と閾値分類: PASS 9分岐 = 大域neither非存在（pos(37,1), pos(409,13), pos(1018,101), neg(33973,17876), pos(21865,3074), neg(2137,1220), neg(46804,28013), pos(5849,233), pos(8753,850)。ε'|N'| ≤ min(aL²W², Δ'R²) を満たし全軌道が10×窓に代表元）、OPEN 86分岐（ε' 10^25〜10^490超、周期>2000はfib(2002)下界）。T4'逆の反例9個（実効単位数≥2でも大域neither非実現）。同族ペア3組完全決着（両PASS×2、不可能×PASS×1、aL↔pq交換恒等式機械確認）。S4補題の機械検証（混合566×2代表元、未決定0・障害0）。z類上界台帳（95/95で known ≤ bound、gap記録）"
kind: computation
status: computed
topics: [circle-4, branch-structure, census, flip-dichotomy, quartet, pell-equation, neither]
aliases: [epsilon prime ledger, threshold classification 9 PASS, T4-prime inverse counterexamples, z-class bound ledger, global neither-free branches]
relations:
- type: extends
  target: K1979
  note: 10×窓完全点センサス（412点）をS3で再検証（on-branch・窓内・補題R・クラス再計算・計数一致 main180/flip180/both48/neither4/beyond4）した上で、K1992閾値定理によりPASS 9分岐のセンサス結果を大域結論に昇格
- type: verifies
  target: K1992
  note: 補題1（窓代表元）をcensus点172点で機械検証（軌道歩行で√ε'窓に入り max ≤ √(|N'|ε')）、T5スポット検査172点（単位作用がon-branchとクラスを保存）、補題3（S4）を混合566パターン×2代表元で機械検証、補題4（z類上界）を95/95で known ≤ bound として確認
- type: related
  target: K1977
  note: pos(89,17) は引き続き唯一の窓内neither実現分岐。z類上界208・既知8・gap=200 は同分岐の未知軌道数の上界
- type: related
  target: K1957
  note: 同族ペアの完全決着3組（pos(21865,3074)×neg(46804,28013)、pos(1018,101)×neg(2137,1220)、pos(16690,593)×neg(33973,17876)）はaL(B₁)=pq(B₂)交換ペア。quartet構造のneither側の決着として記録
artifacts:
- path: research/experiments/e4-global-neither-threshold-20261209/scripts/e4_global_neither_threshold.js
  role: verifier
  note: S0ピン→S1分岐表→S2 T4'再導出→S3センサス再検証→S4 ε'/閾値分類→S5窓代表元+T5→S6a S4補題→S6b z類上界→S6c countPP総当たり→S7要約。TOTAL_BAD=0、決定論的、2回実行byte-identical
- path: research/experiments/e4-global-neither-threshold-20261209/output/run1/e4.log
  role: log
  note: 95分岐のε'台帳（周期・桁数つきOPENリスト）、z類上界表95行、S4機械検証結果
- path: research/experiments/e4-global-neither-threshold-20261209/README.md
  role: derivation-record
---

# E4 95分岐ε'台帳・閾値分類・z側解析（K1993）

## 概要

第20セッションの計算結果。K1992の閾値定理・S4補題・z類上界を95候補分岐に
適用した**有限計算（computed）**。全称命題の正本はK1992。

## 1. ε'台帳と閾値分類

95候補分岐のラベル形Pell方程式 X²−Δ'r²=N' の基本単位 ε' を
√Δ' の連分数展開（周期 ≤ 2000 で厳密、打ち切り時は ε' > fib(2002)·√Δ'
の厳密下界）で計算し、閾値 ε'|N'| ≤ min(aL²W², Δ'R²)
（W=330736960, R=440000000、K1979の10×窓）で分類:

- **PASS 9分岐**: pos(37,1)（C=36、周期14・ε'13桁）, pos(409,13),
  pos(1018,101), neg(33973,17876), pos(21865,3074), neg(2137,1220),
  neg(46804,28013), pos(5849,233), pos(8753,850)。
- **OPEN 86分岐**: ε' が 10^25〜10^490超（周期>2000 の分岐は
  ε' > fib(2002)·√Δ' の下界でも窓を超過）。

## 2. PASS 9分岐の大域neither非存在

K1992定理2（閾値定理）+ K1979の10×窓完全列挙（当該分岐の窓内点にneitherなし）
+ T5（クラスの軌道不変性）により、**PASS 9分岐は大域的にneither点を持たない**
（窓外も含む全整数点で main/flip/both のいずれか）。

依存関係の注記: 計算入力であるK1979の窓内完全列挙の完全性は
同キットの iter==est 台帳による。本キットS3は412点の性質
（on-branch・窓内・補題R・クラス・beyond・計数）の再検証であり、
列挙完全性の再証明ではない。

### 帰結

1. **T4'の逆は偽**: 実効単位数 ≥ 2 でもneitherが実現しない分岐が9つ
   （T4'「単位数 ≤ 1 ⟹ neither不可能」の逆命题の反例）。
2. **同族ペア3組の完全決着**（aL(B₁) = pq(B₂) 交換ペア、機械確認）:
   - pos(21865,3074) × neg(46804,28013): 両PASS（両方大域neither非存在）
   - pos(1018,101) × neg(2137,1220): 両PASS
   - pos(16690,593) × neg(33973,17876): T4'不可能 × PASS
3. **pos(8753,850)**: beyond-box点を持つ唯一の分岐だったが、
   大域neither非存在が確定（第2軌道もmain/flip）。

## 3. S4補題（z側局所可解性）の機械検証

95候補の混合パターン566個（K1979の割当756・リフト808と同じパターン空間、
v₂(C)=1の2リフトは代表元 β と β+Cu に対応）の各2代表元、
計1132件の A_β = aL−bLβ² を完全因数分解（試除10^5 + 決定論的Pollard-Brent、
**未決定0**）し、奇数指数の奇素因数 ℓ がすべて
ℓ | Δ_pat ∨ Jacobi(Δ_pat|ℓ) = +1 を満たすことを確認（**障害0**）。
K1992補題3の構造証明と一致: **N_β側の局所合同条件で混合パターンを
排除できる分岐は存在しない**（K1978 S1/S2/S3のx側と対称的な完全閉鎖）。

## 4. z類軌道数上界台帳

K1992補題4により #軌道 ≤ Σ_{g²|N'} Z(|N'|/g²)。95分岐すべてで
census点の(g,z)類の数 known ≤ bound を確認（95/95、|N'| の因数分解は
全件成功）。代表値:

| 分岐 | pts | known | bound | gap |
|---|---|---|---|---|
| pos(89,17) | 8 | 8 | 208 | 200 |
| pos(37,1) | 8 | 4 | 864 | 860 |
| neg(949,493) | 4 | 2 | 45 | 43 |
| pos(554,109) | 4 | 4 | 27 | 23 |

gap は未知軌道数の上界（長期レーンの探索予算設計に使用可）。
Z の素数冪ごとの解計数は1553件の総当たり交差検証で 0 不一致。

## 5. センサス再検証（S3）

412点すべて: on-branch ✓、10×窓内 ✓、補題R（r² ≡ 9w² mod C）✓、
クラス再計算一致 ✓、beyond再計算一致 ✓、分岐ごとの計数がヘッダと一致 ✓、
総計 main 180 / flip 180 / both 48 / neither 4 / beyond 4 ✓。
neither点は pos(89,17) の (±55,±219) のみ ✓。

## エピステミック状態

- 本項目は計算結果（computed）。閾値定理・S4補題・z類上界の正本はK1992。
- 「PASS 9分岐の大域neither非存在」は証明済み定理とK1979計算の合成
  （上記の依存関係注記参照）。
- OPEN 86分岐の大域判定は未解決（形式類群の主性判定が必要）。
- 11×11 空盤は UNKNOWN（本項目は消費しない）。
- check.py/build.py 未実行（repo checkoutなし・パソコン到達不可・慣例開示）。

## 次の課題

- OPEN分岐（特にC=36の pos(53,17)/pos(41,5)、C=72の pos(65,29)、
  窓内neitherを持つ pos(89,17) の残り軌道）に対するパターン方程式の
  主性判定の実装（形式類群・インフラ。長期レーン）。
- z類gapの小さいOPEN分岐（pos(554,109), pos(2957,10), pos(9962,6997),
  pos(121138,35369) はいずれも known=4, bound=27, gap=23、
  neg(377,197), neg(5317,2965) は gap=41）は未知軌道数の上界が小さく、
  個別の軌道構成・主性判定で大域判定が閉じる可能性が高い
  （高速レーンの次の標的）。