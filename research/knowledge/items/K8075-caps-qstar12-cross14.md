---
id: K8075
title: CAPS q*_12 決定 (K8062 定理W* の j=12 拡張、q*_12 = 110625) + cross(14) = 102433 (K8073/K8074 の j=14 拡張) — w=3 below-Φ(3) 勝者マップが q ≤ 110624 で完全決定、閾値行 12 エントリ、num/cross 両族の分母共有 (Q^num_j = Q^cross_{j+2}) を確認
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8062
  note: 定理W* を j=12 に拡張。閾値行は 10/28/73/179/421/967/2186/4878/10770/23574/51227/110625 (K8074 が j=11 を追加済み)。同一パイプラインの再現・回帰 (Z1/Z2 で j=1..11、j=2,3 は出版 P と完全一致) + j=12 新規証明 (Sturm 単一根 ∈ (110623,110624)・マグニチュード・engine bigint 閾値確認)
- type: extends
  target: K8074
  note: q*_11/cross(13) を一段延長 (q*_12/cross(14))。cross 表は j=14 まで (20/57/147/357/839/1930/4366/9746/21526/47131/102433)。block 12 勝者マップを追加し w=3 below-Φ(3) 勝者マップを q ≤ 110624 に拡大
- type: extends
  target: K8073
  note: cross(j) 定理を j=14 に拡張 (同じ4ステップ証明)。Z7 で jk=4..13 の表回帰
- type: extends
  target: K8071
  note: blocks 0-1 を含む組立で w=3 勝者マップが完成 (blocks 0-1 + 3-12)
- type: connects
  target: K8069
  note: block 12 の勝者マップ系は BT = M + a_min ケースマップ + 定理A (ブロック所属) + 定理B (L vs B(2,2)) の定理組立
- type: related
  target: K8059
  note: rank = 3 + #{j: q ≥ q*_j} の階段公式が j=12 まで延長 (q ≤ 110624 で rank ≤ 15)
artifacts:
- path: research/experiments/caps-qstar12-cross14-20261229/README.md
  role: proof
  note: 定理A・B・系・構造観察 (分母共有) の証明骨格、ゲート一覧、スコープ明記 (j≥13 閾値・一般 j 閉形式・2^{j−1} オフセットの理由・w≥4・d=1/d=0・11×11 は主張しない)
- path: research/experiments/caps-qstar12-cross14-20261229/scripts/verify_qstar12_cross14.py
  role: verifier
  note: Z1-Z10 fail-closed 機械検証 (num 恒等式 144 点・K8062 出版 P 一致・Sturm・マグニチュード exact・engine 閾値 bigint・Δ_14 恒等式 33 点・cross 行整合・分母共有)
- path: research/experiments/caps-qstar12-cross14-20261229/output/qstar12_cross14_verification.json
  role: evidence
  note: ゲート報告 (all_pass: true)
- path: research/experiments/caps-qstar12-cross14-20261229/MANIFEST.sha256
  role: manifest
scope:
  claimed: w=3。(A) rung (14,1) > Φ(3) ⟺ q ≥ 110625。(B) Δ_14(3,t) ≤ −2 (t ∈ [14, 102432))・≥ 2 (t ≥ 102432)、cross(14) = 102433。(系) block 12 (q ∈ [51227, 110625)) で B(2,2) が [51227, 102433)、ラダー B(14,1) が [102433, 110625)。w=3 below-Φ(3) 勝者マップは q ≤ 110624 で完全決定。(観察) Q^num_j = Q^cross_{j+2} (j=1..12、機械確認)
  not_claimed: j ≥ 13 の閾値 (q*_13 未計算)、一般 j の P_j/Q_j 閉形式 (分母共有は j=1..12 の確認まで)、交差オフセット 2^{j−1} の理由、w ≥ 4、d=1/d=0 ティア、11×11 (verdicts 不消費)
evidence: Z1-Z10 ALL GATES PASS (num 恒等式 144 点 vs engine・j=2,3 が K8062 出版 P と完全一致・P_12 単一根 ∈ (110623,110624) Sturm・マグニチュード exact・engine 閾値 t=110623/110624 bigint 直接確認・Δ_14 恒等式 33 点・P_14 単一根 ∈ (102431,102432)・A(102432)/Q_14(102432) ≥ 13 exact・cross 行 jk=4..14 整合・分母共有 j=2..12)。検証器: caps-qstar12-cross14-20261229
---

