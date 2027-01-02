---
id: K8521
title: "caps m4 top-threshold family law の j=9 拡張 + 一般 no-tie 補題: t_{k−9,9} = 11(k−9)(k−1)^{k−1}/(k^{k−8}·D9(k))、D9(k) = 11k⁸+2(k⁷+…+k+1) (c_9=11, e_9=2 の奇数 j パターン予測を全スロット域 k=10..60 で3基底のエンジン直接検証により確認・最初の適合は k=10)、階段多項式 Δ_9 = 5(k−7)D_9 − 11k(k−9)D_8 = 54k⁸+18(k⁷+…+k²)+29k−80 が staircase-gap family (K8519) と厳密な多項式として一致 (機械検証・k=10..200 で正・族正値性手証明は j=9 を既に含む) → 9行トップ閾値階段 t_{k−9,9}<…<t_{k−1,1}=μ_k が k≥10 で族公式条件下全称、および一般 no-tie 補題 (手証明・族公式条件下で全称): 1≤j≤k−1, k≥3, N≥1, c_j≤j+2 なら tie 方程式 k^{N+k−j}·D_j(k) = c_j(k−j)(k−1)^{N+k−1} に整数解なし (Euclid: k^{N+k−j}|c_j(k−j) ⟹ k^{N+k−j}≤(j+2)(k−j)≤(k+2)²/4<k²≤k^{N+k−j} で矛盾) — D4' (j=4, K8507)・D4'' (j=5, K8518)・D4''' (j=6, K8520) を一括一般化し、族法則が成り立つ全行の exit 比較が記録域全体で tie-free であることを確定。j=10 は c_10=6, e_10=1 の予測のみで未検証"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, closed-form, family-law, staircase, no-tie]
aliases: [family law j=9, Delta_9 staircase identity, general no-tie lemma, c_9 e_9 confirmation]
relations:
  - type: extends
    target: K8519
    note: "族法則 j=1..8 を j=9 まで拡張 (c_9=11, e_9=2 予測のアウトオブサンプル確認) し、staircase-gap family の Δ_9 一致と一般 no-tie 補題を追加"
  - type: related
    target: K8507
    note: "一般 no-tie 補題が D4' (j=4) を一般化 (割り込み引数の c_j(k−j)≤(j+2)(k−j)<k² への統一)"
  - type: related
    target: K8518
    note: "一般 no-tie 補題が D4'' (j=5) を一般化"
  - type: related
    target: K8520
    note: "一般 no-tie 補題が D4''' (j=6) を一般化。j=9 検証は row k−6 キットの G7 ゲートで実施"
  - type: related
    target: K8500
    note: "族法則の j=1 アンカー μ_k=(k−1)^k/k^k (行 k−1)"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus6-exit-20270102/scripts/rowkminus6_exit.py
    role: verifier
    note: "G7 ゲート: j=9 で famP[k−9] の次数9・サポート検査と t9_fam を k=10..60 の3基底でエンジン直接比較、Δ_9 の係数凍結 [-80,29,18,18,18,18,18,18,54] と staircase-gap family 形式との多項式一致、k=10..200 の正値性、Δ_6 同一性の再検証。P0 出所 blob 固定・X1 ブリッジ込み、186978 チェック PASS・再実行バイト同一"
  - path: research/experiments/caps-m4row-rowkminus6-exit-20270102/output/rowkminus6_exit_report.json
    role: data
    note: "記録された実行 (g7_family_j9: law・delta9_ascending)"
  - path: research/experiments/caps-m4row-rowkminus6-exit-20270102/README.md
    role: certificate
    note: "一般 no-tie 補題の手証明全文 (Euclid + (j+2)(k−j) の実数最大値 (k+2)²/4<k² (k≥3))、Δ_9 正値性の手証明、主張分解 (j=9 有限検証 / no-tie は族公式条件下全称 / j=10 は予測)"
---

## 主張の分解

