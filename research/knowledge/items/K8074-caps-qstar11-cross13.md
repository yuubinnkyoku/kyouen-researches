---
id: K8074
title: CAPS q*_11 決定 (K8062 定理W* の j=11 拡張、q*_11 = 51227) + cross(13) = 47131 (K8073 の j=13 拡張) — w=3 below-Φ(3) 勝者マップが q ≤ 51226 で完全決定、閾値行は 11 エントリに
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8062
  note: 定理W* を j=11 に拡張 (彼らの明示的未主張「j ≥ 11 の閾値」の最初の段)。同一パイプライン (num_j = C(2t−2,t−2)·P_j/Q_j − (5+j)・Sturm 単一根・N_j 単調性・マグニチュード) を再現・回帰し j=11 を新規証明。本キットの j=2,3 の P 行が彼らの出版済み P₂・P₃ と係数まで完全一致することを独立再導出で確認 (Y2)。閾値行は 10/28/73/179/421/967/2186/4878/10770/23574/51227 に
- type: extends
  target: K8073
  note: cross(j) 定理を j=13 に拡張 (cross(13) = q*_11 − 2^12 = 47131、tc(13) = 47130)。同じ4ステップ証明 (有理正規化・Sturm 単一根・整数係数符号・マグニチュード+単調性)。blocks 3-10 に block 11 を加え w=3 below-Φ(3) 勝者マップを q ≤ 51226 に拡大
- type: extends
  target: K8071
  note: blocks 0-1 と D4-3 (j=4) を含む組立で w=3 勝者マップが完成 (blocks 0-1 + 3-11)
- type: connects
  target: K8069
  note: block 11 の勝者マップ系は BT = M + a_min ケースマップ + 定理A (ブロック所属) + 定理B (L vs B(2,2)) の定理組立 (t ~ 47000 では全列挙不可能なため)
- type: related
  target: K8059
  note: rank = 3 + #{j: q ≥ q*_j} の階段公式が j=11 まで延長 (q ≤ 51226 で rank ≤ 14)
artifacts:
- path: research/experiments/caps-qstar11-cross13-20261229/README.md
  role: proof
  note: 定理A・B・系の証明骨格、ゲート一覧、スコープ明記 (j≥12 閾値・一般 j 閉形式・2^{j−1} オフセットの理由・w≥4・d=1/d=0・11×11 は主張しない)
- path: research/experiments/caps-qstar11-cross13-20261229/scripts/verify_qstar11_cross13.py
  role: verifier
  note: Y1-Y9 fail-closed 機械検証 (num_j 恒等式 132 点・K8062 出版 P との一致・Sturm・マグニチュード exact・engine 閾値 bigint・Δ_13 恒等式 34 点・cross 行整合)
- path: research/experiments/caps-qstar11-cross13-20261229/output/qstar11_cross13_verification.json
  role: evidence
  note: ゲート報告 (all_pass: true、P_13/Q_13 係数表を含む)
- path: research/experiments/caps-qstar11-cross13-20261229/MANIFEST.sha256
  role: manifest