# K8075: q*_12 = 110625 (定理W* j=12 拡張) と cross(14) = 102433

## 定理A (K8062 定理W* の j=12 拡張)

rung (14,1) = プロファイル (t−14, t−1, t) が Φ(3) を超えるのは
q ≥ q*_12 = 110625 のとき、かつそのときに限る (t*_12 = 110624)。

```
j    : 1   2   3    4    5    6     7     8     9      10     11     12
q*_j : 10  28  73   179  421  967   2186  4878  10770  23574  51227  110625
```

num_12 = S(rung(14,1)) − 2Φ(3) = C(2t−2,t−2)·P_12(t)/Q_12(t) − 17。
P_12 = t⁸ − 110648t⁷ + 2721006t⁶ − 27161252t⁵ + 141295749t⁴ −
408157172t³ + 640918604t² − 485888688t + 121080960 (モニック、deg 8)。
P_12 は [14, ∞) に実根ちょうど 1 本 (Sturm)、それは (110623, 110624) 内。
t ≤ 110623 で整数点 P_12 ≤ −1 ⟹ num_12 < 0。t ≥ 110624 で P_12 ≥ 1 かつ
C(2t−2,t−2)/Q_12 単調増加 (N_12 根なし正)・基点値 ≥ 19·Q_12(110624)
⟹ num_12 ≥ 19 − 17 = 2 > 0。engine が t=110623 (下)・t=110624 (上) を
bigint (~6.6万桁) で直接確認 (Z5)。

## 定理B (cross(j) の j=14 拡張)

```
Δ_14(3,t) ≤ −2  (t ∈ [14, 102432))、Δ_14(3,t) ≥ 2  (t ≥ 102432)
tc(14) = 102432、cross(14) = 102433 = q*_12 − 2^13
```

Δ_14 = A·P_14/Q_14 − 11、A = C(2t−2,t−2)、
P_14 = t⁸ − 102456t⁷ + 2524398t⁶ − 25266852t⁵ + 131956869t⁴ −
383448564t³ + 607876172t² − 468591408t + 121080960。
K8073/K8074 と同一の4ステップ証明。マグニチュード
A(102432)/Q_14(102432) ≥ 13 (exact、分子 bit長 204728)。
cross 表 (j=4..14):
20/57/147/357/839/1930/4366/9746/21526/47131/**102433**。

## 系 (w=3 勝者マップ、block 12)

ブロック 12 (q ∈ [51227, 110625)、ラダー側 B(14,1)):
B(2,2) が [51227, 102433)、ラダー B(14,1) が [102433, 110625) を制覇。
定理組立 (K8069 BT=M + ケースマップ + 定理A + 定理B)。
K8071 (blocks 0-1)・K8073 (blocks 3-10)・K8074 (block 11) と合わせ、
**w=3 below-Φ(3) 勝者マップは q ≤ 110624 で完全決定**。

## 構造観察 (機械検証済み、主張は j=1..12 の確認まで)

**num 族と cross 族は分母を共有**: Q^num_j = Q^cross_{j+2}
(Z10 で j=2..12 を宣言表で確認、jk=3 (j=1) も導出で確認:
Q = 2(t−1)、P^cross_3 = t²−5t+6)。両族の分母は同じ落下階差分母
ff(2t−2, jk−2) 由来で、分子だけが異なる。この共有は一般 j での
P_j 閉形式探索の足がかり (未着手)。

## 検証 (Z1-Z10、fail-closed、ALL GATES PASS)

- Z1: num_j 恒等式 vs engine、j=1..12・144 点・0 bad
- Z2: P/Q 表と sympy 導出の一致。j=2,3 は K8062 出版 P₂/P₃ と完全一致
- Z3: Sturm (P_12 単一根 ∈ (110623,110624)、Q_12・N_12 根なし正)
- Z4: マグニチュード (j=1..12、exact)
- Z5: engine 閾値 (t=110623/110624、~6.6万桁 bigint、j=10,11 回帰)
- Z6: Δ_14 恒等式 vs engine (33 点、決定点含む)
- Z7: cross 表 jk=4..14 導出一致 + jk=14 Sturm + tc(14) のブロック内位置
- Z8: A(102432)/Q_14(102432) ≥ 13 (exact)
- Z9: engine 符号 (境界+決定点) + cross 行 jk=4..14 整合
- Z10: 分母共有 Q^num_j = Q^cross_{j+2}、j=2..12
