---
id: K8532
title: "caps m4 隣接exit gap のシャープ閾値 (手証明・全称): 単一gap の最終可能 k は K(j)−1 = (j(j+1)²−4)/2 が厳密 (全 j≥4: Q_j(k) < 0 for k ≥ K(j) = (j(j+1)²−2)/2 かつ Q_j(K(j)−1) > 0、両側手証明。j=3 は真の例外: Q_3(23) = 2032 > 0 で最終は 26 = K8527 凍結)。二重gap の最終可能 k は 2j−2 が厳密 (全 j≥3: Q2_j(k) < 0 for k ≥ 2j−1 かつ Q2_j(2j−2) > 0、両側手証明)。Q2_j の陽閉形式 (j≥5): Q2_j = −L·k^{j+1} + M·k^j + N·k^{j−1} + (j−1)(j+2)(k^{j−2}+…+k⁴) + j(j+2)k³ − (j+1)k² + j(j+1)k − (j²−1)、L = (j²+3j+4)/2、M = j(j+1)(2j+1)/2 + j²−3、N = (j−1)(−j²+j+4)/2 (j=3,4 は K8527 凍結形、小 j では指数衝突)。作業馬恒等式 (全 j≥3): (k−1)Q_j = −k^{j+1} + ((j−1)L+1)k^j − A·k^{j−1} + (j+2)k³ − (j²+3j+1)k² + (j²+j)k + (1−j²)、A = j(j−1)(j+1)/2、そして (j−1)L = K(j)−1 という一致が F3 の鍵 (k^j 係数ブラケット −k+(j−1)L+1 = −(k−K(j)) が K(j) でちょうど消える)。系 (族公式+no-tie 条件下・全 j≥4): センサス完結境界は K8530 の C(j)−1 (j=7: 494, j=8: 744, j=11: 1962) から単一 gap 222/322/448/603/790 (j=7..11)、二重 gap 12/14/16/18/20 へと約3×/約40×縮小し最終可能値と一致。1000z レーン K8531 の j=7..11 センサス (last-gap-possible 222..790 の独立エコー、多重gap 全て k∈12..18 ⊆ [12, 2j−2]) は F2/F3 の独立検証"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-law, closed-form, gap-finiteness, sharp-threshold]
aliases: [sharp exit-gap thresholds, exact last-gap-possible values, explicit Q2 closed form, workhorse identity]
relations:
  - type: extends
    target: K8530
    note: "Q2 還元を j≥5 で陽閉形式化し、一様閾値 C(j) をシャープ閾値 K(j) (単一・j≥4) と 2j−1 (二重・全 j≥3) に置き換えて両側を手証明。K(j)−1 = 222/322/448/603/790 (j=7..11) は K8530 データ表の last-gap-possible と厳密一致"
  - type: extends
    target: K8527
    note: "j=3..6 の凍結 Q2_j は F1 の j=3,4 インスタンス、last-gap 26/48/88/145 は F3 の j=4..6 インスタンス (j=3 は別扱いの例外)"
  - type: related
    target: K8531
    note: "1000z レーンの j=7..11 適用キット。彼らのセンサスデータ (last-gap 222..790、二重・四重gap 全て k∈12..18) は F2 の予測 (多重gap は k ≤ 2j−2 のみ) と F3 の最終可能値の独立検証。彼らのトリコロミー破れ (j≥8) には本項は触れない (Q2 限界の道具のみ提供)"
  - type: related
    target: K8524
    note: "S 展開とパリティ定数 c_jc_{j−1} = (j+1)(j+2)/2、c_je_{j−1} = j+2 を使用"
artifacts:
  - path: research/experiments/caps-m4row-exitgap-sharp-20270102/scripts/exitgap_sharp.py
    role: verifier
    note: "P0 blob ピン t35 エンジン + G1 (Q2 陽閉形式 j=5..40、作業馬恒等式 j=3..40、K8530 Q/Q2 再エコー、Q2_10 明示、凍結一致) + G2 (Q_j シャープ: [K(j),K(j)+100] 負値・K(j)−1 正値・j=4..12 凍結 last 一致・j=3 例外文書化) + G3 (Q2 シャープ: [2j−1,2j+100] 負値・2j−2 正値・全走査 last = 2j−2・j=3..5 は 4/6/8 (旧走査開始 9 未満の新値)) + G4 tamper 6/6。8004 チェック PASS・再実行バイト同一・外部 tamper 検出"
  - path: research/experiments/caps-m4row-exitgap-sharp-20270102/output/exitgap_sharp_report.json
    role: data
    note: "記録された実行 (g2_q_sharp: K_j/last_gap_possible 表、g3_q2_sharp: last_q2_possible 表、j3_exception)"
  - path: research/experiments/caps-m4row-exitgap-sharp-20270102/README.md
    role: certificate
    note: "作業馬恒等式・F1・F2・F3 の手証明全文 (g(2j−1) の厳密評価、(j−1)L = K(j)−1 の一致、K(j) での ブラケット消滅、K−1 での正値評価、j=3,4 の一行証明、j≥5 の一様評価)、系のセンサス境界表、not claimed"
