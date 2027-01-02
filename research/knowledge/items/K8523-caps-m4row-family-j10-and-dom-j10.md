---
id: K8523
title: "caps m4 top-threshold family law の j=10 拡張 + 支配窓 j=10 初測定: t_{k−10,10} = 6(k−10)(k−1)^{k−1}/(k^{k−9}·D10(k))、D10(k) = 6k⁹+(k⁸+…+k+1) (c_10=6, e_10=1 の偶数 j パターン・K8521 preregistration のアウトオブサンプル予測を全スロット域 k=11..60 で3基底のエンジン直接検証により確認・最初の適合は k=11)、階段多項式 Δ_10 = 11(k−9)D_10 − 6k(k−10)D_9 = 65k⁹+20(k⁸+…+k²)+32k−99 が staircase-gap family (K8519) と厳密な多項式として一致 (機械検証・k=11..300 で正・先頭項 65k⁹≥33280>99 で k≥2 全称手証明) → 10行トップ閾値階段 t_{k−10,10}<…<t_{k−1,1}=μ_k が族公式条件下 k≥11 で全称、および行 k−10 のトップ支配 t_10>t_9 の窓が k≥23 で初出現 (反転集合 {11..22}・2基底符号一致・シフト則表は 6,9,12,14,17,19,21,23 に拡張、ステップ +3,+3,+2,+3,+2,+2,+2)、j=11 は c_11=13, e_11=2・D_11=13k¹⁰+2(k⁹+…+1)・最初の適合 k=12 として preregister (未検証)"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, closed-form, family-law, staircase, dominance-window]
aliases: [family law j=10, Delta_10 staircase identity, dominance window j=10, shift law extension j=10, c_10 e_10 confirmation]
relations:
  - type: extends
    target: K8519
    note: "族法則 j=1..8 を j=10 まで拡張 (K8521 が予測した c_10=6, e_10=1 の確認) し、staircase-gap family の Δ_10 一致を追加"
  - type: extends
    target: K8521
    note: "j=9 拡張の手法を j=10 に適用し、同 item が preregister した予測を確認。次の予測 (j=11) を preregister し直す"
  - type: related
    target: K8520
    note: "支配窓シフト則表 (j=6..9) の j=10 拡張相手。Δ_7..Δ_9 同一性を本キットで再検証"
  - type: related
    target: K8522
    note: "j=10 検証は row k−7 キットの G7 ゲートで実施 (同一キット・203837 チェック)"
  - type: related
    target: K8500
    note: "族法則の j=1 アンカー μ_k=(k−1)^k/k^k (行 k−1)"
  - type: related
    target: K8524
    note: "一般 Delta identity (全 j≥3) の手証明が 0945z レーン (3b0f9372) で出版された。本 item の Δ_10 恒等式はその j=10 特例であり、本キットの機械検証は独立エコーとなる"
  - type: related
    target: K8525
    note: "full-reversal window law j=3..10 (出版)。本 item 成分3 の支配窓 j=10 (onset 23・反転 {11..22}) と整合 (0945z レーンが開示した concordant 値 c_10=6, e_10=1, w_10=23, 反転 {11..22}, first fit k=11, Δ_10=65k⁹+20(k⁸+…+k²)+32k−99 は本キットの測定と全部一致)"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus7-exit-20270102/scripts/rowkminus7_exit.py
    role: verifier
    note: "G7 ゲート: j=10 で famP[k−10] の次数10・サポート検査と t10_fam を k=11..60 の3基底でエンジン直接比較、Δ_10 の係数凍結 [-99,32,20,20,20,20,20,20,20,65] と staircase-gap family 形式との多項式一致 (Δ_7/8/9 同一性も再検証)、k=11..300 の正値性。G3 ゲート: 支配窓 j=10 (反転 {11..22}・onset 23) を k=9..60 で2基底測定。P0 出所 blob 固定・X1 ブリッジ込み、203837 チェック PASS・再実行バイト同一"
  - path: research/experiments/caps-m4row-rowkminus7-exit-20270102/output/rowkminus7_exit_report.json
    role: data
    note: "記録された実行 (g7_family_j10: law・delta10_ascending・j11_preregistered、g3_dominance: onsets 17/19/21/23)"
  - path: research/experiments/caps-m4row-rowkminus7-exit-20270102/README.md
    role: certificate
    note: "Δ_10 正値性の手証明 (先頭項 65k⁹≥33280>99)、主張分解 (j=10 有限検証 / 階段は族公式条件下全称 / 支配窓は2基底機械測定 / j=11 は予測)"