**成分1 (j=9 family law・有限検証・computed).**
t_{k−9,9} = 11(k−9)(k−1)^{k−1}/(k^{k−8}·D9(k))、
D9(k) = 11k⁸+2(k⁷+k⁶+…+k+1)。K8519 の予測 (c_9=11, e_9=2、
奇数 j パターン) を、エンジンの famP/famS (行 k−9 の a について
次数9・サポート {0..9}) に対して全スロット域 k=10..60 で直接検証
(k≥10 は常に3基底、最初の適合 k=10)。有限範囲の完了計算であり
k>60 への外挿は主張しない。

**成分2 (Δ_9 階段同一性・j=9 で厳密).**
Δ_9(k) = c_8(k−8)D_9 − c_9·k(k−9)D_8 = 5(k−7)D_9 − 11k(k−9)D_8
(t_{k−9,9}<t_{k−8,8} ⟺ Δ_9>0)。昇冪係数 [-80, 29, 18, 18, 18,
18, 18, 18, 54] は staircase-gap family
Δ_j = [j(j+3)/2]k^{j−1} + 2j(k^{j−2}+…+k²) + (3j+2)k − (j²−1)
の j=9 (54k⁸+18(k⁷+…+k²)+29k−80) と厳密一致 (機械検証)。
k=10..200 で正。K8519 成分5の族正値性手証明は j≥3 すべて
(従って j=9) を既に含む: 先頭項 ≥ [9·12/2]k² ≥ 2·9·12 =
216 > 80 = j²−1、中間項 ≥0、(3j+2)k>0 (k≥2)。よって族公式が
成り立つ限り9行トップ閾値階段 t_{k−9,9}<…<t_{k−1,1}=μ_k は
k≥10 で全称 (公式自体の検証は k≤60)。

**成分3 (一般 no-tie 補題・手証明・族公式条件下全称).**
1≤j≤k−1, k≥3, N≥1 とし、族公式
t_{k−j,j} = c_j(k−j)(k−1)^{k−1}/(k^{k−j+1}·D_j(k)) が
c_j≤j+2 で成り立つとする (記録されたパターンは全体で
これを満たす: 奇数 j≥3 は c_j=j+2、偶数 j は (j+2)/2、
c_1=1, c_2=2)。このとき tie 方程式
k^{N+k−j}·D_j(k) = c_j(k−j)(k−1)^{N+k−1}
に整数解はない。証明: gcd(k, k−1)=1 なので
gcd(k^{N+k−j}, (k−1)^{N+k−1})=1、Euclid より
k^{N+k−j} | c_j(k−j)、したがって
k^{N+k−j} ≤ c_j(k−j) ≤ (j+2)(k−j)。ところが (j+2)(k−j)
の j∈[1,k−1] における実数最大値は j=(k−2)/2 で (k+2)²/4、
k≥3 で (k+2)²/4 < k² (⟺ 3k²−4k−4>0)。一方 N≥1 で
N+k−j ≥ N+1 ≥ 2 なので k^{N+k−j} ≥ k²。矛盾。∎
この補題は D4' (j=4)・D4'' (j=5)・D4''' (j=6) を一括一般化し、
族法則の成り立つ全行で exit 比較の tie が記録域全体で
存在しないことを確定する (j≤5 は出版閉形式で無条件、
j=6..9 は公式の機械検証域 k≤60 が条件)。

## 予測 (未検証)

- j=10: c_10=6, e_10=1 (偶数パターン)、D_10 = 6k⁹+(k⁸+…+1)
  と予測。行 k−10 (次数10) の検証は次ラウンド候補。
- 支配窓シフト則 (K8520 E3 の表 6,9,12,14,17,19,21) の境界が
  族形式から導出できるかは未解決。

## 限界 (過大主張なし)

- j=9 の公式は k=10..60 の有限検証 (computed)。k>60 や j≥10
  への外挿は主張しない。
- 一般 no-tie 補題は族公式 (c_j≤j+2) の条件付き。j≥6 では
  公式自体が k≤60 の機械検証に依存するため、no-tie の全称性
  もその条件付き。
- Δ_9 の族一致は単一 j の厳密な多項式恒等式 (機械検証)。
  全 j への一般恒等式は未証明。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py
  は PC 到達不能のため未実行。
