---
id: K8527
title: "caps m4 隣接exit クラス法則 + gap 有限性 (j=3..6・族公式条件下で k≥9 に全称): N_{j−1}*−N_j* = ⌊δ_j⌋+1−[{A_{j−1}}>{δ_j}] (δ_j = A_{j−1}−A_j、A_j = log R_j/L、R_j = c_j(k−j)(k−1)^{k−1}/(k^{k−j}D_j(k))、R_{j−1}/R_j = 1+Δ_j/(k c_j(k−j)D_{j−1}) は厳密有理恒等式)。no-tie (K8521) により N_j* = ⌈A_j⌉ なので隣接exitの三値クラスは (δ_j, {A_{j−1}}) のみで決定 (手証明・証明自体は閉形式のある任意の j に一般)。gap (差2) は δ_j≥1 を強制し、これは厳密多項式条件 Q_j(k) = (k−1)Δ_j − c_j·k(k−j)D_{j−1}(k) ≥ 0 (Q_3=−k³+27k²−4k+8、Q_4=−k⁴+48k³+24k²−5k+15、Q_5=−k⁵+88k⁴+28k³+35k²−6k+24、Q_6=−k⁶+145k⁵+40k⁴+40k³+48k²−7k+35) と同値。手証明: Q_3<0 (k≥27)、Q_4<0 (k≥49)、Q_5<0 (k≥89)、Q_6<0 (k≥164) → gap 表は k≥9 で完全 (最後の gap 可能 k = 26/48/88/145、それ以降永不)。二重gap (差≥3) は δ_j≥2 を強制し Q2_j = (k−1)²Δ_j−(2k−1)k c_j(k−j)D_{j−1} ≥ 0 と同値、手証明で Q2_3<0 (k≥5)、Q2_4<0 (k≥7)、Q2_5<0 (k≥9)、Q2_6<0 (k≥11)、唯一の候補 (j=6, k∈{9,10}) は {A_5}>{δ_6} (margin 0.066/0.898) で除外 → 三値性は全 k≥9 で厳密 (hand-complete)。equal 表を k=200 まで拡張記録: j=3 {52,58,97,123,129,138,160,198}、j=4 {102,111,139,159,169,176,186}、j=5 {158}、j=6 {} (equal は δ<1 で有限完結しない・データ)"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, closed-form, staircase, no-tie]
aliases: [exit class law, gap finiteness Q_j, no double gaps Q2_j, complete gap tables]
relations:
  - type: extends
    target: K8526
    note: "隣接exit三値センサス (k=9..60 の有限記録) を閉形式導出に昇格し、gap 表を全 k≥9 で完全化"
  - type: related
    target: K8524
    note: "Δ_j>0 (一般恒等式) が δ_j>0 の根拠。R_{j−1}/R_j = 1+Δ_j/(k c_j(k−j)D_{j−1}) は Δ_j の定義から厳密"
  - type: related
    target: K8521
    note: "族法則閉形式と一般 no-tie 補題が本項目の前提条件 (A_j∉ℤ ⟹ N_j*=⌈A_j⌉)"
  - type: related
    target: K8522
    note: "クラス法則の証明は閉形式のある任意の j にそのまま働く。j=7,8 への適用 (D_7/D_8 閉形式 + Q_7/Q_8) は 1000z レーンの row k−7/k−8 領分で未実施"
  - type: related
    target: K8508
    note: "equal k=52,58 は [N5*,N4*) セグメントの row k−4 dip と同一起点 (空セグメント)"
artifacts:
  - path: research/experiments/caps-m4row-exitclass-law-20270102/scripts/exitclass_law.py
    role: verifier
    note: "P0 blob ピン t35 エンジン + P1 閉形式のエンジン再アンカー (k=9..60・次数 j・サポート・基底 k+12 で t 一致) + G1 有理恒等式 + G2 クラス法則エコー (k=9..200・margin≥1e-6) + G3 Q_j 凍結・閾値・最終 gap 可能 k + G4 完全表・Q2_j・(6,9)/(6,10) 除外 + G5 tamper 6/6。196315 チェック PASS・再実行バイト同一・外部 tamper 検出"
  - path: research/experiments/caps-m4row-exitclass-law-20270102/output/exitclass_law_report.json
    role: data
    note: "記録された実行 (g2_class_law: near_boundary_cases=1、g3_gap_finiteness: last_gap_possible、g4_complete_tables: census)"
  - path: research/experiments/caps-m4row-exitclass-law-20270102/README.md
    role: certificate
    note: "クラス法則・Q_j 閾値・Q2_j 閾値・三値辞書の手証明全文、equal 表拡張、主張分解、not claimed"
