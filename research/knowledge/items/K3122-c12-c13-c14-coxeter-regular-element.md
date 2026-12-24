---
id: K3122
title: "**C12,C13,C14 の幾何的意味 = Coxeter 要素と regular order-9 要素**: true reflection V=χ6(row3) の charpoly (power sums χ6(C^d) から Newton) は **C13: (t²+t+1)(t⁴−t²+1)=Φ3Φ12** (Coxeter exponents {1,4,5,7,11} → C13 は Coxeter 要素; order12, trace0); **C12: (t²−t+1)²(t²+t+1)=Φ3Φ6²** で **C13²=C12** (Coxeter²; order6, trace2); **C14: t⁶+t³+1=Φ9** (全ての固有値が primitive 9th root; regular order-9 要素; C14³=C11, C14⁹=1, order9, trace1)。よって K3118–K3120 の「不可視な3類」は Coxeter class・その平方・order9 regular class である。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "C13 is a Coxeter class of W(E6), order 12, trace 0, reflection charpoly Phi3*Phi12"
- "C12 = C13^2 is the square of a Coxeter element, order 6, charpoly Phi3*Phi6^2"
- "C14 is a regular element of order 9 with reflection charpoly Phi9(t)=t^6+t^3+1; C14^3=C11, C14^9=1"
- "the three invisible classes C12,C13,C14 are Coxeter^2, Coxeter, and a regular order-9 element"
relations:
- type: extends
  target: K3120
  note: "C12,C13,C14 が不可視なクラスであることの幾何的意味 (Coxeter / Coxeter² / regular order9)"
- type: extends
  target: K3119
  note: "ordered-tuple span の support {C12,C13,C14} の各クラスの同定"
- type: related
  target: K3112
  note: "true reflection representation V=χ6(row3) の charpoly/power sums を使用"
- type: related
  target: K3118
  note: "Fourier 像 f1,f2 の support classes"
- type: related
  target: K3054
  note: "class data (order, trace) / classpow"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/c12_c13_c14_coxeter_regular.py
  role: solver
  note: "χ6(C^d) の power sums から Newton で C12/C13/C14 の charpoly を計算; 因子分解・C13²=C12・C14^3=C11 を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/c12_c13_c14_coxeter_regular.json
  role: data
  note: "characteristic_polynomials_descending, expected, interpretation, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/c12_c13_c14_coxeter_regular.log
  role: log
  note: "実行ログ: charpoly/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "COXREG/* ゲート (追加予定)"
---

## 設定

K3118–K3120 で「ordered-tuple characters に不可視な3類」として現れた
C12, C13, C14 の幾何的意味を、true reflection representation V=χ6 (**row3**) の
characteristic polynomial から調べる。power sums `p_d(g)=χ6(g^d)` (classpow) を
Newton identities で charpoly に変換。

## 結果 (c12_c13_c14_coxeter_regular.py)

- **C13** (order12, trace0): charpoly =
  `(t²+t+1)(t⁴−t²+1) = Φ3·Φ12`
  = `[1,1,0,−1,0,1,1]`。
  Coxeter exponents {1,4,5,7,8,11} の固有値 → **Coxeter class**。
  C13^d (d=1,5,7,11) は C13 のまま (primitive12 roots)。
- **C12** (order6, trace2): charpoly =
  `(t²−t+1)²(t²+t+1) = Φ3·Φ6²`
  = `[1,−1,2,−1,2,−1,1]`。**C13²=C12** → **Coxeter²**。
  C12²=C11 (order3), C12³=C3 (order2)。
- **C14** (order9, trace1): charpoly =
  `t⁶+t³+1 = Φ9` = `[1,0,0,1,0,0,1]`。
  全ての固有値が **primitive 9th root** → **regular element of order 9**。
  C14³=C11 (order3), C14⁹=1; C14^d (d=1,2,4,5,7,8) は C14 のまま。
- 検証: 3 charpoly, factorizations, C13²=C12, C14³=C11 & C14⁹=1,
  C13 powers pattern, orders/traces — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3112/K3118 と整合)。

## 検証

- ゲート `COXREG/*` (run.py)、テスト `CoxeterRegularElementTests`。

## 限界

- C13 が Coxeter 要素であることは charpoly の一致による (固有値の完全な
  同定は行っていない; Φ3Φ12 の分解から Coxeter exponents と一致)。
- C14 が regular であることは全固有値 primitive 9th root であることによる。
- 独立検証は未依頼。
