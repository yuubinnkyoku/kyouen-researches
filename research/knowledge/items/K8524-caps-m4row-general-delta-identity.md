---
id: K8524
title: "caps m4 階段ギャップ恒等式の全称化 (手証明・全 j≥3): Δ_j = c_{j−1}(k−j+1)D_j − c_j·k(k−j)D_{j−1} = [j(j+3)/2]k^{j−1} + 2j(k^{j−2}+…+k²) + (3j+2)k − (j²−1) (j=2は3k−1)。D_j = c_j k^{j−1} + e_j S_{j−2} が記録された偶奇パターン (c_j=j+2/(j+2)/2, e_j=2/1, c_1=1, e_1=0) を持つ限り、2つのS展開 (k−j+1)S_{j−2} = k^{j−1}+(2−j)(k^{j−2}+…+k)−(j−1)、k(k−j)S_{j−3} = k^{j−1}−(j−1)(k^{j−2}+…+k²)−jk と偶奇定数 c_{j−1}c_j=(j+1)(j+2)/2、c_{j−1}e_j=j+1、c_je_{j−1}=j+2 (4つの偶奇組合せすべて、j=2はe_1=0で除外) からブラケット崩壊 k^{j−2}[(k−j+1)k−k(k−j)]=k^{j−1} を経て厳密に従う (機械echo: j=3..40で多項式として厳密一致・k=2..200で正・偶奇定数検査)。K8519/K8521 が「全 j への一般恒等式は未証明」と記録した限界をクローズ: 族法則の閉形式が成り立つ限り最深行トップ閾値階段 t_{k−j,j} < t_{k−j+1,j−1} は全 j≥3 で (有限枠なしで) 全称"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, closed-form, family-law, staircase, proof]
aliases: [general staircase-gap identity, Delta_j universal identity, parity identities]
relations:
  - type: extends
    target: K8519
    note: "staircase-gap family Δ_j (j=2..8 の機械発見) を全 j≥3 の手証明付き恒等式に昇格"
  - type: extends
    target: K8521
    note: "K8521 の限界「全 j への一般恒等式は未証明」をクローズ (Δ_9 特殊ケースを一般化)"
  - type: related
    target: K8520
    note: "Δ_6 同一性の再検証込み; row k−6 キットの sibling xcheck (P1) が本キットの出所基盤"
  - type: related
    target: K8500
    note: "族法則の j=1 アンカー μ_k=(k−1)^k/k^k"
artifacts:
  - path: research/experiments/caps-m4row-gendelta-fullrev-exitcensus-20270102/scripts/gendelta_fullrev_exitcensus.py
    role: verifier
    note: "G1 ゲート: 恒等式の機械echo (delta_poly_gen(j)==delta_fam_poly(j) を j=3..40、正値性 k=2..200、偶奇定数3種を j ごと、パターン定数と出版済み c/e 表の一致 j=2..10)。P0 blob 固定 + P1 出版 row k−6 キットの sibling xcheck (stdout バイト同一) 込み、55304 チェック PASS・再実行バイト同一"
  - path: research/experiments/caps-m4row-gendelta-fullrev-exitcensus-20270102/output/gendelta_fullrev_exitcensus_report.json
    role: data
    note: "記録された実行 (g1_general_delta: law・identity_j_range [3,40]・delta10_ascending)"
  - path: research/experiments/caps-m4row-gendelta-fullrev-exitcensus-20270102/README.md
    role: certificate
    note: "手証明全文 (ブラケット崩壊 → 偶奇定数 → S展開代入 → 係数収集: k^{j−1}係数 (j+1)(j+2)/2+(j+1)−(j+2)=j(j+3)/2、U係数 2j、k係数 (3j+2)、定数 −(j²−1))、主張分解、not claimed"
---

## 主張の分解

**成分1 (恒等式・手証明・パターン条件下の代数定理として全称).**
D_j(k) = c_j k^{j−1} + e_j S_{j−2}(k) (S_m = k^m+…+k+1) が記録された
偶奇パターン (奇数 j: c_j=j+2, e_j=2 / 偶数 j: c_j=(j+2)/2, e_j=1 /
c_1=1, e_1=0) を持つとき、すべての j≥3 に対し

Δ_j(k) := c_{j−1}(k−j+1)D_j − c_j·k(k−j)D_{j−1}
        = [j(j+3)/2]k^{j−1} + 2j(k^{j−2}+…+k²) + (3j+2)k − (j²−1)

が k についての多項式として厳密に成り立つ (j=2 は 3k−1)。
証明 (README 全文): 族形式に展開すると第1項のブラケットは
k^{j−2}[(k−j+1)k − k(k−j)] = k^{j−1} に崩壊し、残る
(k−j+1)S_{j−2} と k(k−j)S_{j−3} は偶奇定数
c_{j−1}c_j=(j+1)(j+2)/2、c_{j−1}e_j=j+1、c_je_{j−1}=j+2
(4つの偶奇組合せすべてで成立、各々は定義から即値) で
(j+1)倍・(j+2)倍に確定する。2つのS展開
(k−j+1)S_{j−2} = k^{j−1}+(2−j)(k^{j−2}+…+k)−(j−1)、
k(k−j)S_{j−3} = k^{j−1}−(j−1)(k^{j−2}+…+k²)−jk
(ともに (k−1) 倍で検証、j≥3 で成立) を代入して収集すると
k^{j−1} 係数は (j+1)(j+2)/2+(j+1)−(j+2) = j(j+3)/2、
U := k^{j−2}+…+k² の係数は (j+1)(2−j)+(j+2)(j−1) = 2j、
k 係数は (3j+2)、定数は −(j²−1)。∎
正値性は表示から即時 (j≥3, k≥2 で全係数正、j=2 は 3k−1>0)。
機械echo: j=3..40 で厳密一致、k=2..200 で正、偶奇定数を j ごと検査
(Δ_9 = 54k⁸+18(k⁷+…+k²)+29k−80 は出版値と一致、
Δ_10 = 65k⁹+20(k⁸+…+k²)+32k−99)。

**成分2 (帰結・族法則条件下の階段全称).**
族法則の閉形式 t_{k−j,j} = c_j(k−j)(k−1)^{k−1}/(k^{k−j+1}·D_j(k))
が成り立つ行では t_{k−j,j} < t_{k−j+1,j−1} ⟺ Δ_j(k) > 0 であり、
成分1より Δ_j>0 は全 j≥3・k≥2 で手証明済み。よって族法則の
機械検証域 (j≤9 は k≤60、j=10 は 1000z レーンのステーク対象) の
限りで、最深行トップ閾値の階段は有限枠なしで全称。
K8519/K8521 の「一般恒等式は未証明」限界をクローズ。

## 限界 (過大主張なし)

- 恒等式自体は D_j のパターン定義に対する無条件の代数定理だが、
  階段の全称性は族法則閉形式の成立が条件 (j≤9 は k≤60 機械検証、
  j=10 はステーク済み未出版)。c/e パターン自体の証明は未解決で
  j≥11 は予測 (c_11=13, e_11=2)。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。
