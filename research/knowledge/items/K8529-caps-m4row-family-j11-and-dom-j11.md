---
id: K8529
title: "caps m4 top-threshold family law の j=11 拡張 + 支配窓 j=11 初測定: t_{k−11,11} = 13(k−11)(k−1)^{k−1}/(k^{k−10}·D11(k))、D11(k) = 13k¹⁰+2(k⁹+k⁸+…+k+1) (c_11=13, e_11=2 の奇数 j パターン・K8523 preregistration のアウトオブサンプル予測を全スロット域 k=12..60 で3基底のエンジン直接検証により確認・最初の適合は k=12)、階段多項式 Δ_11 = 6(k−10)D_11 − 13k(k−11)D_10 = 77k¹⁰+22(k⁹+…+k²)+35k−120 が staircase-gap family (K8519/K8524) と厳密な多項式として一致 (機械検証・k=12..300 で正・先頭項 77k¹⁰≥78848>120 で k≥2 全称手証明) → 11行トップ閾値階段 t_{k−11,11}<…<t_{k−1,1}=μ_k が族公式条件下 k≥12 で全称、および行 k−11 のトップ支配 t_11>t_10 の窓が k≥25 で初出現 (反転集合 {12..24}・2基底符号一致・シフト則表は 6,9,12,14,17,19,21,23,25 に拡張、ステップ +3,+3,+2,+3,+2,+2,+2,+2、K8523 予想「onset 25 か 26」のうち 25 が確定)、j=12 は c_12=7, e_12=1・D_12=7k¹¹+(k¹⁰+…+1)・最初の適合 k=13 として preregister (未検証)"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, closed-form, family-law, staircase, dominance-window]
aliases: [family law j=11, Delta_11 staircase identity, dominance window j=11, shift law extension j=11, c_11 e_11 confirmation, eleven-row staircase]
relations:
  - type: extends
    target: K8519
    note: "族法則 j=1..8 を j=11 まで拡張 (K8523 が予測した c_11=13, e_11=2 の確認) し、staircase-gap family の Δ_11 一致を追加"
  - type: extends
    target: K8523
    note: "j=10 拡張の手法を j=11 に適用し、同 item が preregister した予測 (c_11=13, e_11=2, D_11, first fit k=12, Δ_11 family 形式) を全部確認。次の予測 (j=12) を preregister し直す"
  - type: related
    target: K8520
    note: "支配窓シフト則表 (j=6..9) の j=11 拡張相手。Δ_7..Δ_10 同一性を本キットで再検証"
  - type: related
    target: K8528
    note: "j=11 検証は row k−8 キットの G7 ゲートで実施 (同一キット・206406 チェック)"
  - type: related
    target: K8500
    note: "族法則の j=1 アンカー μ_k=(k−1)^k/k^k (行 k−1)"
  - type: related
    target: K8524
    note: "一般 Delta identity (全 j≥3) の手証明の j=11 特例が本 item の Δ_11 恒等式。本キットの機械検証は独立エコー"
  - type: related
    target: K8525
    note: "full-reversal window law j=3..10 (出版) の続きとして、支配窓 j=11 (onset 25・反転 {12..24}) がシフト則の延長 (+2) を満たすことを確認"
  - type: related
    target: K8527
    note: "exit class law (0945z レーン、閉形式が既知の行に適用) は j=11 閉形式の検証により行 k−11/k−10 間にも適用可能になる (未実施・次ラウンド候補)。K番号は同レーンの K8527 出版 (10:49Z) を受けて本 item は K8528→K8529 に振り直し"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus8-exit-20270102/scripts/rowkminus8_exit.py
    role: verifier
    note: "G7 ゲート: j=11 で famP[k−11] の次数11・サポート検査と t11_fam を k=12..60 の3基底でエンジン直接比較、Δ_11 の係数凍結 [-120,35,22,22,22,22,22,22,22,22,77] と staircase-gap family 形式との多項式一致 (Δ_7/8/9/10 同一性も再検証)、k=12..300 の正値性。G3 ゲート: 支配窓 j=11 (反転 {12..24}・onset 25) を k=9..60 で2基底測定。P0 出所 blob 固定・X1 ブリッジ込み、206406 チェック PASS・再実行バイト同一 (3回・fresh-cold 含む)"
  - path: research/experiments/caps-m4row-rowkminus8-exit-20270102/output/rowkminus8_exit_report.json
    role: data
    note: "記録された実行 (g7_family_j11: law・delta11_ascending・j12_preregistered、g3_dominance: onsets 19/21/23/25)"
  - path: research/experiments/caps-m4row-rowkminus8-exit-20270102/README.md
    role: certificate
    note: "Δ_11 正値性の手証明 (先頭項 77k¹⁰≥78848>120)、主張分解 (j=11 有限検証 / 階段は族公式条件下全称 / 支配窓は2基底機械測定 / j=12 は予測)"
