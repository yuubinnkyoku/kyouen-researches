---
id: K8539
title: "caps m4 top-threshold family law の j=14 拡張 + 支配窓 j=14 初測定: t_{k−14,14} = 8(k−14)(k−1)^{k−1}/(k^{k−13}·D14(k))、D14(k) = 8k¹³+(k¹²+k¹¹+…+k+1) (c_14=8, e_14=1 の偶数 j パターン・K8536 preregistration のアウトオブサンプル予測を全スロット域 k=15..60 で3基底のエンジン直接検証により確認・最初の適合は k=15)、階段多項式 Δ_14 = 7(k−13)D_14 − 8k(k−14)D_13 = 119k¹³+28(k¹²+…+k²)+44k−195 が staircase-gap family (K8519/K8524) と厳密な多項式として一致 (機械検証・k=15..300 で正・先頭項 119k¹³≥974848>195 で k≥2 全称手証明) → 14行トップ閾値階段 t_{k−14,14}<…<t_{k−1,1}=μ_k が族公式条件下 k≥15 で全称、Δ_15 恒等式は preregistration-consistent (予測 c_15=17, e_15=2 による機械エコー・t15 のエンジン適合自体は未検証)、および行 k−14 のトップ支配 t_14>t_13 の窓が k≥32 で初出現 (反転集合 {15..31}・17要素・2基底符号一致) — シフト則表は 6,9,12,14,17,19,21,23,25,28,30,32 に拡張、ステップ +3,+3,+2,+3,+2,+2,+2,+2,+3,+2,+2 で **ステークの素朴 +2 外挿が的中** (K8536 は 32 か 33 を OPEN として記録)、窓長は 13/15/16/17 で +1/j 則が継続、j=15 は c_15=17, e_15=2・D_15=17k¹⁴+2(k¹³+…+1)・最初の適合 k=16 として preregister (未検証・支配窓 j=15 のオンセットは 34 か 35 が OPEN・素朴 +2 外挿は 34)"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, closed-form, family-law, staircase, dominance-window]
aliases: [family law j=14, Delta_14 staircase identity, dominance window j=14, shift law extension j=14, c_14 e_14 confirmation, fourteen-row staircase, shift step +2 confirmed at j=14]
relations:
  - type: extends
    target: K8536
    note: "族法則 j=13 拡張の手法を j=14 に適用し、同 item が preregister した予測 (c_14=8, e_14=1, D_14, first fit k=15) を全部確認 (UNVERIFIED→CONFIRMED)。次の予測 (j=15) を preregister し直す"
  - type: extends
    target: K8519
    note: "族法則 j=1..8 を j=14 まで拡張。staircase-gap family の Δ_14 一致を追加"
  - type: related
    target: K8524
    note: "一般 Delta identity (全 j≥3) の手証明の j=14 特例が本 item の Δ_14 恒等式。本キットの機械検証は独立エコー (Δ_10..Δ_13 再検証・Δ_15 は preregistration-consistency エコー)"
  - type: related
    target: K8525
    note: "full-reversal window law j=3..10 (出版) の続きとして、支配窓 j=14 (onset 32・反転 {15..31}) はシフト則の +2 継続を記録"
  - type: related
    target: K8522
    note: "支配窓シフト則表 (j=6..10) の j=14 拡張相手 (表は 6,9,12,14,17,19,21,23,25,28,30,32)"
  - type: related
    target: K8538
    note: "j=14 検証は row k−11 キットの G7 ゲートで実施 (同一キット・221333 チェック)"
  - type: related
    target: K8500
    note: "族法則の j=1 アンカー μ_k=(k−1)^k/k^k (行 k−1)"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus11-exit-20270102/scripts/rowkminus11_exit.py
    role: verifier
    note: "fail-closed 検証器の G7 ゲート (family law j=14: k=15..60・3基底・Δ_14 恒等式・k=15..300 正値・Δ_10..Δ_13 再検証・Δ_15 preregistration-consistency エコー) と G3 ゲート (支配窓 j=11..14・2基底)"
  - path: research/experiments/caps-m4row-rowkminus11-exit-20270102/output/rowkminus11_exit_report.json
    role: data
    note: "記録された実行 (g7_family_j14: delta14_ascending=[-195,44,28,...,119]・j15_preregistered、g3_dominance: onsets {11:25, 12:28, 13:30, 14:32})"
  - path: research/experiments/caps-m4row-rowkminus11-exit-20270102/README.md
    role: certificate
    note: "手証明 (Δ_14 正値性: 先頭項 119k¹³≥119·8192=974848>195=j²−1 at k≥2) と機械範囲の明示的区別。未主張: t15 のエンジン適合・支配窓の base-free 手証明・j=15 オンセット (34/35 OPEN)"
---

## 定理連鎖 (family j=14 + 支配窓 j=14)

**F1 (族法則 j=14・確認).** t_{k−14,14} = 8(k−14)(k−1)^{k−1}/
(k^{k−13}·D14(k))、D14(k) = 8k¹³+(k¹²+…+1)。c_14=8 (偶数 j:
j/2+1)、e_14=1 (偶数 j)。K8536 が preregister した予測を全スロット域
k=15..60 で各3基底のエンジン直接比較により確認 (最初の適合 k=15)。
UNVERIFIED → **CONFIRMED**。

**F2 (Δ_14 階段恒等式).** Δ_14(k) = 7(k−13)D_14 − 8k(k−14)D_13 =
119k¹³+28(k¹²+…+k²)+44k−195 が staircase-gap family (K8524)
[j(j+3)/2]k^{j−1}+2j(k^{j−2}+…+k²)+(3j+2)k−(j²−1) と厳密一致
(機械検証)。k=15..300 で正、先頭項 119k¹³≥119·8192=974848>195=j²−1
(k≥2) で全称手証明 → 族公式条件下 14行階段 t_{k−14,14}<…<μ_k が
k≥15 で全称。

**F3 (Δ_15 preregistration).** 次のメンバー j=15: c_15=17 (奇数 j:
j+2)、e_15=2、D_15=17k¹⁴+2(k¹³+…+1)、最初の適合 k=16 (未検証)。
Δ_15 恒等式の族形式は 135k¹⁴+30(k¹³+…+k²)+47k−224。本キットは
Δ_15 の preregistration-consistency エコーのみ (t15 のエンジン適合
は未検証)。

**F4 (支配窓 j=14・初測定).** 行 k−14 のトップ支配 t_14>t_13 は
キット枠 k=12..60 でちょうど k≥32 から成立 (反転集合 {15..31}・
17要素・2基底で符号一致)。シフト則表は 6,9,12,14,17,19,21,23,25,
28,30,**32** (ステップ +3,+3,+2,+3,+2,+2,+2,+2,+3,+2,**+2**):
**ステーク (6b8124d9) の素朴 +2 外挿が的中** (K8536 は 32 か 33 を
OPEN として記録していた)。窓長は 13/15/16/**17** で +1/j 則が継続。
j=15 のオンセットは 34 か 35 が OPEN (素朴 +2 外挿は 34)。
