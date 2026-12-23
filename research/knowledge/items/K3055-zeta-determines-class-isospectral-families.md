---
id: K3055
title: "**zeta 関数は Frobenius 類を決定し、36 F2 形は 18 zeta 型 (isospectral 族) に分かれる**: 25 個の L_C が相異なるので Z_X は W(E6)-Frobenius 類 C を一意に決める (F_q-同型類や Aut は決めない)。36 F2 同型類の zeta 型は 18 群、多重度分布 **{1:7, 2:8, 3:1, 4:1, 6:1}** で q=2 twist 数 (K3020) と一致。最大族は C20 の 6 形 (66904,67928,68105,68109,70192,78091; 明示式 6 個) で、いずれも #X(F2)=7・有理直線 1 本・sixer 0。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the zeta function determines the Frobenius class in W(E6): all 25 L_C are distinct"
- "36 F2 cubic surfaces split into 18 zeta types with isospectral multiplicities {1:7,2:8,3:1,4:1,6:1}"
- "explicit isospectral sextuple in class C20: 66904, 67928, 68105, 68109, 70192, 78091"
- "same Frobenius class is not the same Fq-isomorphism class: 6 nonisomorphic F2 forms share one zeta function"
relations:
- type: extends
  target: K3054
  note: "K3054 の 25 個の相異なる L_C から zeta→Frobenius 類の決定性を導く"
- type: related
  target: K3020
  note: "q=2 の twist 数 (Frobenius 類ごとの F_q-同型類数) と isospectral 群の多重度が一致"
- type: related
  target: K3027
  note: "同じ Frobenius 類でも Aut 位数は異なりうる (C20 の 6 形は Aut 1,1,2,2,2,4)"
- type: related
  target: K3036
  note: "完全キャラクタ表・χ6 行を使った L_C の相異性"
- type: related
  target: K3058
  note: "base change では zeta 型は合流する (36 形の zeta 型数は 18 から減少)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/zeta_weil_polynomials.py
  role: solver
  note: "36 軌道を L_C (Frobenius 類) で群分け; 明示式 (20-bit rep → 三次形式) を生成"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_weil_polynomials.json
  role: data
  note: "isospectral groups 18 (class, n_forms, reps, L_coeffs, cyclotomic_text, polynomials), multiplicity_histogram, q2_forms_by_zeta_class"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_weil_polynomials.log
  role: log
  note: "実行ログ: isospectral groups 18 hist {6:1,4:1,3:1,2:8,1:7}"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ZETA/isospectral_... ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_zeta_ds_answer.md
  role: verifier
  note: "opencode deepseek-v4.1-flash-free の独立計算が同じ 18 群・histogram・reps を再現 (31 checks 全 pass)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_zeta_lit_muse_answer.md
  role: verifier
  note: "muse-ember-1.1-free: zeta は F_q-同型類や Aut を決めないこと、多重度 1^7 2^8 3 4 6 を独立に確認"
---

## 設定

K3054: 25 個の L_C は全て相異なる。F_q を固定すると zeta 関数は
Z_X(T)=[(1−T)(1−q²T)L_C(qT)]⁻¹ だから、Z_X から L_C が復元でき、
相異性により **Frobenius 類 C ∈ W(E6) が一意に決まる**。
一方、同じ C に属する F_q-同型類は複数ありうる (twist)。q=2 では
36 F2-同型類が 18 個の Frobenius 類に分かれる (K3020)。
本項目は zeta 型 = Frobenius 類として 36 形を分類し、明示的な isospectral 族を与える。

## 結果 (zeta_weil_polynomials.py)

36 F2 形 (rep id は `f2_isomorphism_classes.json` の 20-bit cubic form) の
zeta 型は **18 群**、多重度分布:

| zeta 型サイズ | 群数 | クラス (reps) |
|---|---|---|
| 6 | 1 | C20: 66904, 67928, 68105, 68109, 70192, 78091 |
| 4 | 1 | C13: 67176, 68185, 68189, 70178 |
| 3 | 1 | C7: 66913, 66920, 68121 |
| 2 | 8 | C8: 66921,68125; C14: 70193,72226; C15: 69936,73248; C18: 66882,67920; C22: 67144,68173; C23: 67145,68169; C24: 69969,70179; C25: 70162,73250 |
| 1 | 7 | C6: 66912; C11: 67195; C12: 67194; C16: 66880; C17: 66881; C19: 66891; C21: 69968 |

- 分布は q=2 twist 数 (K3020): {1:7, 2:8, 3:1, 4:1, 6:1} と完全一致
  (`isospectral_group_sizes_match_twist_counts` check)。
- `opencode deepseek-v4.1-flash-free` の独立計算も同じ 18 群・reps・分布を再現
  (K3054 の表と一致、31 checks 全 pass)。
- **最大 isospectral 族 C20 の 6 形 (F2 上有理点 7 個・有理直線 1 本・sixer 0 個)**:
  - 66904: `z^3 + y*w^2 + y*z^2 + y^2*z + x*w^2 + x^2*w`
  - 67928: `z^3 + y*w^2 + y*z^2 + y^2*z + x*z*w + x^2*w`
  - 68105: `w^3 + z^3 + y^3 + x*z*w + x^2*w`
  - 68109: `w^3 + z^2*w + z^3 + y^3 + x*z*w + x^2*w`
  - 70192: `y*w^2 + y*z*w + y^3 + x*z^2 + x^2*w`
  - 78091: `w^3 + z*w^2 + z^3 + y^2*z + x*z^2 + x*y*w + x^2*w`
  これらは F2 上互いに非同型 (異なる orbit rep) だが、同じ Frobenius 類 C20
  (order 8, χ=Φ1Φ2Φ8) を持ち、zeta 関数が完全に一致する。C20 の 6 形の Aut 位数は
  1,1,2,2,2,4 と異なる (K3027 の aut_order 分布)。
- q=2 における各 zeta 型の F2-形数 (orbit size の和; mass と整合, K3060):
  C20: 75600, C13: 45360, C14: 40320, C15: 40320, C25: 24192, C24: 23520,
  C7: 16800, C8: 15120, C23: 13440, C18: 11340, C22: 11200, C6: 1680,
  C21: 1120, C11: 840, C12: 840, C17: 420, C19: 420, C16: 28; 合計 322560。
- **注意**: "isospectral" は zeta 関数が同じという意味であり、F_q-同型ではない。
  zeta は C を決めるが、F_q-同型類・Aut・トップ変形は決めない。
  また base change では zeta 型は合流する (K3058): e.g. C20 の 6 形は F4 では
  class(g²) でさらに合流する。

## 検証

- ゲート `ZETA/isospectral_...` ほか、テスト `ZetaWeilPolynomialTests`。
- opencode deepseek 独立計算: 18 群・histogram 一致; 31/31 checks pass。
- opencode muse: zeta は F_q-同型類を決めないこと、6 形が同 zeta であることをレビュー。

## 限界

- 「zeta が C を決める」は E6 で 25 L_C が相異なるという有限事実に依存
  (一般 Weyl 群では反例; 文献: Carter Lemma 27, muse のレビュー参照)。
- F_q-同型類の分離には zeta だけでは足りない; q=2 では 18 zeta 型 / 36 形。
- q=2 の 36 形の explicit 式は rep の bitmask に基づく (係数は F2 の 0/1)。
