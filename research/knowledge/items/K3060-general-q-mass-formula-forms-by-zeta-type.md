---
id: K3060
title: "**一般 q の mass 公式と zeta 型別形数**: #forms(C)=|PGL4(F_q)|·|C|P_C(q)/51840 (|PGL4(q)|=q⁶(q²−1)(q³−1)(q⁴−1)), 全 mass Σ_C|C|P_C(q)/(51840q⁴)=1, 全形数 Σ_C#forms(C)=|PGL4(F_q)|·q⁴。**q=2,3,4,5,7,8,16,32,64 の全 225 類-形数が整数**で総和が |PGL4(q)|q⁴ に一致 (q=2: 322560, q=3: 982575360, q=4: 252680601600, q=5: 18135000000000, q=7: 11129072850201600, q=8: 141551744361431040, q=16: 75243192996725784576000, …)。q=2 は 18 zeta 型で forms_by_class が f2 census と全一致 (C20: 75600, C13: 45360, C14/C15: 40320, …)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "number of smooth F_q-forms in Frobenius class C: |PGL4(F_q)| * |C| * P_C(q) / 51840"
- "total smooth cubic surfaces over F_q = |PGL4(F_q)| q^4; total mass q^4; verified q=2,3,4,5,7,8,16,32,64"
- "q=2 forms by zeta type: C20 75600, C13 45360, C14 40320, C15 40320, ..., total 322560"
relations:
- type: extends
  target: K3021
  note: "mass 公式の q=2 全 18 類検証を全 q に拡張 (#forms = |PGL4(q)|·mass_C)"
- type: related
  target: K3020
  note: "twist 数 (F_q-同型類数) と形数 (#forms) の区別: q=2 で前者 {1:7,...}、後者は class ごとの orbit size 和"
- type: related
  target: K3055
  note: "q=2 の zeta 型 (isospectral 族) ごとの形数; mass と orbit size の整合"
- type: related
  target: K3059
  note: "形数重み付き Frobenius trace モーメントの重み"
- type: related
  target: K3054
  note: "zeta 型 = Frobenius 類 C ごとの形数分布"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/zeta_weil_polynomials.py
  role: solver
  note: "mass_extension: 9 q 値で |PGL4(q)|·|C|P_C(q)/51840 を整数計算; total と |PGL4(q)|q^4 を照合; q=2 は f2 per_class.forms と比較"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_weil_polynomials.json
  role: data
  note: "mass_extension.rows 9 (q, total_forms, total_expected_pgl4_q4, integers_all, forms_by_class), checks (q2_forms_match_f2_per_class, all_integer_q2_to_q64, total_equals_pgl4_q4)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_weil_polynomials.log
  role: log
  note: "実行ログ: 9 q 値の total_forms/expected/all_int"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ZETA/mass_extension_... ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_zeta_ds_answer.md
  role: verifier
  note: "deepseek 独立計算: q=2,3,4,5,7,8,16,32,64 の 225 形数が全整数、total=|PGL4(q)|q^4、q=2 は smooth_counts と一致"
---

## 設定

field_spectrum.json の Das 数え上げ: Pr[C](q) = |C|P_C(q)/(51840 q⁴)、
P_C(q)=q⁴+a_Cq³+b_Cq²+c_Cq+d_C。
oribt-stabilizer から、Frobenius 類 C の F_q-形数 (=F_q-同型類の orbit size の和) は

    mass_C(q) = Σ_{c ∈ C(F_q)} 1/|Aut_{F_q}(c)| = |C| P_C(q) / 51840,
    #forms(C) = |PGL4(F_q)| · mass_C(q) = |PGL4(F_q)| |C| P_C(q) / 51840,
    |PGL4(F_q)| = q⁶(q²−1)(q³−1)(q⁴−1).

K3021 は q=2 の 18 類で mass_C(2)=|C|P_C(2)/51840 を Aut_F2 から数値検証した。
ここでは全 q への拡張と、形数・全 mass・zeta 型別分布を検査する。

## 結果 (zeta_weil_polynomials.py の mass_extension)

| q | 全形数 Σ_C #forms(C) = |PGL4(q)|·q⁴ | 全 25 類の整数性 |
|---:|---:|---|
| 2 | 322560 | yes |
| 3 | 982575360 | yes |
| 4 | 252680601600 | yes |
| 5 | 18135000000000 | yes |
| 7 | 11129072850201600 | yes |
| 8 | 141551744361431040 | yes |
| 16 | 75243192996725784576000 | yes |
| 32 | 39574150144789927546375372800 | yes |
| 64 | 20764036385285609829097219188326400 | yes |

- **9 q 値・全 225 個 (25 類×9) の #forms(C) が整数**で、総和が |PGL4(q)|·q⁴ に一致。
  同値に、全 mass Σ_C |C|P_C(q)/(51840q⁴) = 1。
- q=2: `forms_by_class` (C20: 75600, C13: 45360, C14: 40320, C15: 40320,
  C25: 24192, C24: 23520, C7: 16800, C8: 15120, C23: 13440, C18: 11340,
  C22: 11200, C6: 1680, C21: 1120, C11: 840, C12: 840, C17: 420, C19: 420,
  C16: 28; 合計 322560) が f2_isomorphism_classes.json の `per_class.forms` と
  18/18 一致し、各 isospectral 族の orbit size 和とも一致 (K3055)。
- q=2 合計 322560 = 滑らかな F2 立方形式の総数 (f2 census の 322560 forms)。
- **twist 数と形数の区別**: q=2 の F2-同型類数は {1:7,2:8,3:1,4:1,6:1}
  (K3020) だが、形数 (orbit size 和) は class ごとに大きく異なる
  (例 C11: 840 形 / 1 同型類; C20: 75600 形 / 6 同型類)。混同注意。
- **zeta 型分布**: #forms(C) は zeta 型 = C ごとの F_q-形数である。
  q=2 では最大の zeta 型 C20 が 75600/322560 ≈ 23.4% を占める。
- 独立 deepseek subagent も 9 q 値・225 個の整数性と総和一致を確認
  (`opencode_zeta_ds_answer.md` §4)。

## 検証

- ゲート `ZETA/mass_extension_...`、テスト `ZetaWeilPolynomialTests`。
- q=2 は f2 census (per_class.forms) と直接照合; 9 q 値は P_C(q) と
  |PGL4(q)| の整数計算。
- opencode deepseek が独立に 225 個の整数性・総和一致を確認。

## 限界

- P_C(q) は field_spectrum の Das 公式 (q=2 は f2 census と整合) を前提とする。
  P_C 公式自体の導出・全 q での独立検証は本項目の範囲外。
- 「形数」は F_q-同型類の数ではなく、PGL4-orbit の総サイズ (Σ|PGL4|/|Aut|)。
  同型類数は twist 数 (K3020) や Aut 分布が別途必要。
- 9 q 値は 2,3,4,5,7,8,16,32,64 のみ; 公式は一般の素数冪 q に成立する形。
