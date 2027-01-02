---
id: K8528
title: "caps m4 一般 exit-gap 多項式 Q_j の閉形式と全 j 有限完結閾値 (手証明・j≥3 全称・D_j に対する無条件代数): Q_j(k) = (k−1)Δ_j − c_j·k(k−j)D_{j−1} = (k−1)c_{j−1}(k−j+1)D_j − c_j·k²(k−j)D_{j−1} は (k−1)(k−j+1)−k(k−j) = j−1 の崩壊と K8524 の2つの S 展開・パリティ定数から −k^j + [j(j−1)(j+1)/2]k^{j−1} + (j−1)(j+2)(k^{j−1}+…+k³) + j(j+2)k² − (j+1)k + (j²−1) に閉じる (j=3..6 は K8527 凍結形と厳密一致、Q_10 = −k^10+603k^9+108(k^8+…+k^3)+120k^2−11k+99)。全 j 一様負値閾値 Q_j(k) < 0 for k ≥ C(j) = (3j³−7j+10)/2 (中間項を k^{j−1} 天井で抑える一行評価、Q_j ≤ k^{j−1}[C(j)−k]−(j+1)k)。二重gap多項式の厳密還元 Q2_j = (k−1)Q_j − k²·c_j(k−j)D_{j−1} ((k−1)+k = 2k−1、次数 j+1・首係数 −(j²+3j+4)/2)、よって Q2_j < 0 for k ≥ C(j) も従属。系 (族公式 + no-tie 条件下・全 j≥3): 隣接exit gap 表は有限完結 — gap・二重gap は k < C(j) でのみ可能、センサスを k = C(j)−1 まで走らせれば全 k で完結 (j=7: 494、j=8: 744 が 1000z レーンの現行領分への完結境界)。データ: 最終 gap 可能 k = 26, 48, 88, 145, 222, 322, 448, 603, 790, 1012 (j=3..12)、最終 Q2≥0 可能 k = None(3..5), 10, 12, 14, 16, 18, 20, 22 (j=6..12)"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, closed-form, staircase, gap-finiteness]
aliases: [general exit-gap polynomial, universal gap completion bound C(j), Q2 reduction]
relations:
  - type: extends
    target: K8524
    note: "一般 Δ_j 恒等式の S 展開とパリティ定数をそのまま使用し、gap 側多項式 Q_j を全 j で閉形式化"
  - type: extends
    target: K8527
    note: "j=3..6 特定の Q_j/Q2_j・閾値を全 j≥3 に一般化 (j=3..6 インスタンスは K8527 凍結形と一致)。クラス法則 (gap ⟹ δ≥1 ⟺ Q_j≥0) の一般 j 版は K8527 の手証明がそのまま一般"
  - type: related
    target: K8521
    note: "系の no-tie 前提 (族公式条件下全称)"
  - type: related
    target: K8522
    note: "j=7 への応用: gap 表のセンサス完結境界 494 (last gap-possible 222 はその内部)。exit 法則・閉形式自体は 1000z レーンの領分"
  - type: related
    target: K8523
    note: "j=8 への応用: センサス完結境界 744 (last gap-possible 322)"
artifacts:
  - path: research/experiments/caps-m4row-exitgap-general-20270102/scripts/exitgap_general.py
    role: verifier
    note: "P0 blob ピン t35 エンジン + G1 一般 Q_j 恒等式 (定義==崩壊形==族形、j=3..40、パターン定数、K8527 凍結一致、Q_10 明示) + G2 C(j) 整数性・負値エコー・最終 gap 可能データ (j=3..12) + G3 Q2 還元・首係数・負値エコー・データ + G4 tamper 6/6。6105 チェック PASS・再実行バイト同一・外部 tamper 検出"
  - path: research/experiments/caps-m4row-exitgap-general-20270102/output/exitgap_general_report.json
    role: data
    note: "記録された実行 (g2_threshold: table C_j/last_gap_possible、g3_q2_reduction: last_q2_possible)"
  - path: research/experiments/caps-m4row-exitgap-general-20270102/README.md
    role: certificate
    note: "F1・F2・F3 の手証明全文 (崩壊、S 展開の (k−1)/k 倍、天井評価、Q2 還元)、系の条件性、主張分解、not claimed"
---

## 主張の分解

**成分1 (一般 Q_j 閉形式・手証明・j≥3 全称・無条件).**
Q_j の定義に Δ_j を代入すると c_j·k(k−j)D_{j−1}[(k−1)+1] =
c_j·k²(k−j)D_{j−1} と崩壊し、族形式 D_j = c_jk^{j−1}+e_jS_{j−2}
代入で c_{j−1}c_j 部分は (k−1)(k−j+1)−k(k−j) = j−1 より
[(j+1)(j+2)/2](j−1)k^{j−1} のみ残る。S 部分は K8524 の2展開を
(k−1) 倍・k 倍した (k−1)(k−j+1)S_{j−2} = k^j−(j−1)k^{j−1}−k+(j−1)、
k²(k−j)S_{j−3} = k^j−(j−1)(k^{j−1}+…+k^3)−jk² で処理し、
パリティ定数 c_{j−1}e_j = j+1、c_je_{j−1} = j+2 で組み立てると
表示を得る。機械エコー: j=3..40 で定義==崩壊形==族形。

**成分2 (一様負値閾値・手証明・j≥3 全称).**
中間和 (j−3 項)・j(j+2)k²・j²−1 を各々 k^{j−1} 天井で抑えると
Q_j ≤ k^{j−1}[C(j)−k]−(j+1)k、C(j) = (3j³−7j+10)/2 (整数)。
k ≥ C(j) で < 0。エコー: j=3..40・[C(j), C(j)+100]。

**成分3 (Q2 還元・手証明).**
(k−1)Q_j = (k−1)²Δ_j−(k−1)c_jk(k−j)D_{j−1} と (k−1)+k = 2k−1
から Q2_j = (k−1)Q_j−k²c_j(k−j)D_{j−1} (厳密)。首係数
−(j²+3j+4)/2、次数 j+1。系として Q2_j < 0 for k ≥ C(j)。

**成分4 (系・族公式+no-tie 条件下・全 j≥3).**
K8527 クラス法則 (gap ⟹ δ_j≥1 ⟺ Q_j≥0、二重gap ⟹ Q2_j≥0) は
証明が一般 j に働くので、F2/F3 と合わせ「gap 表は k < C(j) でのみ
発生可能・センサス k = C(j)−1 で全 k に対して完結」が全 j≥3 で
従う。j=7: 494、j=8: 744 が現行 1000z レーン領分への完結境界。

**成分5 (データ).**
最終 gap 可能 k (走査 9..5000): 26, 48, 88, 145 (j=3..6・K8527
一致), 222, 322, 448, 603, 790, 1012 (j=7..12)。最終 Q2≥0 可能
k: なし (j=3..5), 10, 12, 14, 16, 18, 20, 22 (j=6..12)。
いずれも C(j) より遥か下 (データ・閉形式予測は未主張)。

## 限界 (過大主張なし)

- F1〜F3 はパターン定義された D_j についての無条件代数定理。
  系 (成分4) は族法則閉形式と no-tie (c_j≤j+2) の条件下。
- クラス法則自体の機械エコーは K8527 の j=3..6・k=9..200。
  j≥7 での実際の gap センサス・exit 法則は 1000z レーンの
  領分 (本項目は完結境界という代数的道具のみ提供)。
- 最終 gap 可能 k の閉形式予測 (例: j=7 の 222) はデータで
  主張しない。11×11 は UNKNOWN のまま、verdicts 不消費。
  check.py/build.py は PC 到達不能のため未実行。