---

## 主張の分解

**成分1 (j=10 family law・有限検証・computed).**
t_{k−10,10} = 6(k−10)(k−1)^{k−1}/(k^{k−9}·D10(k))、
D10(k) = 6k⁹+(k⁸+k⁷+…+k+1)。K8521 が preregister した予測
(c_10=6, e_10=1、偶数 j パターン) を、エンジンの famP/famS
(行 k−10 の a について次数10・サポート {0..10}) に対して
全スロット域 k=11..60 で直接検証 (k≥11 は常に3基底、
最初の適合 k=11)。有限範囲の完了計算であり k>60 への
外挿は主張しない。

**成分2 (Δ_10 階段同一性・j=10 で厳密).**
Δ_10(k) = c_9(k−9)D_10 − c_10·k(k−10)D_9 = 11(k−9)D_10 −
6k(k−10)D_9 (t_{k−10,10}<t_{k−9,9} ⟺ Δ_10>0)。昇冪係数
[-99, 32, 20, 20, 20, 20, 20, 20, 20, 65] は staircase-gap
family Δ_j = [j(j+3)/2]k^{j−1} + 2j(k^{j−2}+…+k²) + (3j+2)k −
(j²−1) の j=10 (65k⁹+20(k⁸+…+k²)+32k−99) と厳密一致
(機械検証)。k=11..300 で正。族正値性手証明 (K8519 成分5) は
j=10 も含む: 先頭項 65k⁹ ≥ 65·512 = 33280 > 99 = j²−1
(k≥2)、中間項 ≥0、32k>0。よって族公式が成り立つ限り
10行トップ閾値階段 t_{k−10,10}<…<t_{k−1,1}=μ_k は k≥11 で
全称 (公式自体の検証は k≤60)。

**成分3 (支配窓 j=10・初測定・2基底機械測定).**
行 k−10 のトップ支配 t_10>t_9 はキット枠 k=9..60 で
反転集合 {11,..,22} (k=23 から成立・2基底で符号一致)。
K8505 (j=3: 6)・K8507 (j=4: 9)・K8518 (j=5: 12)・K8520
(j=6: 14, j=7: 17, j=8: 19, j=9: 21) と合わせシフト則表は
6, 9, 12, 14, 17, 19, 21, 23 (ステップ +3,+3,+2,+3,+2,+2,+2)。
base-free 手証明は未解決 (全 j で未解決のまま)。

## 予測 (未検証・次ラウンド候補)

- j=11: c_11=13, e_11=2 (奇数パターン)、D_11 = 13k¹⁰+2(k⁹+…+1)、
  最初の適合 k=12、行 k−11 (次数11)。Δ_11 = 6(k−10)D_11 −
  13k(k−11)D_10、family 形式 77k¹⁰+22(k⁹+…+k²)+35k−120。
- 支配窓 j=11 の onset は 25 か 26 か (ステップ列
  +3,+3,+2,+3,+2,+2,+2 の続きは未確定)。
- k=17 スパイクの等差治癒 (+47/段) の導出、および
  B0inc_j スパイク位置 (j=6: k=14, j=7: k=17 = 鎖オンセット)
  の一般則。

## 限界 (過大主張なし)

- j=10 の公式は k=11..60 の有限検証 (computed)。k>60 や j≥11
  への外挿は主張しない。
- 支配窓 j=10 は2基底符号一致のみの機械測定 (手証明なし)。
  K8525 (0945z レーン) は full-band 反転窓 j=3..10 を全記録基底
  k+2..200 で確定しており、j=10 {11..22} は本測定と一致。
- Δ_10 の族一致は本キットでは単一 j の機械検証だが、
  K8524 が全 j≥3 の一般恒等式を手証明済み (本 item の
  恒等式はその j=10 特例)。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。