---

## 主張の分解

**成分1 (作業馬恒等式・手証明・全 j≥3).**
K8530 の Q_j 閉形式を k 倍して自身を引くと
(k−1)Q_j = −k^{j+1} + ((j−1)L+1)k^j − A·k^{j−1} + (j+2)k³ −
(j²+3j+1)k² + (j²+j)k + (1−j²)。単項式の和として全 j≥3 で
成立 (j=3,4 は指数衝突後に凍結形と一致)。機械エコー j=3..40。

**成分2 (Q2 陽閉形式・手証明・j≥5).**
Q2_j = (k−1)Q_j − W、W = k²c_j(k−j)D_{j−1} をパリティ定数と
S 展開で処理すると F1 の表示を得る。抽出は指数衝突がない
j≥5 で有効 (j=3,4 は K8527 凍結形をエコー)。Q2_10 = −67k¹¹+
1252k¹⁰−387k⁹+108(k⁸+…+k⁴)+120k³−11k²+110k−99。

**成分3 (F2 シャープ二重gap閾値・手証明・全 j≥3).**
Q2_j(k) < 0 for k ≥ 2j−1、かつ Q2_j(2j−2) > 0。負値側:
j≥5 は3つの低次正項を k^{j−2} 天井で抑え −Lk³+Mk+X の
単調減少と g(2j−1) = (−8j⁵−8j⁴+8j³+22j²−42j+30)/2 < 0、
j=3,4 は一行評価 (k³(−11k+53) < 0 for k≥5、
k⁴(−16k+103) < 0 for k≥7)。正値側: k^j で割った
β(2j−2) ≥ (j²−j+8)/4 − (j+1)/512 − (j²−1)/32768 > 0。
よって最終 Q2≥0 可能 k は 2j−2 が厳密。j=3..5 の値 4/6/8 は
旧走査開始 9 未満の新データ。

**成分4 (F3 シャープ単一gap閾値・手証明・全 j≥4).**
(j−1)L = K(j)−1 より作業馬恒等式の k^j 係数ブラケット
−k+(j−1)L+1 = −(k−K(j)) は k=K(j) で消える。k=K では
残項 −A·K^{j−1}+(j+2)K³−… が支配され負、k>K では
−k^j ブラケットが (j+2)k³+(j²+j)k を圧倒 (k²(k−j−2) ≥
j⁹/16)、k=K−1 では ブラケット +1 と (K−1)−A = (j+2)(j−1)
> 0 から正。j=4 は直接計算、j=3 は例外 (k³ と k^j の衝突で
議論が崩れ、実際 Q_3(23) = 2032 > 0・最終 26)。
よって最終 Q_j≥0 可能 k は K(j)−1 = (j(j+1)²−4)/2 が厳密。

**成分5 (系と K8531 との接続).**
族公式+no-tie 条件下、単一 gap センサスは k = K(j)−1 まで、
二重 gap センサスは k = 2j−2 までで完結 (j=3: 26 と 4)。
j=7..11: 単一 222/322/448/603/790、二重 12/14/16/18/20。
K8531 (1000z レーン) の実測 (last-gap 222..790、二重・四重
gap 全て k∈12..18) は F2/F3 の内容と整合する独立検証。

## 限界 (過大主張なし)

- 成分1〜4 はパターン定義された D_j についての無条件代数
  定理。成分5 の系は族法則閉形式と no-tie の条件下。
- 機械エコーは有限 (j ≤ 40、k ≤ 5000)。手証明が全称を担う。
- クラス法則自体は K8527 のもの。j≥7 の実際の gap/equal 表
  の中身は 1000z レーン領分 (K8531 が実施済み)。
- トリコロミー破れ (K8531 が発見した j≥8 の diff 3/4 点) に
  対する新道具は提供しない (Q2 限界のみ)。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py
  は PC 到達不能のため未実行。
