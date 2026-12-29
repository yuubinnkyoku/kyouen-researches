---
id: K8077
title: CAPS q*_13 決定 (K8062 定理W* の j=13 拡張、q*_13 = 237607) + cross(15) = 221223 (K8073-K8075 の j=15 拡張) — w=3 below-Φ(3) 勝者マップが q ≤ 237606 で完全決定、閾値行 13 エントリ、K8076 定理Q の初適用 (Q 側 Sturm 検査が構造的事実化)
kind: proposition
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8062
  note: 定理W* を j=13 に拡張。閾値行は 13 エントリ (10/28/73/179/421/967/2186/4878/10770/23574/51227/110625/237607)。同一パイプラインの再現・回帰 (U3/U4 で j=11,12、出版 P 表と完全一致) + j=13 新規証明 (Sturm 単一根 ∈ (237605,237606)・マグニチュード・engine bigint 閾値確認)
- type: extends
  target: K8075
  note: q*_12/cross(14) を一段延長 (q*_13/cross(15))。cross 表は j=15 まで (20/57/147/357/839/1930/4366/9746/21526/47131/102433/221223)。block 13 勝者マップを追加し w=3 below-Φ(3) 勝者マップを q ≤ 237606 に拡大
- type: extends
  target: K8073
  note: cross(j) 定理を j=15 に拡張 (同じ4ステップ証明、ただし Q 側 Sturm は K8076 定理Q で構造化)。U6 で cross 行 jk=4..15 整合
- type: depends_on
  target: K8076
  note: 定理Q (分母閉形式・根の包含) の jk=15 適用で Q_13 = Q_15 = 閉形式・[15,∞) で根なし正が構造的事実。U1/U5/U10 で適用確認。以降の延長キットでも Q 側 Sturm は不要
- type: extends
  target: K8071
  note: blocks 0-1 を含む組立で w=3 勝者マップが完成 (blocks 0-1 + 3-13)
- type: related
  target: K8069
  note: block 13 の勝者マップ系は BT = M + a_min ケースマップ + 定理A (ブロック所属) + 定理B (L vs B(2,2)) の定理組立
- type: related
  target: K8059
  note: rank = 3 + #{j: q ≥ q*_j} の階段公式が j=13 まで延長 (q ≤ 237606 で rank ≤ 16)
artifacts:
- path: research/experiments/caps-qstar13-cross15-20261229/README.md
  role: proof
  note: 定理A・B・系・K8076 定理Q 適用の説明、ゲート一覧、スコープ明記 (j≥14 閾値・cross 全 jk 証明・2^{j−1} オフセットの理由・P_jk 閉形式・w≥4・d=1/d=0・11×11 は主張しない)
- path: research/experiments/caps-qstar13-cross15-20261229/scripts/verify_qstar13_cross15.py
  role: verifier
  note: U1-U10 fail-closed 機械検証 (num 恒等式 14 点・宣言表一致・Sturm・マグニチュード exact・engine 閾値 bigint・Δ_15 恒等式 32 点・cross 行整合・定理Q 適用)
- path: research/experiments/caps-qstar13-cross15-20261229/output/qstar13_cross15_verification.json
  role: evidence
  note: ゲート報告 (all_pass: true)
- path: research/experiments/caps-qstar13-cross15-20261229/MANIFEST.sha256
  role: manifest
scope:
  claimed: w=3。(A) rung (15,1) > Φ(3) ⟺ q ≥ 237607 (t*_13 = 237606)。(B) Δ_15(3,t) ≤ −2 (t ∈ [15, 221222))・≥ 2 (t ≥ 221222)、cross(15) = 221223 = q*_13 − 2^14。(系) block 13 (q ∈ [110625, 237607)) で B(2,2) が [110625, 221223)、ラダー B(15,1) が [221223, 237607)。w=3 below-Φ(3) 勝者マップは q ≤ 237606 で完全決定。cross(jk) = q*_{jk−2} − 2^{jk−1} は jk=5..15 で確認 (全 jk は未証明)
  not_claimed: j ≥ 14 の閾値 (q*_14 未計算)、cross(jk) オフセット公式の全 jk 証明、2^{j−1} オフセットの理由、分子 P_jk の閉形式、w ≥ 4、d=1/d=0 ティア、11×11 (verdicts 不消費)
evidence: U1-U10 ALL GATES PASS (num_13 恒等式 14 点 vs engine・宣言 P/Q 表と sympy 導出の一致・Q_13 = Q_15 = K8076 閉形式・P_13 単一根 ∈ (237605,237606) Sturm・N_13 根なし正・マグニチュード exact (j=11,12,13)・engine 閾値 t=237605/237606 bigint 直接確認・Δ_15 恒等式 32 点 (決定点 110624/221221/221222/237605/237606 含む)・P_15 単一根 ∈ (221221,221222)・A(221222)/Q_15(221222) ≥ 14 exact・cross 行 jk=4..15 整合・block 13 境界)。検証器: caps-qstar13-cross15-20261229
---