---

## 主張の分解

**成分1 (j=11 family law・有限検証・computed).**
t_{k−11,11} = 13(k−11)(k−1)^{k−1}/(k^{k−10}·D11(k))、
D11(k) = 13k¹⁰+2(k⁹+k⁸+…+k+1)。K8523 が preregister した予測
(c_11=13, e_11=2、奇数 j パターン) を、エンジンの famP/famS
(行 k−11 の a について次数11・サポート {0..11}) に対して
全スロット域 k=12..60 で直接検証 (k≥12 は常に3基底、
最初の適合 k=12)。有限範囲の完了計算であり k>60 への
外挿は主張しない。

**成分2 (Δ_11 階段同一性・j=11 で厳密).**
Δ_11(k) = c_10(k−10)D_11 − c_11·k(k−11)D_10 = 6(k−10)D_11 −
13k(k−11)D_10 (t_{k−11,11}<t_{k−10,10} ⟺ Δ_11>0)。昇冪係数
[-120, 35, 22, 22, 22, 22, 22, 22, 22, 22, 77] は
staircase-gap family Δ_j = [j(j+3)/2]k^{j−1} + 2j(k^{j−2}+…+k²) +
(3j+2)k − (j²−1) の j=11 (77k¹⁰+22(k⁹+…+k²)+35k−120) と
厳密一致 (機械検証・K8524 一般恒等式の j=11 特例の独立
エコー)。k=12..300 で正。族正値性手証明 (K8519 成分5) は
j=11 も含む: 先頭項 77k¹⁰ ≥ 77·1024 = 78848 > 120 = j²−1
(k≥2)、中間項 ≥0、35k>0。よって族公式が成り立つ限り
11行トップ閾値階段 t_{k−11,11}<…<t_{k−1,1}=μ_k は k≥12 で
全称 (公式自体の検証は k≤60)。

**成分3 (支配窓 j=11・初測定・2基底機械測定).**
行 k−11 のトップ支配 t_11>t_10 はキット枠 k=9..60 で
反転集合 {12,…,24} (k=25 から成立・2基底で符号一致)。
K8505 (j=3: 6)・K8507 (j=4: 9)・K8518 (j=5: 12)・K8520
(j=6: 14, j=7: 17, j=8: 19, j=9: 21)・K8522 (j=10: 23) と
合わせシフト則表は 6, 9, 12, 14, 17, 19, 21, 23, 25
(ステップ +3,+3,+2,+3,+2,+2,+2,+2)。K8523 の予想
「onset は 25 か 26」のうち 25 が確定。base-free 手証明は
未解決 (全 j で未解決のまま)。

## 予測 (未検証・次ラウンド候補)

- j=12: c_12=7, e_12=1 (偶数パターン)、D_12 = 7k¹¹+(k¹⁰+…+1)、
  最初の適合 k=13、行 k−12 (次数12)。Δ_12 = 13(k−11)D_12 −
  7k(k−12)D_11、family 形式 90k¹¹+24(k¹⁰+…+k²)+38k−143。
- 支配窓 j=12 の onset は 26 か 27 か 28 か (ステップ列の
  続きは未確定)。
- 鎖オンセット3連スパイク (j=8: k=19,20,21) と等差治癒
  (+77・+29・+19/+18) の一般則・j=7 (+47) との関係。
- +1 例外ブロックの行間構造: j=7 の散発 {10,11,15} に対する
  j=8 の連続 {11..15} — j=9 以降で散発に戻るか連続か。

## 限界 (過大主張なし)

- j=11 の公式は k=12..60 の有限検証 (computed)。k>60 や
  j≥12 への外挿は主張しない。
- 支配窓 j=11 は2基底符号一致のみの機械測定 (手証明なし)。
- Δ_11 の族一致は本キットでは単一 j の機械検証だが、
  K8524 が全 j≥3 の一般恒等式を手証明済み (本 item の
  恒等式はその j=11 特例)。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。
