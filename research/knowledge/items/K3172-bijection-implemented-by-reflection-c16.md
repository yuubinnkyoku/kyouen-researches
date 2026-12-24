---
id: K3172
title: "**K3170 の equivariant bijection を実装する g0 は reflection (class C16)**: g0 は order2、lines cycle type **2⁶1¹⁵**、tri45 cycle type **2¹⁵1¹⁵** で W(E6) の reflection class **C16** に一致。V=χ6(row3) 上の charpoly は **(t−1)⁵(t+1)** = [1,−4,5,0,−5,4,−1] (p1=4,p2=6) → **rank(g0−I)=1**; よって spreads↔double sixes の explicit bijection は **reflection g0** で実装される。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the g0 implementing the equivariant spread<->double-six bijection is a reflection of W(E6), class C16"
- "g0 has order 2, line cycle type 2^6 1^15, plane cycle type 2^15 1^15"
- "the characteristic polynomial of g0 on the reflection representation V=chi6(row3) is (t-1)^5(t+1), so rank(g0-I)=1"
- "g0 reflection conjugates the double-six stabilizer to the spread stabilizer"
relations:
- type: extends
  target: K3170
  note: "explicit bijection の g0 を reflection (class C16) と同定"
- type: extends
  target: K3169
  note: "spreads↔ds W-isomorphism の explicit map の実装要素"
- type: related
  target: K3112
  note: "V=χ6(row3) の charpoly/固有値; reflection の固有値 (1^5,-1)"
- type: related
  target: K3069
  note: "class C16 の cycle types (lines 2^6 1^15, tri45 2^15 1^15)"
- type: related
  target: K3140
  note: "plane41 stabilizer H≅W(F4) 内の reflections と対比"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/g0_reflection.py
  role: solver
  note: "g0 の order/cycle types と C16 一致、row3 上の power sums/Newton charpoly, reflection (rank(g0-I)=1) を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/g0_reflection.json
  role: data
  note: "g0_order2, lines/tri cycle types, class_matches [C16], V_charpoly, p1_p2, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/g0_reflection.log
  role: log
  note: "実行ログ: order/cycles/class/poly/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "G0REFL/* ゲート (追加予定)"
---

## 設定

K3170 の explicit W(E6)-equivariant bijection を実装する g0 の正体を同定する。
g0 の lines / tri45 cycle type から W(E6) の class を照合し、V=χ6(row3) 上の
charpoly を power sums (Newton) で計算して reflection かを判定。

## 結果 (g0_reflection.py)

- **g0 order=2**。
- lines cycle type: **2⁶1¹⁵**; tri45 cycle type: **2¹⁵1¹⁵**。
- この cycle type の class は **C16** (W(E6) の reflection class)。
- V=χ6(row3) の power sums (p1,p2)=(4,6) → charpoly
  **t⁶−4t⁵+5t⁴−5t²+4t−1 = (t−1)⁵(t+1)** → 固有値 1^5,−1 →
  **rank(g0−I)=1**: g0 は reflection。
- よって spreads↔double sixes の explicit bijection は **reflection g0** で
  実装される。
- 検証: order2, cycle types, class C16, charpoly, p1p2 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3112/K3170 と整合)。

## 検証

- ゲート `G0REFL/*` (run.py)、テスト `G0ReflectionTests`。

## 限界

- 他の g0 (同じ H_S conjugate) や、この reflection の幾何的意味は未解析。
- 独立検証は未依頼。
