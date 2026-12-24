---
id: K3133
title: "Theorem ER: C'_even の正確な ±1 線形帰着(偶数サイズ |S| の行方程式系は mod-4 接線ロックの下で E_S z = 0 に必要十分、全奇素数 q で proved)。K3114 Theorem M4-L の GF(2) mod-4 影はこの同値系の mod-2 像であり、含意から同値へ強化。E_S はフル行列 E(全行×全ペア、接線対角成分 Δ_j(i_τ)、非対角 δ_{P,j}·w_{P,j}、w = 1 または u_P)の列部分行列"
kind: proposition
status: proved
topics: [geometry, algebra]
aliases:
- Theorem ER (exact reduction, even |S|): for every odd prime q, every even-size mixed pair set S (proper or full), the asymmetric-row system sum_i z_i Delta_j(i) = 0 over z in {+-1} is solvable IF AND ONLY IF the +-1 linear system E_S z = 0 is solvable over the free per-pair signs z_P = z_{i_P}; E_S[j][tau_j] = Delta_j(i_tau) (tangent diagonal), E_S[j][P] = delta_{P,j} w_{P,j} with w = 1 if c_P(j) = i_P else u_P
- key mechanism (mod-4 tangent lock): each T-row (tau_j in S) has |S|-1 odd secant terms each = +-2 = 2 mod 4, so the row equation forces the tangent pair product z_a z_b = Delta_a Delta_b = u_{tau_j}; under the lock z_{i2_P} = u_P z_{i_P} the tangent contribution becomes exactly 2 Delta_a z_a and every row equation (T and SS) is exactly twice the E_S row equation
- the locks are forced globally: every pair P in S is the tangent pair of exactly one row (tau bijection, K3071/K3052), and that row is a T-row, so solvability forces the lock for every P in S; free variables are then one sign per pair
- strengthens K3114 Theorem M4-L from one-way GF(2) implication to exact equivalence over Z; the shadow equations are the mod-2 images of the E_S rows plus the locks
- machine verification R1 (cprime_reduce.py): equivalence checked by full 2^{2|S|} enumeration for all even S with |S| <= 6, all q <= 19, zero violations (outputs/reduce_r1r2.json)
evidence: 証明はキット notes/cprime-rank-proof.md §1(整数論証のみ、q に依らない。Lemma R・τ 全単射は K3108/K3071/K3052 から引用)。検証 R1 は独立実装による全列挙照合。
relations:
- type: extends
  target: K3114
  note: "mod-4 影(Theorem M4-L、GF(2) 含意)を正確同値(±1 線形系)へ強化。影は E_S の mod-2 像"
- type: depends_on
  target: K3108
  note: "Lemma R(行形式)・記号設定・τ 全単射を引き継ぎ、残課題 C'_even を処理"
- type: related
  target: K3078
  note: "C'(z-kill) の偶数ケースの正確な線形構造。kill 判定は rank(E_S) = |S| に帰着(K3134)"
artifacts:
- path: research/experiments/oddq-cprime-rank-0300z-20261224/notes/cprime-rank-proof.md
  role: proof
  note: "Theorem ER の導出(§1)、R1 検証設計、K3114 との関係"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/scripts/cprime_reduce.py
  role: verifier
  note: "R1(同値性全列挙、|S|≤6・q≤19 ALL PASS)・R2(全 S ランク列挙)"
- path: research/experiments/oddq-cprime-rank-0300z-20261224/outputs/reduce_r1r2.json
  role: output
  note: "R1/R2 の全結果(q≤19)"
---

# Theorem ER: 偶数サイズの正確な線形帰着

## 命題(status: proved、全奇素数 q)

|S| 偶数の行方程式系は、mod-4 接線ロックの下、±1 線形系
E_S z = 0 に**必要十分**で同値。導出は mod-4 整数論証のみで
q に依らない。K3114 の影(含意)の強化であり、影方程式は
E_S 行の mod-2 像である。

## 意義

- C'_even の kill が rank(E_S) = |S| の純線形代数問題になった
  (K3134 の一様ランク証明書)。
- 影で閉じない例外(K3114 の q=11, 17 の 6 個)も、E_S は
  同値系なのでランク落ちがなければ kill される。

## 根拠

- 証明: キット notes/cprime-rank-proof.md §1。
- 検証: cprime_reduce.py R1(|S| ≤ 6 全 S、全割り当て列挙、
  q ≤ 19、違反 0)。
