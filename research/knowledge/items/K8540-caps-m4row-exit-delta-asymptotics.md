---
id: K8540
title: "caps m4 出口デルタ漸近定理 (手証明・族法則条件下の全 j≥3): δ_j(k) = A_{j−1}(k) − A_j(k) = ln(R_{j−1}/R_j)/ln(k/(k−1)) → ρ_j = 1 − 1/N_j = 1 − 2/((j+1)(j+2))、および一次展開 δ_j = ρ_j + β_j/k + O(k⁻²)、β_j = (j−1) − 1/(2N_j) + (2j+3)/(2N_j²) > 0 (j=3 は 499/200)。N_j = c_jc_{j−1} = (j+1)(j+2)/2。K8524 の一般階段恒等式 Δ_j と分母 den = k·c_j(k−j)D_{j−1} の先頭2係数 (a_0,a_1) = (N−1, 2j)、(b_0,b_1) = (N, −Nj+(j+2)) から x = Δ_j/den = x_1/k + x_2/k² + …、ln(1+x)/L 展開で導出 (x_1 = (N−1)/N、β = x_2 − x_1²/2 − x_1/2)。帰結: δ_j は ρ_j に上から接近 (β_j > 0)、等号閾値 1−δ_j は 1/N_j に下から単調でなくとも漸近上昇、等号バンド密度は有限 k で常に 1/N_j 未満 — 出版済みセンサスの等号過少 (j=7: 公表バンド 3 点 vs 素朴 7.6・ln窓補正 2.8) を定理的に説明。機械検証 (equalband キット G3): Δ_j 階段族恒等式の独立 echo・偶奇定数・lead(Δ_j)=N−1・β_j の多項式係数からの独立級数抽出との厳密一致 (j=3..11)、および走査域 29,465 点全点での δ_j(k) > ρ_j の厳密 big-int 符号判定 (R_{j−1}/R_j)^{N_j} vs (k/(k−1))^{N_j−1} 全部 +1"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-delta, asymptotics, closed-form, family-law, proof]
aliases: [exit-delta limit theorem, delta_j asymptotics, rho_j limit, first-order beta_j, equal threshold rise, approach from above]
relations:
  - type: extends
    target: K8524
    note: "一般 Δ_j 恒等式 (手証明) を入力として使い、その先頭係数から δ_j の極限と一次係数を導く。Δ_j 恒等式自体は本 item の成果ではなく K8524 の成果"
  - type: extends
    target: K8527
    note: "出口クラス法則・δ_j の概念 (j=3..6) に漸近理論を追加"
  - type: extends
    target: K8531
    note: "j=7..11 クラス法則センサスの δ_j に極限・一次展開を与え、等号過少の説明を素朴数え上げから定理へ昇格"
  - type: related
    target: K8530
    note: "一般出口ギャップ多項式 Q_j/Q2_j (δ<1 の多項式保証) と直交: Q_j<0 は走査域の floor(δ)=0 を保証し、本定理はその δ の漸近値を特定"
  - type: related
    target: K8532
    note: "シャープな last-gap-possible 境界 (26/48/88/145/222/322/448/603/790) が等号バンド (δ<1) の開始位置を確定、本定理がバンド内の密度を予測"
  - type: related
    target: K8500
    note: "族法則の j=1 アンカー μ_k=(k−1)^k/k^k"