---

## 主張の分解

**成分1 (クラス法則・手証明・族公式条件下で全称).**
A_{j−1} = m+f (0<f<1)、δ_j = d+θ (0≤θ<1) と書くと
A_j = (m−d)+(f−θ) で、no-tie より f≠θ、よって
⌈A_j⌉ = m−d+1−[f>θ]、⌈A_{j−1}⌉ = m+1 なので
N_{j−1}*−N_j* = d+1−[f>θ]。三値辞書:
one-step ⟺ (d=1, f>θ) or (d=0, f<θ)、
equal ⟺ d=0, f>θ、gap ⟺ (d=1, f<θ) or (d=2, f>θ)。
証明は j≤6 を一切使わず、閉形式と no-tie と A_j>0 (機械エコー)
の下で任意の j に成立。機械エコー: j=3..6, k=9..200 で
整数センサスと完全一致・margin≥1e-6 (境界近傍 100x 以内は 1件)。

**成分2 (gap 有限性・手証明の閾値 + 機械の最終可能 k).**
gap ⟹ δ_j≥1 ⟺ Q_j(k)≥0 (厳密)。手証明:
Q_3 = −k²(k−27)−4k+8 < 0 (k≥27)、
Q_4 ≤ −k³+39k² < 0 (k≥49)、
Q_5 ≤ −k⁴+87k³ < 0 (k≥89)、
Q_6 ≤ k⁴(163−19k) < 0 (k≥164)。
機械: 最終 gap 可能 k = 26/48/88/145 (走査 9..20000、
最終可能と閾値の間も明示検査)。よって K8526 の gap 表は
k≥9 で完全: j=3 {9,14,18,23}、j=4 {10,17}、
j=5 {9,10,11,13,16,24,28,33,52,58}、
j=6 {9,10,11,12,14,15,25,31,35,44,51}。以後永不。

**成分3 (二重gap 不存在・手証明で全 k≥9 を完全化).**
差≥3 ⟹ δ_j≥2 ⟺ Q2_j(k)≥0 (厳密)。手証明:
Q2_3 < 0 (k≥5)、Q2_4 < 0 (k≥7)、Q2_5 < 0 (k≥9)、
Q2_6 < 0 (k≥11)。機械走査 (9..20000) で Q2≥0 は
(j=6, k∈{9,10}) のみで、両点とも {A_5}>{δ_6}
(margin 0.066/0.898) により差はちょうど 2 (通常 gap)。
よって三値性は全 k≥9, j=3..6 で厳密 (hand-complete)。

**成分4 (equal 表拡張・データ).**
equal ⟺ δ_j<1 かつ f>θ で、δ_j→0 (k→∞) のため有限完結
しない (gap のみ有限完結)。閉形式センサスで k=9..200 を
記録: j=3 {52,58,97,123,129,138,160,198}、
j=4 {102,111,139,159,169,176,186}、j=5 {158}、j=6 {}。
k>60 部分は閉形式モデル拡張 (エンジン検証は k≤60)。

## 限界 (過大主張なし)

- 全ての exit 側主張は族法則閉形式 (機械検証 k≤60) と
  一般 no-tie 補題 (c_j≤j+2 条件付き・K8521) の条件下。
  閉形式自体の k>60・j≥10 への外挿は主張しない
  (j=10 は 1000z レーンが K8523 で検証済み、j=11 は同レーン
  のステーク 2 対象)。
- クラス法則の機械エコーは j=3..6・k=9..200。j=7,8 への
  適用は方法として可能だが本キットでは実施せず (1000z レーン
  の row k−7/k−8 領分)。
- equal 表は k=200 までのデータ (有限完結しないので全称表に
  できない)。A_j>0 は機械エコー域 (k≤200) に依存。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py
  は PC 到達不能のため未実行。
