---
id: K3021
title: "**mass 公式の q=2・全 18 類検証**: Σ_{F2 同型類 c ∈ C} 1/|Aut_F2(c)| = |C|·P_C(2)/51840 が **18/18 類で一致** (Aut_F2 位数は autstruct の計算値, P_C(2) は field_spectrum の Das 多項式)。全 mass Σ 36 forms 1/|Aut_F2| = **16 = 2^4**; 全 F2 形数 = 20160·16 = **322560** = Σ orbit size; Σ|C|P_C(2)=51840·16=829440。質量公式 mass_C(q)=|C|P_C(q)/51840 (K2953 で q=4, C1 に使用) が q=2 で全 classes に成立。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "mass formula at q=2 verified on all 18 represented W(E6) classes: sum 1/|Aut_F2| = |C| P_C(2) / 51840"
- "total mass over all 36 F2 forms = 16 = q^4; total F2 forms = 322560"
- "C16 mass 1/720 = 36*2/51840; C13 9/4; C20 15/4; C24 7/6"
relations:
- type: extends
  target: K2953
  note: "F4 の mass 公式 (q=4, C1 で使用) を q=2・全 18 類で数値検証"
- type: related
  target: K2950
  note: "Aut_F2 の位数 (36 軌道分) と field_spectrum の P_C(2) の整合"
- type: related
  target: K3020
  note: "twist 数 (forms per class) と mass・|PGL4(F2)| の関係: #forms(C)=20160·mass_C"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/mass_formula_q2.py
  role: solver
  note: "18 類で mass (aut orders から) と |C|P_C(2)/51840 を分数で比較; total mass/forms と Σ|C|P_C を検査"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/mass_formula_q2.json
  role: data
  note: "rows 18 (size, P_at_2, n_forms, mass, rhs, forms_from_mass, orbit_size_sum), total_mass 16, total_forms 322560, sum_size_times_P_at_2 829440, checks 5 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/mass_formula_q2.log
  role: log
  note: "実行ログ: mismatches [], total mass 16, total forms 322560, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "MASSFORMULA/* 2 ゲート"
---

## 設定

Frobenius 類 C に属する F_q-同型類の mass を
`mass_C(q) = Σ_{c ∈ C(F_q)} 1/|Aut_{F_q}(c)|` とすると、Das の数え上げ
(`Pr[C](q)=|C|P_C(q)/(51840 q^4)`, field_spectrum) から質量公式
`mass_C(q) = |C| P_C(q) / 51840` が従う (K2953 で q=4, C1 に使用:
1·2/51840=1/25920=|Aut_F4(Fermat)|^-1)。

## 結果 (mass_formula_q2.py; q=2)

Aut_F2 の計算値 (36 軌道, f2_isomorphism_classes の aut_order) から mass を計算し、
`|C|P_C(2)/51840` と比較:

- **18/18 類で完全一致** (Fraction で厳密比較, 不一致 0)。
- 例: C16 mass 1/720 (=36·2/51840), C17 1/48, C13 9/4, C20 15/4, C24 7/6, C25 6/5, C7 5/6。
- 全 mass = **16 = 2^4** (=(1/51840)Σ|C|P_C(2), 後者は 829440=51840·16)。
- 全 F2 形数 = |PGL4(F2)|·mass = 20160·16 = **322560** (Σ orbit size と一致)。
- per-class: #forms(C) = |PGL4(F2)|·mass_C = orbit size sum
  (例 C16: 20160/720=28 = orbit 66880 の size 28)。
- checks 5 個 all True。

## 検証

- ゲート `MASSFORMULA/*` 2 個、テスト MassFormulaQ2Tests 2 個。
- lead 計算 (subagent なし)。

## 限界

- q=2 のみ (Aut_Fq が全 class 分かるのは q=2 だけ)。
- mass 公式自体は Das の式と orbit-stabilizer の帰結 (本項目は数値整合の確認)。


## 追記 (round 81, K3027): Aut_F2 位数分布

- 36 軌道の aut 分布 {1:9,2:10,4:4,5:1,6:2,12:2,16:1,18:2,24:2,48:2,720:1}; rigid 形 181440 (56.25%)。
  Σ1/|Aut|=16 を個別分布からも確認。