artifacts:
  - path: research/experiments/caps-m4row-equalband-j311-20270102/scripts/equalband_j311.py
    role: verifier
    note: "G3 ゲート: 階段族恒等式 echo (j=3..11)・偶奇定数・lead(Δ)=N−1・β_j 二経路厳密一致・走査全点 δ>ρ 厳密符号。G1: R_{j−1}/R_j = 1+Δ_j/(k c_j(k−j)D_{j−1}) 厳密 (j=3..11, k=12..200)"
  - path: research/experiments/caps-m4row-equalband-j311-20270102/README.md
    role: certificate
    note: "手証明全文 (定理 A: x=(N−1)/N·(1/k)(1+O(1/k)) と L=(1/k)(1+O(1/k)) の比; 定理 B: a_0,a_1,b_0,b_1 の明示式と β = x_2−x_1²/2−x_1/2 の 2N² 通分; j=3 変種 499/200; 正値性)。未主張: 族閉形式の証明・{A} の一様分布・走査域外の符号"
  - path: research/experiments/caps-m4row-equalband-j311-20270102/output/equalband_j311_report.json
    role: data
    note: "記録された実行 (g3_asymptotics: rho/beta の分数表・status PASS、g2_census: rho_minus_count 0)"
---

## 定理連鎖 (出口デルタ漸近)

**A (極限).** 族法則閉形式が成り立つ行対 (j−1, j) で
δ_j(k) = ln(R_{j−1}/R_j)/L(k)、R_{j−1}/R_j = 1 + Δ_j/den、
den = k c_j (k−j) D_{j−1}。K8524 の階段多項式から
Δ_j = (N−1)k^{j−1}(1+O(1/k))、den = N k^j (1+O(1/k)) なので
x = Δ_j/den = ((N−1)/N)(1/k)(1+O(1/k))。ln(1+x) = x+O(k⁻²)、
L = (1/k)(1+O(1/k)) より δ_j → (N−1)/N = 1 − 2/((j+1)(j+2))。

**B (一次係数).** x の展開 x_1/k + x_2/k² + O(k⁻³) は
多項式の先頭2係数から厳密に決まる:
(a_0, a_1) = (N−1, 2j) (階段の k^{j−1}, k^{j−2} 係数; j=3 は
U-和が空なので a_1 = 3j+2 = 11)、
(b_0, b_1) = (N, −Nj+(j+2)) (den = c_jc_{j−1}k^{j−1}(k−j) +
c_je_{j−1}k(k−j)S_{j−3} と K8524 の S 展開
k(k−j)S_{j−3} = k^{j−1} − (j−1)(k^{j−2}+…+k²) − jk、
c_je_{j−1}=j+2)。x_1 = (N−1)/N、
x_2 = [2jN+(N−1)(Nj−(j+2))]/N²。δ = ln(1+x)/L を 1/k まで
展開すると β = x_2 − x_1²/2 − x_1/2 = (j−1) − 1/(2N) +
(2j+3)/(2N²) (2N² 通分で両辺 2jN²−2N²−N+2j+3)。j=3 は
x_2 = 335/100 から 499/200。正値性: N≥10 より
β > (j−1) − 1/20 ≥ 1.95 > 0。

**C (帰結・上からの接近).** β_j > 0 より δ_j(k) は ρ_j に
上から接近し、等号条件 {A_{j−1}} > δ_j の閾値 1−δ_j は
1/N_j に下から接近する。よって等号バンド密度は有限 k で
常に 1/N_j 未満 (クラス法則 K8527/K8531 との合成)。

**機械 echo (computed・全て厳密整数/有理数).** j=3..11 で
Δ_j 階段族一致・偶奇定数・lead(Δ_j)=N−1・β_j の独立級数抽出
との一致、29,465 走査点全点で δ_j(k) > ρ_j の厳密符号 +1
(0 例外)。k≥3000 の浮動小数点 echo |k(δ̂−ρ)−β| < 0.036 < 1。

## 限界 (過大主張なし)

- 定理は族閉形式の成立を仮定 (機械検証 j≤14、c/e パターン
  自体は未証明、j=15 preregister)。閉形式の証明ではない。
- {A_{j−1}(k)} の一様分布類の主張はしない (等号密度の定量は
  K8541 の計算結果・ヒューリスティック扱い)。
- δ>ρ の走査域外の符号は定理 C による (有限走査は echo)。
- 11×11 は UNKNOWN、verdicts 不消費。
