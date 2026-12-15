---
id: K2460
title: "素数位数の巡回群: H_*(C) が torsion-free でも H_*(C_P) は torsion を持ちうる（最小証人 R--N-->R、幾何証人 doily/Sylow5 の Z/5）。自然な2項長完全列 0→coker(t−1)_*→H_k(C_P)→ker α→0 は偽 — 4項の次数完全列は H_*(B') で完全にならず、最小証人で次数1は予測 3·3 対 実測 1"
kind: proposition
status: refuted
topics: [geometry, verification]
aliases:
- "H_*(C) torsion-free does not imply H_*(C_P) torsion-free, for cyclic P of prime order: the minimal witness C = (ZP --N--> ZP) has H_* = Z^(p-1) in degrees 1 and 0 (free) while C_P = (Z --p--> Z) has H_0 = Z/p"
- "the geometric witness is the doily delta with P = Sylow5: H_* = (Z, 0, Z^10, 0, 0) torsion-free, while the coinvariant type has Z/5 in degrees 1 and 3"
- "the naive two-term decomposition 0 -> coker((t-1)_* on H_k(C)) -> H_k(C_P) -> ker(H_(k-1)(C^P) -> H_(k-1)(C)) -> 0 is FALSE: on the minimal witness in degree 1 the product of the two pieces is p*p while |tor H_1(C_P)| = 1"
- "why it is false: 0 -> C^P -> C --(t-1)--> C -> C_P -> 0 is exact in every degree, but a four-term exact sequence of complexes does not give a long exact sequence that is exact at the third group; the image of H_*(C) -> H_*(C) need not be the kernel of H_*(C) -> H_*(C_P)"
- "the correct object is the periodic resolution of Z over ZP (the differentials (t-1) and N alternate); truncating it at two terms is exactly what fails"
- "what survives: if H_*(C) is torsion-free then every torsion prime of H_k(C_P) divides |P|, which is K2421 for |H| = p"
- 自由加群の商は自由とは限らない
- doily/Sylow5 の Z/5 は本物
- 2項長完全列は使えない
relations:
- type: related
  target: K2421
  note: "K2421（局所化分裂定理）は q ∤ |H| で C^H⊗Z[1/q] ≅ C_H⊗Z[1/q] を証明し、H_*(C) が torsion-free なら C_H の torsion の素数支持は |H| の素数に収まると述べる。本項の「生き残るもの」は |H| = p の場合に他ならない。本項はその説明として2項長完全列を使ってはならないことを記録する"
- type: related
  target: K2115
  note: "round 86 の Sylow 行の p-primary 観測と両立する。数値は書き換えない"
- type: depends_on
  target: K2114
  note: "C^P が部分複体であること、作用が符号付きであることを使う。本項の反例は (t-1) が次数写像であること（t d = d t）だけによる"
- type: related
  target: K2461
  note: "K2461 は本項の反例の上に立つのではなく、普遍係数（自由複体に対する標準的な等式）の上に立つ。本項の2項分解は K2461 の根拠ではない"
artifacts:
- role: verifier
  path: research/experiments/w3q-prime-order-coinvariants-20261216/test_census.py
  note: "FixtureTest が最小証人を固定し、test_two_term_decomposition_fails が「2項分解の予測 9 対 実測 1」を回帰として固定する"
- role: source
  path: research/experiments/w3q-prime-order-coinvariants-20261216/census.py
  note: "coker と ker の計算に使う型の道具。2項分解は使わない"
- role: data
  path: research/experiments/w3q-prime-order-coinvariants-20261216/output/census.json
  note: "digest bacbed60。doily/Sylow5 の保存型と本項の反例の数値"
---

# K2460 2項長完全列は使えない

## 成り立つこと

`P = <t>` を位数 `p`（素数）の巡回群、`C` を `P` が作用する自由アーベル群の複体、
`C^P` を固定部分複体、`C_P = C ⊗_{ZP} Z` を余不変複体とする。

- **`H_*(C)` の torsion-free 性は `H_*(C_P)` に継承されない。**
  最小証人 `C = (ZP --N--> ZP)`、`N = Σ t^i`:
  `H_0(C) = H_1(C) = Z^{p−1}`（どちらも自由）だが `C_P = (Z --p--> Z)` なので
  `H_0(C_P) = Z/p`。`p = 3` で `(Z^2, Z^2)` 対 `(Z/3, 0)`。
- 幾何証人: doily の `delta` と `P = Sylow5`。`H_*(C) = (Z, 0, Z^10, 0, 0)` で
  torsion-free、余不変行は次数 1 と 3 に `Z/5`。
- **torsion の素数支持**: `H_*(C)` が torsion-free なら `H_k(C_P)` の torsion の素数は
  `|P|` を割る。これは K2421（`q ∤ |H|` の局所化分裂）で `|H| = p` とした場合。

## 偽であること: 2項分解

次の主張は**偽**:

```
0 -> coker((t-1)_* on H_k(C)) -> H_k(C_P) -> ker(H_(k-1)(C^P) -> H_(k-1)(C)) -> 0
```

最小証人（`p = 3`）の次数1で: 左の項は `coker((t-1)_* on H_1(C)) = Z/3`、
右の項は `ker α_0 = H_0(C^P) = Z/3`。積は位数 9 を予測するが、
実測は `H_1(C_P) = 0`（位数 1）。次数0では 3·1 = 3 で一致するので、
1点だけ見ると通ってしまう。

幾何証人でも独立に壊れる: `doily/delta/Sylow5` の次数3は `Z/5` だが、
`H_3(C) = 0` から `coker β_3 = 0`、`H_2(C^P) = Z^2`（torsion-free）から
`ker α_2 = 0` で、2項分解は 0 を予測する。

## なぜ偽か

`0 → C^P → C --(t−1)--> C → C_P → 0` は**各次数で完全**で、各写像は次数写像である。
しかし4項の次数完全列から出るのは「2本の短完全列
`0 → C^P → C → K → 0` と `0 → K → C → C_P → 0`（`K = im(C → C)`）」であり、
長完全列は `H_*(K)` を経由する。`H_*(C) → H_*(C)` の像が
`H_*(C) → H_*(C_P)` の核に等しいとは限らない。最小証人の次数1がその反例。

正しい対象は `Z` の `ZP` 上の**周期的分解**（微分が `t−1` と `N` の交互）。
2項で打ち切ることが、まさに失敗の中身である。

## 教訓

「自由アーベル群の部分商は自由」は誤り（部分群だけが自由）。この repo の lessons に
既にあったが、長完全列を1本挟んだ時点で効かなくなった。反例は
`test_census.FixtureTest` と `test_two_term_decomposition_fails` に固定してある。

## 謝辞と経緯

本項は当初「2項分解が成り立つ」として `status: proved` で push された。
独立レビュー（subagent）が最小証人と幾何証人の両方で反例を示し、`main` 上で撤回した。
数値（`Z/p` の存在、支持、`(Z,0,Z^10,0,0)`）は変わらない。変わったのは**機構の説明**である。
