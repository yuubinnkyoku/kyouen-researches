---
id: K8519
title: "caps m4 top-threshold family law (行 k−j・j=1..8): t_{k−j,j} = c_j(k−j)(k−1)^{k−1}/(k^{k−j+1}·D_j(k))、D_j(k) = c_j·k^{j−1} + e_j·(k^{j−2}+…+k+1)、(c_j, e_j) = (1,−),(2,1),(5,2),(3,1),(7,2),(4,1),(9,2),(5,1) (j=1 は退化アンカー c=1, e=0, D_1=1 で μ_k=(k−1)^k/k^k に一致)。j=2..5 は出版閉形式 (K8501/K8505/K8507/K8518) と完全一致、j=6,7,8 は c/e パターンのアウトオブサンプル予測として全スロット域 k=j+1..60 でエンジン直接検証 (k≥9 は1基底あたり3基底、sub-9 域走査込み)。階段多項式 Δ_j = c_{j−1}(k−j+1)·D_j − c_j·k·(k−j)·D_{j−1} は staircase-gap family Δ_j = [j(j+3)/2]·k^{j−1} + 2j·(k^{j−2}+…+k²) + (3j+2)k − (j²−1) (j=3..8、j=2: 3k−1) と各 j=2..8 で多項式として厳密一致 (機械検証) し、族形式の正値性は手証明 (j≥3, k≥2: 先頭項 ≥ [j(j+3)/2]·k² ≥ 2j(j+3) > j²−1)。よって族公式が成り立つ限り最深8行のトップ閾値は t_{k−8,8}<…<t_{k−1,1}=μ_k の狭義階段 (k≥9 で全称・ただし公式自体のエンジン検証は k≤60)。j≥9 は c_9=11, e_9=2 のパターン予測のみで未検証"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, closed-form, family-law, staircase]
aliases: [top-threshold family law, staircase-gap family, D_j family polynomial, c_j e_j pattern]
relations:
  - type: generalizes
    target: K8501
    note: "族法則の j=2 成分が行 k−2 の出版閉形式 t2 = 2(k−2)(k−1)^{k−1}/(k^{k−1}(2k+1)) と厳密一致 (D_2 = 2k+1)"
  - type: generalizes
    target: K8505
    note: "j=3 成分が行 k−3 の出版閉形式 (D_3 = 5k²+2k+2) と厳密一致"
  - type: generalizes
    target: K8507
    note: "j=4 成分が行 k−4 の出版閉形式 (D_4 = 3k³+k²+k+1) と厳密一致"
  - type: generalizes
    target: K8518
    note: "j=5 成分が行 k−5 の t5 閉形式 (D_5 = A5 = 7k⁴+2k³+2k²+2k+2) と厳密一致"
  - type: related
    target: K8500
    note: "j=1 の退化アンカーが μ_k=(k−1)^k/k^k (行 k−1) に一致。キットで t_fam(k,1)==(k−1)^k/k^k を k=9..60 で検証"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus5-exit-20270102/scripts/rowkminus5_exit.py
    role: verifier
    note: "fail-closed 検証器の G7 ゲート: j=2..8 で t_fam(k,j) をエンジンの famP/famS (次数 j・サポート {0..j}) と直接比較 (j=6,7,8 は全スロット域 k=j+1..60、k≥9 は3基底、k<9 は域走査、support_domains {6:7, 7:8, 8:9})、j=2..5 の出版形式一致、j=1 の μ_k 一致、Δ_j の k=j+1..200 正値性と族形式との多項式一致。P0 出所 blob 固定・X1 拡張 Newton ブリッジ込み、190453 チェック PASS・再実行バイト同一"
  - path: research/experiments/caps-m4row-rowkminus5-exit-20270102/output/rowkminus5_exit_report.json
    role: data
    note: "記録された実行 (g7_family: law・support_domains・delta_polys_ascending j=2..8 の昇冪係数表)"
  - path: research/experiments/caps-m4row-rowkminus5-exit-20270102/README.md
    role: certificate
    note: "F8 の主張分解 (出版一致 j=2..5 / 有限検証 j=6,7,8 / Δ_j 恒等式 / 族正値性の手証明 / j≥9 は予測) と手証明 (staircase-gap family 正値性) の全文"
---

## 主張の分解 (F8)