# K8077: q*_13 = 237607 (定理W* j=13 拡張) と cross(15) = 221223

## 定理A (K8062 定理W* の j=13 拡張)

rung (15,1) = プロファイル (t−15, t−1, t) が Φ(3) を超えるのは
q ≥ q*_13 = 237607 のとき、かつそのときに限る (t*_13 = 237606)。

```
j    : 1   2   3    4    5    6     7     8     9      10     11     12      13
q*_j : 10  28  73   179  421  967   2186  4878  10770  23574  51227  110625  237607
```

num_13 = S(rung(15,1)) − 2Φ(3) = C(2t−2,t−2)·P_13(t)/Q_13(t) − 18。
P_13 = t⁸ − 237630t⁷ + 5842450t⁶ − 58299312t⁵ + 303140029t⁴ −
875221650t³ + 1373843280t² − 1041790368t + 259459200 (モニック、deg 8)。
P_13 は [15, ∞) に実根ちょうど 1 本 (Sturm)、それは (237605, 237606) 内。
t ≤ 237605 で P_13 ≤ −1 ⟹ num_13 < 0。t ≥ 237606 で P_13 ≥ 1 かつ
C(2t−2,t−2)/Q_13 単調増加 (N_13 根なし正)・基点値 ≥ 20·Q_13(237606)
⟹ num_13 ≥ 20 − 18 = 2 > 0。engine が t=237605 (下)・t=237606 (上) を
bigint で直接確認 (U4)。

## 定理B (cross(j) の j=15 拡張)

```
Δ_15(3,t) ≤ −2  (t ∈ [15, 221222))、Δ_15(3,t) ≥ 2  (t ≥ 221222)
tc(15) = 221222、cross(15) = 221223 = q*_13 − 2^14
```

Δ_15 = A·P_15/Q_15 − 12、A = C(2t−2,t−2)、
P_15 = t⁸ − 221246t⁷ + 5449234t⁶ − 54510512t⁵ + 284462269t⁴ −
825804434t³ + 1307758416t² − 1007195808t + 259459200。
K8073-K8075 と同一の4ステップ証明。マグニチュード
A(221222)/Q_15(221222) ≥ 14 (exact、分子 bit長 442302)。
cross 表 (j=4..15):
20/57/147/357/839/1930/4366/9746/21526/47131/102433/**221223**。
cross(15) = q*_13 − 2^14 で、オフセットパターン
cross(jk) = q*_{jk−2} − 2^{jk−1} が jk=15 でも成立 (確認は
jk=5..15、全 jk 証明は未解決)。

## K8076 定理Q の初適用

本キットから Q 側の Sturm 検査 (「Q 根なし正」) は独立ゲートから
除外した。K8076 定理Q (全 jk ≥ 3 で証明済み) により
Q_13 = Q_15 = 2^7(t−1)(2t−3)(2t−5)(2t−7)(2t−9)(2t−11)(2t−13)
(LC 8192 = 2^13) で、根は {1} ∪ {1.5, 2.5, 3.5, 4.5, 5.5, 6.5} に
含まれ [15, ∞) で根なし・正が構造的事実。U1/U5 で Q = 閉形式を確認、
U10 で分母共有 (Q^num_13 = Q^cross_15) を確認。以降の延長
(q*_14, cross(16), …) でも Q 側検査は不要。

## 系 (w=3 勝者マップ、block 13)

ブロック 13 (q ∈ [110625, 237607)、ラダー側 B(15,1)):
B(2,2) が [110625, 221223)、ラダー B(15,1) が [221223, 237607) を制覇。
定理組立 (K8069 BT=M + ケースマップ + 定理A + 定理B)。
K8071 (blocks 0-1)・K8073 (blocks 3-10)・K8074 (block 11)・
K8075 (block 12) と合わせ、**w=3 below-Φ(3) 勝者マップは
q ≤ 237606 で完全決定**。

## 検証 (U1-U10、fail-closed、ALL GATES PASS)

- U1: num_13 恒等式 vs engine (14 点) + 宣言表 + Q_13 = 閉形式
- U2: Sturm (P_13 単一根 ∈ (237605,237606)、N_13 根なし正、Q 正値)
- U3: マグニチュード (j=11,12,13、exact、j=11,12 は出版 P 表回帰)
- U4: engine 閾値 (t=237605/237606 bigint、j=11,12 回帰)
- U5: Δ_15 恒等式 vs engine (32 点、決定点含む) + Q_15 = 閉形式
- U6: Sturm jk=15 一式 + tc(15) の block 13 内位置 + cross 行整合
- U7: A(221222)/Q_15(221222) ≥ 14 (exact)
- U8: engine 符号 (境界+決定点) + cross 行・閾値行整合
- U9: 勝者マップ block 13 境界
- U10: K8076 定理Q の jk=15 適用 (分母共有)
