---
id: K8534
title: "caps m4 top-threshold family law の j=12 拡張 + 支配窓 j=12 初測定: t_{k−12,12} = 7(k−12)(k−1)^{k−1}/(k^{k−11}·D12(k))、D12(k) = 7k¹¹+(k¹⁰+k⁹+…+k+1) (c_12=7, e_12=1 の偶数 j パターン・K8529 preregistration のアウトオブサンプル予測を全スロット域 k=13..60 で3基底のエンジン直接検証により確認・最初の適合は k=13)、階段多項式 Δ_12 = 13(k−11)D_12 − 7k(k−12)D_11 = 90k¹¹+24(k¹⁰+…+k²)+38k−143 が staircase-gap family (K8519/K8524) と厳密な多項式として一致 (機械検証・k=13..300 で正・先頭項 90k¹¹≥184320>143 で k≥2 全称手証明) → 12行トップ閾値階段 t_{k−12,12}<…<t_{k−1,1}=μ_k が族公式条件下 k≥13 で全称、Δ_13 恒等式は preregistration-consistent (予測 c_13=15, e_13=2 による機械エコー・t13 のエンジン適合自体は未検証)、および行 k−12 のトップ支配 t_12>t_11 の窓が k≥28 で初出現 (反転集合 {13..27}・15要素・2基底符号一致・発見フェーズで境界 k=26..29 に7基底追加確認) — シフト則表は 6,9,12,14,17,19,21,23,25,28 に拡張、ステップ +3,+3,+2,+3,+2,+2,+2,+2,+3 で **4連続 +2 ステップが破れる** (シフト則の素朴外挿 (+2) は 27 を予測、実測は 28)、窓長も +1/j 則を破り 11/12/13/15、j=13 は c_13=15, e_13=2・D_13=15k¹²+2(k¹¹+…+1)・最初の適合 k=14 として preregister (未検証)"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, closed-form, family-law, staircase, dominance-window]
aliases: [family law j=12, Delta_12 staircase identity, dominance window j=12, shift law extension j=12, c_12 e_12 confirmation, twelve-row staircase, shift step +3 returns at j=12]
relations:
  - type: extends
    target: K8529
    note: "族法則 j=11 拡張の手法を j=12 に適用し、同 item が preregister した予測 (c_12=7, e_12=1, D_12, first fit k=13) を全部確認 (UNVERIFIED→CONFIRMED)。次の予測 (j=13) を preregister し直す"
  - type: extends
    target: K8519
    note: "族法則 j=1..8 を j=12 まで拡張。staircase-gap family の Δ_12 一致を追加"
  - type: related
    target: K8524
    note: "一般 Delta identity (全 j≥3) の手証明の j=12 特例が本 item の Δ_12 恒等式。本キットの機械検証は独立エコー (Δ_8..Δ_12 再検証・Δ_13 は preregistration-consistency エコー)"
  - type: related
    target: K8525
    note: "full-reversal window law j=3..10 (出版) の続きとして、支配窓 j=12 (onset 28・反転 {13..27}) はシフト則の +3 復帰を記録"
  - type: related
    target: K8522
    note: "支配窓シフト則表 (j=6..10) の j=12 拡張相手 (表は 6,9,12,14,17,19,21,23,25,28)"
  - type: related
    target: K8533
    note: "j=12 検証は row k−9 キットの G7 ゲートで実施 (同一キット・208560 チェック)"
  - type: related
    target: K8500
    note: "族法則の j=1 アンカー μ_k=(k−1)^k/k^k (行 k−1)"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus9-exit-20270102/scripts/rowkminus9_exit.py
    role: verifier
    note: "fail-closed 検証器の G7 ゲート (family law j=12: k=13..60・3基底・Δ_12 恒等式・k=13..300 正値・Δ_8..Δ_11 再検証・Δ_13 preregistration-consistency エコー) と G3 ゲート (支配窓 j=9..12・2基底)"
  - path: research/experiments/caps-m4row-rowkminus9-exit-20270102/output/rowkminus9_exit_report.json
    role: data
    note: "記録された実行 (g7_family_j12: delta12_ascending=[-143,38,24,...,90]・j13_preregistered、g3_dominance: onsets {9:21,10:23,11:25,12:28})"
  - path: research/experiments/caps-m4row-rowkminus9-exit-20270102/README.md
    role: certificate
    note: "Δ_12 正値性の手証明 (先頭項 90k¹¹≥184320>143) と機械範囲の明示的区別。未主張: t13 のエンジン適合・支配窓の base-free 手証明"
---

## 本体 (family law j=12 + 支配窓 j=12)

**F1 (族法則 j=12・CONFIRMED).** t_{k−12,12} =
7(k−12)(k−1)^{k−1}/(k^{k−11}·D12(k))、D12(k) = 7k¹¹+(k¹⁰+…+1)。
K8529 が preregister した予測 (c_12=7, e_12=1・偶数 j パターン・
最初の適合 k=13) を、全スロット域 k=13..60 で各3基底の
エンジン直接比較により確認 (deg_a(row k−12)=12・ncP[12]>0)。
**UNVERIFIED だった予測が確認された**。偶数 j パターン
c_j=j/2+1, e_j=1 (j=4,6,8,10,12 で c=3,4,5,6,7) は j=12 でも
存続。

**F2 (Δ_12 階段恒等式).** Δ_12 = 13(k−11)D_12 − 7k(k−12)D_11 =
90k¹¹+24(k¹⁰+…+k²)+38k−143 が staircase-gap family 形式
(K8524: [j(j+3)/2]k^{j−1}+2j(k^{j−2}+…+k²)+(3j+2)k−(j²−1)、
j=12) と厳密に一致 (機械検証・k=13..300 で正)。手証明:
先頭項 90k¹¹≥90·2048=184320>143=j²−1、中間項非負、38k>0 で
k≥2 全称正。よって族公式条件下、12行トップ閾値階段
t_{k−12,12}<…<t_{k−1,1}=μ_k が k≥13 で全称。
Δ_8..Δ_11 の恒等式も再検証。**Δ_13 は予測 (c_13=15, e_13=2) による
preregistration-consistency エコーのみ** (t13 適合自体は未検証)。

**F3 (支配窓 j=12・初測定).** 行 k−12 のトップ支配 t_12>t_11 は
キット枠 k=10..60 で k≥28 から成立 (反転集合 {13..27}・
2基底 (k+12, canon+30) で符号一致・発見フェーズで境界 k=26..29 を
7基底で追加確認)。シフト則表は 6,9,12,14,17,19,21,23,25,**28**
(ステップ +3,+3,+2,+3,+2,+2,+2,+2,**+3**)。**4連続していた +2 ステップが j=12 で破れて +3 に戻る**。
シフト則の素朴外挿 (+2 継続) は onset 27 を予測していたが、
実測は **28**。反転窓長も
+1/j 則 (11/12/13) を破り **15** に跳ぶ。j=13 の onset 予想は
+2 (30) か +3 (31) か未確定 (preregistration には含めず次レーンの
観測点)。

**F4 (j=13 preregistration・UNVERIFIED).** c_13=15, e_13=2
(奇数 j パターン c_j=j+2, e_j=2)、D_13=15k¹²+2(k¹¹+…+1)、
最初の適合 k=14。Δ_13 恒等式は本キットで機械エコー済み
(preregistration-consistent) だが t13 のエンジン適合は未検証。
