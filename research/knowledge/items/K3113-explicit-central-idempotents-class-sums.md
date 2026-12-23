---
id: K3113
title: "**End_W(V) の中心 idempotents を class-sum で明示**: V=⊕_{10 sets} C[S] に現れる 10 既約 (rows [1,3,6,8,11,13,15,17,20,23]) の primitive central idempotents は **e_i=(d_i/|W|)Σ_C χ_i(C) K_C** (K_C=class sum Σ_{g∈C}g; W(E6) の全25類は real で χ_i(C^{-1})=χ_i(C))。JSON は **mass-weighted 係数 m_i(C)=d_i|C|χ_i(C)/|W|** (=各群元の係数; class-sum 係数 c_i(C)=m_i(C)/|C|=d_iχ_i(C)/|W|) を保存。Σ_{i∈rows} e_i は V-support central projector; character 直交性・e_i rank=M_i d_i=[11,66,30,90,400,96,210,240,576,162] を検証。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "explicit primitive central idempotents e_i=(d_i/|W|) sum_C chi_i(C^-1) K_C (K_C=class sum) of the 10-irrep commutant of the 10 natural permutation modules; JSON stores mass-weighted coefficients |C| times class-sum coefficients"
- "all 25 conjugacy classes of W(E6) are real (g^-1 conjugate to g); chi_i(C^-1)=chi_i(C)"
- "central idempotents of End_W(V) have ranks [11,66,30,90,400,96,210,240,576,162] and sum to the V-support projector"
relations:
- type: extends
  target: K3107
  note: "center dim10 / idempotent ranks M_i d_i の明示 class-sum 係数を与える"
- type: extends
  target: K3106
  note: "V=⊕10 C[S] と Hecke algebra dim848"
- type: related
  target: K3054
  note: "25 類・character table・class sizes / |W| を使用"
- type: related
  target: K3089
  note: "multiplicity M_i / support 10 irreps"
- type: related
  target: K3097
  note: "character orthogonality / tensor ring の基礎"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/central_idempotents_hecke.py
  role: solver
  note: "10 個の e_i の 25 類 class-sum 係数を Fraction で計算; real classes, support projector sum, character orthogonality, rank=M_i d_i を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/central_idempotents_hecke.json
  role: data
  note: "rows, coefficients_class_sum_basis (10×25 exact rational strings), class_order, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/central_idempotents_hecke.log
  role: log
  note: "実行ログ: real/sum/orth/ranks/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CENTIDEM/* ゲート (追加予定)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_hecke_items.py
  role: verifier
  note: "hecke-verifier の独立再計算 script; K3113 は CONFIRM"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_hecke_verify_report.md
  role: verifier
  note: "hecke-verifier レポート: K3113 CONFIRM (all 250 coefficients, real classes, orthogonality, ranks; mass-vs-class-sum notation caveat)"
---

## 設定

K3107 の End_W(V) (V=⊕_{10 sets} C[S]) の中心 10 次元の primitive central
idempotents E_i を、group algebra C[W] の class-sum basis (K_C=Σ_{g∈C}g) で明示する:

    e_i = (d_i / |W|) Σ_C χ_i(C^{-1}) K_C,   i∈rows=[1,3,6,8,11,13,15,17,20,23].

W(E6) は rational group なので全類 real (g^{-1} が g に共役); 従って
χ_i(C^{-1})=χ_i(C)。

## 結果 (central_idempotents_hecke.py)

- **all_classes_real = True** (classpow(C,359)=C for all 25 classes)。
- **10 個の e_i の mass-weighted 係数 m_i(C)=d_i|C|χ_i(C)/|W| = |C|·[K_C coefficient]** (25 類;
  exact rational strings) を JSON に保存。class-sum K_C の係数は
  **c_i(C)=m_i(C)/|C|=d_iχ_i(C)/|W|** (例: row1 C1 m=1/51840; row1 C2
  m=1/192, c=1/51840)。
- **Σ_{i∈rows} e_i は V-support (10 既約) への central projector**:
  係数は `(|C|/|W|)·Σ_{i∈rows} d_i χ_i(C)` と一致。
- **character orthogonality**: (1/|W|)Σ_C |C|χ_i(C)χ_j(C)=δ_ij を 10×10 で確認。
- **e_i の V 上の rank = M_i d_i = [11,66,30,90,400,96,210,240,576,162]**
  (K3107 と一致; 合計1881=dimV)。
- 検証: real classes, support projector, orthogonality, ranks, 10 idempotents —
  checks all True。
- **独立 DSH subagent `hecke-verifier` が CONFIRM** (round 38): W(E6) を
  Cartan matrix から構成し、全250係数が d_i|C|χ_i(C)/51840 に一致; real classes,
  orthogonality, ranks も確認。notation caveat: JSON 値は class mass
  (|C|×class-sum coefficient) である (本項目は上で明記)。

## 検証

- ゲート `CENTIDEM/*` (run.py)、テスト `CentralIdempotentsTests`。

## 限界

- group algebra center 全体 (dim25) ではなく V に現れる10既約の idempotents のみ;
  中心の kernel (残り15既約) への射影は未計算。
- e_i の具体的な V 上の行列 (1881×1881 は block diag) は未出力; 係数のみ。
- JSON の係数は mass-weighted (各要素の係数); class-sum 係数にするには |C| で割る。
- 独立検証: hecke-verifier が CONFIRM (round 38)。