scope:
  claimed: w=3。(A) rung (13,1) > Φ(3) ⟺ q ≥ 51227。(B) Δ_13(3,t) ≤ −2 (t ∈ [13, 47130))・≥ 2 (t ≥ 47130)、cross(13) = 47131。(系) block 11 (q ∈ [23574, 51227)) で B(2,2) が [23574, 47131)、ラダー B(13,1) が [47131, 51227) を制覇。w=3 below-Φ(3) 勝者マップは q ≤ 51226 で完全決定
  not_claimed: j ≥ 12 の閾値 (q*_12 未計算)、一般 j の P_j/Q_j 閉形式、交差オフセット 2^{j−1} の理由 (観察: P_j(t*)/P_j'(t*) ≈ (2/3)·2^{j−1}、j=5..12)、w ≥ 4、d=1/d=0 ティア、11×11 (verdicts 不消費)
evidence: Y1-Y9 ALL GATES PASS (num 恒等式 132 点 vs engine・j=2,3 が K8062 出版 P と完全一致・P_11 単一根 ∈ (51225,51226) Sturm・マグニチュード exact・engine 閾値 t=51225/51226 bigint 直接確認・Δ_13 恒等式 34 点・P_13 単一根 ∈ (47129,47130)・A(47130)/Q_13(47130) ≥ 12 exact・cross 行 jk=4..13 整合)。検証器: caps-qstar11-cross13-20261229
---

# K8074: q*_11 = 51227 (定理W* j=11 拡張) と cross(13) = 47131

## 定理A (K8062 定理W* の j=11 拡張)

rung (13,1) = プロファイル (t−13, t−1, t) が Φ(3) を超えるのは
q ≥ q*_11 = 51227 のとき、かつそのときに限る (t*_11 = 51226)。

```
j    : 1   2   3    4    5    6     7     8     9      10     11
q*_j : 10  28  73   179  421  967   2186  4878  10770  23574  51227
```

K8062 が「j ≥ 11 の閾値 (q*_11 未計算)」として明示的に残した最初の段。
彼らのパイプラインをそのまま適用:
num_11 = S(rung(13,1)) − 2Φ(3) = C(2t−2,t−2)·P_11(t)/Q_11(t) − 16、
P_11 = t⁷ − 51244t⁶ + 927456t⁵ − 6558870t⁴ + 22878719t³ − 40623326t²
+ 33345984t − 8648640 (モニック、deg 7 = ⌊11/2⌋+2)。
P_11 は [13, ∞) に実根ちょうど 1 本 (Sturm)、それは (51225, 51226) 内。
t ≤ 51225 では整数点で P_11 ≤ −1 ⟹ num_11 < 0。t ≥ 51226 では
P_11 ≥ 1 かつ C(2t−2,t−2)/Q_11 単調増加 (N_11 根なし正) で基点値
≥ 17·Q_11(51226) ⟹ num_11 ≥ 1 > 0。engine が t=51225 (下)・t=51226 (上)
を bigint で直接確認 (Y5)。

## 定理B (K8073 cross(j) の j=13 拡張)

```
Δ_13(3,t) ≤ −2  (t ∈ [13, 47130))、Δ_13(3,t) ≥ 2  (t ≥ 47130)
tc(13) = 47130、cross(13) = 47131 = q*_11 − 2^12
```

Δ_13 = A·P_13/Q_13 − 10、A = C(2t−2,t−2)、
P_13 = t⁷ − 47148t⁶ + 855776t⁵ − 6077590t⁴ + 21337599t³ − 38286302t²
+ 32015424t − 8648640。K8073 と同一の4ステップ証明。
cross 表 (j=4..13): 20/57/147/357/839/1930/4366/9746/21526/**47131**。

## 系 (w=3 勝者マップ、block 11)

ブロック 11 (q ∈ [23574, 51227)、ラダー側 B(13,1)):
B(2,2) が [23574, 47131)、ラダー B(13,1) が [47131, 51227) を制覇。
定理組立 (K8069 BT=M + ケースマップ + 定理A + 定理B) による
(t ~ 47000 では全列挙不可能)。K8071 (blocks 0-1)・K8073 (blocks 3-10)
と合わせ、**w=3 below-Φ(3) 勝者マップは q ≤ 51226 で完全決定**。

## 観察 (主張しない)

- 交差オフセット 2^{j−1} の局所線形化: P_j(t*_{j−2})/P_j'(t*_{j−2}) ≈
  (2/3)·2^{j−1} (j=5..12 で 0.65-0.70·2^{j−1})。線形化距離より実際の根は
  1.5倍遠方 (P_j の凸性のため 2^{j−1} ちょうどになる理由は未解明)。
- 閾値比 q*_{j+1}/q*_j は 2.80 → 2.61 → … → 2.19 → 2.174 (j=11) と
  単調減少が継続 (K8062 の観察の延長、極限値は未主張)。

## 検証 (Y1-Y9、fail-closed、ALL GATES PASS)

- Y1: num_j 恒等式 vs engine、j=1..11・132 点・0 bad
- Y2: P/Q 表と sympy 導出の一致。j=2,3 は K8062 出版 P₂/P₃ と完全一致
- Y3: Sturm (P_11 単一根 ∈ (51225,51226)、Q_11・N_11 根なし正)
- Y4: マグニチュード (j=1..10 回帰 + j=11、exact)
- Y5: engine 閾値 (t=51225/51226、~3万桁 bigint、j=9,10 回帰)
- Y6: Δ_13 恒等式 vs engine (34 点、決定点含む)
- Y7: cross 表 jk=4..13 導出一致 + jk=13 Sturm + tc(13) のブロック内位置
- Y8: A(47130)/Q_13(47130) ≥ 12 (exact、分子 bit長 94146)
- Y9: engine 符号 (境界+決定点) + cross 行 jk=4..13 整合