**成分1 (j=2..5: 出版形式と厳密一致・proved).**
t_fam(k,2)=2(k−2)(k−1)^{k−1}/(k^{k−1}(2k+1)) (K8501)、
t_fam(k,3)=5(k−3)(k−1)^{k−1}/(k^{k−2}(5k²+2k+2)) (K8505)、
t_fam(k,4)=3(k−4)(k−1)^{k−1}/(k^{k−3}(3k³+k²+k+1)) (K8507)、
t_fam(k,5)=7(k−5)(k−1)^{k−1}/(k^{k−4}·A5(k)) (K8518 E1)。
いずれも族法則の c_j/e_j から再現され、キットが k=9..60 で
出版閉形式関数との一致を機械検証 (恒等的な有理式比較)。

**成分2 (j=1 アンカー).** c_1=1, e_1=0, D_1=1 で
t_fam(k,1)=(k−1)^k/k^k = μ_k (行 k−1、K8500)。k=9..60 で検証。

**成分3 (j=6,7,8: アウトオブサンプル予測の有限検証・computed).**
c_6=4, e_6=1 (D_6 = 4k⁵+k⁴+k³+k²+k+1)、c_7=9, e_7=2
(D_7 = 9k⁶+2(k⁵+…+1))、c_8=5, e_8=1 (D_8 = 5k⁷+(k⁶+…+1))。
c_j = j+2 (奇数 j≥3)/(j+2)/2 (偶数)、e_j = 2 (奇数)/1 (偶数)
のパターンから j=6,7,8 を予測し、エンジンの famP/famS
(行 k−j の a について次数 j・サポート {0..j}) に対して
全スロット域 k=j+1..60 で直接検証 (k≥9 は canonical・k+12・
+30 の3基底、k=j+1..8 は域走査、最初の適合 k は
j=6: k=7, j=7: k=8, j=8: k=9)。これは有限範囲の完了計算で
あり、k>60 への外挿は主張しない。

**成分4 (階段多項式 Δ_j の族一致・j=2..8 で厳密).**
Δ_j(k) = c_{j−1}(k−j+1)·D_j(k) − c_j·k·(k−j)·D_{j−1}(k)
(t_{k−j,j} < t_{k−j+1,j−1} ⟺ Δ_j(k)>0)。記録された昇冪係数:
j=2: [−1,3]、j=3: [−8,11,9]、j=4: [−15,14,8,14]、
j=5: [−24,17,10,10,20]、j=6: [−35,20,12,12,12,27]、
j=7: [−48,23,14,14,14,14,35]、j=8: [−63,26,16,16,16,16,16,44]。
各 j=2..8 で Δ_j は staircase-gap family
Δ_j = [j(j+3)/2]·k^{j−1} + 2j·(k^{j−2}+…+k²) + (3j+2)k − (j²−1)
(j=2: 3k−1) と多項式として厳密一致 (機械検証、k=j+1..200
でも正値)。j=5 の Δ_5 = 20k⁴+10k³+10k²+17k−24 は K8518 E7
の階段ステップそのもの。

**成分5 (族正値性・手証明・全称).** j≥3, k≥2 で
[j(j+3)/2]·k^{j−1} ≥ [j(j+3)/2]·k² ≥ 2j(j+3) = 2j²+6j >
j²−1 (⟺ j²+6j+1>0)、中間項 ≥0、(3j+2)k>0。j=2 は
3k−1>0 (k≥1)。よって族公式が成り立つ限り、最深8行の
トップ閾値は t_{k−8,8}<…<t_{k−1,1}=μ_k の狭義階段 (k≥9)。
これは j について全称の手証明だが、族公式自体の検証範囲
(k≤60) が条件として残る。

## 予測 (未検証)

- j=9: c_9=11, e_9=2 (奇数パターン)、D_9 = 11k⁸+2(k⁷+…+1)
  と予測。行 k−9 の famP/famS (次数9) に対する検証は次の
  ラウンド候補 (キット枠は j≤8 まで)。
- 支配窓のシフト則 (K8518 E3) と族法則の関係: 窓の境界
  (j=5: k≥12 等) が族形式から導出できるかは未解決。

## 限界 (過大主張なし)

- j=6,7,8 の公式は k=j+1..60 の有限検証 (computed)。k>60
  や j≥9 への外挿は主張しない。
- Δ_j の族一致は j=2..8 の有限な j についての厳密な多項式
  恒等式 (機械検証)。全 j への一般恒等式は未証明。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py
  は PC 到達不能のため未実行。
