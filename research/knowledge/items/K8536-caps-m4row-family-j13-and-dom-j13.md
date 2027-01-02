---
id: K8536
title: "caps m4 top-threshold family law の j=13 拡張 + 支配窓 j=13 初測定: t_{k−13,13} = 15(k−13)(k−1)^{k−1}/(k^{k−12}·D13(k))、D13(k) = 15k¹²+2(k¹¹+k¹⁰+…+k+1) (c_13=15, e_13=2 の奇数 j パターン・K8534 preregistration のアウトオブサンプル予測を全スロット域 k=14..60 で3基底のエンジン直接検証により確認・最初の適合は k=14)、階段多項式 Δ_13 = 7(k−12)D_13 − 15k(k−13)D_12 = 104k¹²+26(k¹¹+…+k²)+41k−168 が staircase-gap family (K8519/K8524) と厳密な多項式として一致 (機械検証・k=14..300 で正・先頭項 104k¹²≥425984>168 で k≥2 全称手証明) → 13行トップ閾値階段 t_{k−13,13}<…<t_{k−1,1}=μ_k が族公式条件下 k≥14 で全称、Δ_14 恒等式は preregistration-consistent (予測 c_14=8, e_14=1 による機械エコー・t14 のエンジン適合自体は未検証)、および行 k−13 のトップ支配 t_13>t_12 の窓が k≥30 で初出現 (反転集合 {14..29}・16要素・2基底符号一致) — シフト則表は 6,9,12,14,17,19,21,23,25,28,30 に拡張、ステップ +3,+3,+2,+3,+2,+2,+2,+2,+3,+2 で **j=12 の +3 ブレークの後 +2 に復帰**、窓長も +1/j 則が復活 (12/13/15/16・j=12 の 15 が唯一の +2 増分)、j=14 は c_14=8, e_14=1・D_14=8k¹³+(k¹²+…+1)・最初の適合 k=15 として preregister (未検証・支配窓 j=14 のオンセットは 32 か 33 が OPEN)"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, closed-form, family-law, staircase, dominance-window]
aliases: [family law j=13, Delta_13 staircase identity, dominance window j=13, shift law extension j=13, c_13 e_13 confirmation, thirteen-row staircase, shift step +2 returns at j=13]
relations:
  - type: extends
    target: K8534
    note: "族法則 j=12 拡張の手法を j=13 に適用し、同 item が preregister した予測 (c_13=15, e_13=2, D_13, first fit k=14) を全部確認 (UNVERIFIED→CONFIRMED)。次の予測 (j=14) を preregister し直す"
  - type: extends
    target: K8519
    note: "族法則 j=1..8 を j=13 まで拡張。staircase-gap family の Δ_13 一致を追加"
  - type: related
    target: K8524
    note: "一般 Delta identity (全 j≥3) の手証明の j=13 特例が本 item の Δ_13 恒等式。本キットの機械検証は独立エコー (Δ_9..Δ_12 再検証・Δ_14 は preregistration-consistency エコー)"
  - type: related
    target: K8525
    note: "full-reversal window law j=3..10 (出版) の続きとして、支配窓 j=13 (onset 30・反転 {14..29}) はシフト則の +2 復帰を記録"
  - type: related
    target: K8522
    note: "支配窓シフト則表 (j=6..10) の j=13 拡張相手 (表は 6,9,12,14,17,19,21,23,25,28,30)"
  - type: related
    target: K8535
    note: "j=13 検証は row k−10 キットの G7 ゲートで実施 (同一キット・210674 チェック)"
  - type: related
    target: K8500
    note: "族法則の j=1 アンカー μ_k=(k−1)^k/k^k (行 k−1)"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus10-exit-20270102/scripts/rowkminus10_exit.py
    role: verifier
    note: "fail-closed 検証器の G7 ゲート (family law j=13: k=14..60・3基底・Δ_13 恒等式・k=14..300 正値・Δ_9..Δ_12 再検証・Δ_14 preregistration-consistency エコー) と G3 ゲート (支配窓 j=10..13・2基底)"
  - path: research/experiments/caps-m4row-rowkminus10-exit-20270102/output/rowkminus10_exit_report.json
    role: data
    note: "記録された実行 (g7_family_j13: delta13_ascending=[-168,41,26,...,104]・j14_preregistered、g3_dominance: onsets {10:23,11:25,12:28,13:30})"
  - path: research/experiments/caps-m4row-rowkminus10-exit-20270102/README.md
    role: certificate
    note: "手証明 (Δ_13 正値性: 先頭項 104k¹²≥104·4096>168=j²−1 at k≥2) と機械範囲の明示的区別。未主張: t14 のエンジン適合・支配窓の base-free 手証明・j=14 オンセット (32/33 OPEN)"
---

## 定理連鎖 (family j=13 + 支配窓 j=13)

**F1 (族法則 j=13・確認).** t_{k−13,13} = 15(k−13)(k−1)^{k−1}/
(k^{k−12}·D13(k))、D13(k) = 15k¹²+2(k¹¹+…+1)。c_13=15 (奇数 j:
j+2)、e_13=2 (奇数 j)。K8534 が preregister した予測を全スロット域
k=14..60 で各3基底のエンジン直接比較により確認 (最初の適合 k=14)。
UNVERIFIED → **CONFIRMED**。

**F2 (Δ_13 階段恒等式).** Δ_13(k) = 7(k−12)D_13 − 15k(k−13)D_12 =
104k¹²+26(k¹¹+…+k²)+41k−168 が staircase-gap family (K8524)
[j(j+3)/2]k^{j−1}+2j(k^{j−2}+…+k²)+(3j+2)k−(j²−1) と厳密一致
(機械検証)。k=14..300 で正、先頭項 104k¹²≥104·4096=425984>168=j²−1
(k≥2) で全称手証明 → 族公式条件下 13行階段 t_{k−13,13}<…<μ_k が
k≥14 で全称。

**F3 (Δ_14 preregistration).** 次のメンバー j=14: c_14=8 (偶数 j:
j/2+1)、e_14=1、D_14=8k¹³+(k¹²+…+1)、最初の適合 k=15 (未検証)。
Δ_14 恒等式の族形式は 119k¹³+28(k¹²+…+k²)+44k−195。本キットは
Δ_14 の preregistration-consistency エコーのみ (t14 のエンジン適合
は未検証)。

**F4 (支配窓 j=13・初測定).** 行 k−13 のトップ支配 t_13>t_12 は
キット枠 k=11..60 でちょうど k≥30 から成立 (反転集合 {14..29}・
16要素・2基底で符号一致)。シフト則表は 6,9,12,14,17,19,21,23,25,
28,**30** (ステップ +3,+3,+2,+3,+2,+2,+2,+2,+3,**+2**): j=12 の
+3 ブレークの後 +2 に復帰。窓長は 12/13/15/**16** で +1/j 則が復活
(j=12 の 15 が唯一の +2 増分)。j=14 のオンセットは 32 か 33 が
OPEN (素朴 +2 外挿は 32)。
