---
id: K2568
title: "倍化スラック恒等式 slack(C) = 2(ncut5(C) − ncut5(S(C)) − 1)（全類・偶数Mを含む・全称初等証明）— slackは倍化でのncut5低下量で読める。偶数Mでは類は一様にE（w0x ≡ w0y mod 2）またはOで、像は2M mod 2q0の類（M/2 mod q0の類に一致）に落ちる"
kind: proposition
status: proved
topics:
- first-appearance
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
aliases:
- universal identity: for EVERY primitive class C (any M with M%4!=3, any odd q0>=3, |C|>=5) with doubled image D=S(C) (E) or S(C)-(1/2,1/2) (O), slack(C) = 2*ncut5(C) - 4 - ndiagMin(C) = 2*(ncut5(C) - ncut5(D) - 1). Proof: substitute L3 (ncut5(D) = ndiagMin(C)/2 + 1). Machine-verified pointwise on all 225,024 census classes (125,888 odd + 99,136 even), zero mismatches
- corollary: slack 0 iff the doubling drops ncut5 by exactly 1; first(2q0) <= first(q0)-1 (K2563) is "doubling always drops ncut5 by >= 1 on an optimal class"; the -3 refinement is "doubling drops ncut5 by >= 3 on an optimal class"
- even-M extension: for even M (M%4!=3) every class is uniformly E (all points x=y mod 2, iff w0x=w0y mod 2) or uniformly O (iff w0x!=w0y mod 2); D = S(C) or S(C)-(1/2,1/2) is the class of 2M mod 2q0 with wpp=(w0x-w0y-delta*q0, w0x+w0y-delta*q0), which for even M coincides with the (imprimitive-image) class of M/2 mod q0 since reps of 2M are all even. The k=k' mod 2 argument works for any M parity
- parity: slack is ALWAYS even (u=x-y has uniform parity within a class, so range_u and range_v are even, so ndiagMin is even)
relations:
- type: depends_on
  target: K2563
  note: L3（ncut5(D) = ndiagMin(C)/2+1・スパン等式）と L2 の倍化写像の代入のみで証明。K2563 の L1/L2 の奇数 M 規則を偶数 M 用の w0x ≡ w0y (mod 2) 規則に置き換えて全 M に拡張
- type: related
  target: K2567
  note: 本恒等式で K2567 の反例類は「倍化で ncut5 が 1〜2 しか落ちない類」として特徴づけられ、−3 問題は「最適類で倍化が 3 以上落とす」ことの全称証明に定式化される
artifacts:
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/probe_symtab2.js
  role: verifier
  note: 225,024 類（奇数 125,888 + 偶数 99,136）で恒等式と偶数パリティ規則を全点検査（違反 0）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/verify_extremal.py
  role: verifier
  note: 独立 Python で反例・極値類の恒等式検証（全 ident=True）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/outputs/probe-symtab2.json
  role: data
  note: センサス出力（identityOk 225,024/225,024）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/README.md
  role: proof
  note: 証明と系（R6 セクション）
scope: 全称・初等証明（K2563 の L2/L3 に依存）。機械検証は有限（225,024 類）の整合確認で、成立は証明に依る。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: universal_elementary_proof_substitution_of_L3_machine_verified_pointwise_225024_classes_including_even_M_parity_rule_E_iff_w0x_eq_w0y_mod2_independent_python_agreement_determinism_3x_byte_identical
---

# 倍化スラック恒等式

## 定理

> **定理**: M % 4 ≠ 3・q0 ≥ 3 奇数の任意の原始類 C（|C| ≥ 5）に対し、
> 倍化像 D = S(C)（C ⊂ E のとき）または D = S(C)−(1/2,1/2)（C ⊂ O）
> に対し
> **slack(C) = 2·ncut5(C) − 4 − ndiagMin(C) = 2·(ncut5(C) − ncut5(D) − 1)**。

## 証明

L3（ncut5(D) = ndiagMin(C)/2 + 1）を slack の定義に代入するのみ:
slack = 2n−4−ndiagMin = 2n−4−2(ncut5(D)−1) = 2(n−ncut5(D)−1)。∎

L3 自体は K2563 で証明済み（S の相似性: x′ = (x−y)/2, y′ = (x+y)/2
から range_{x′} = range_u/2・range_{y′} = range_v/2）。

## 偶数 M への拡張

奇数 M の L1 規則（E ⟺ w0x+w0y が奇）は偶数 M では
**E ⟺ w0x ≡ w0y (mod 2)** に置き換わる（M ≡ 2 mod 4 なら表現は
すべて奇奇・M ≡ 0 mod 4 ならすべて偶偶なので、点の偶奇は
w0 の偶奇で一様に決まる）。O-シフトの必要性の判定 k ≡ k′ (mod 2)
（z_x + w0x = k·q0・z_y + w0y = k′·q0 とおくと
S(C) の格子性は x ≡ y (mod 2) ⟺ k ≡ k′ (mod 2) と同値）は
M の偶奇に依存しない。

偶数 M では 2M ≡ 0 mod 4 なので 2M の表現はすべて偶偶。
したがって像 D（2M mod 2q0 の類）は点を半分に割った
M/2 mod q0 の類と一致する（非原始像: gcd(wpp, 2q0) ≥ 2）。
倍化写像は偶数 M では「分母を半分にする」向きに作用する。

## 系

- slack 0 ⟺ 倍化で ncut5 がちょうど 1 落ちる。
- **first(2q0) ≤ first(q0)−1（K2563）は「最適類の倍化は必ず
  ncut5 を 1 以上落とす」**、−3 改良は「3 以上落とす」に相当。
- slack は常に偶数（類内で u = x−y の偶奇は一様 ⟹ range_u・range_v
  は偶数 ⟹ ndiagMin は偶数）。K2567 の偶数 M 反例 slack −2 は
  可能な最小の負値。

## 機械検証

probe_symtab2.js が奇数 125,888 + 偶数 99,136 = 225,024 類で
恒等式を全点検査（identityOk 225,024/225,024・違反 0）。
偶数パリティ規則（E ⟺ w0x ≡ w0y）も全偶数類で検査済み。
反例・極値類は独立 Python でも ident=True（全件）。
決定性 3 回 byte-identical。

## エピステミック状態

全称・初等証明。機械検証は有限の整合確認。11×11 空盤は
UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
