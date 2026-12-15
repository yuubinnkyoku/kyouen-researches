---
id: K2460
title: "素数位数巡回群の余不変複体: 長完全列 0→C^P→C→C→C_P→0 が与える2項分解 — H_*(C) が torsion-free でも H_*(C_P) は torsion を持ちうる（自由加群の商は自由とは限らない）。最小証人は R --N--> R（H_* は自由、C_P は Z/p）、幾何証人は doily/Sylow5 の Z/5"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "for a cyclic group P = <t> the sequence 0 -> C^P -> C --(t-1)--> C -> C_P -> 0 is exact, so H_k(C_P) sits in 0 -> coker((t-1)_*) -> H_k(C_P) -> ker(H_(k-1)(C^P) -> H_(k-1)(C)) -> 0"
- "H_*(C) torsion-free does not imply H_*(C_P) torsion-free; the naive argument fails because a quotient of a free abelian group need not be free, only a subgroup is"
- "minimal witness: C = (ZP --N--> ZP) with N = sum t^i has H_* = Z^(p-1) in degrees 1 and 0 (free) while C_P = (Z --p--> Z) has H_0 = Z/p"
- "geometric witness: the doily delta with P = Sylow5 has H_* = (Z, 0, Z^10, 0, 0), torsion-free, while its coinvariant row has Z/5 in degrees 1 and 3"
- "|tor H_k(C_P)| = |tor coker((t-1)_* on H_k(C))| * |tor ker(H_(k-1)(C^P) -> H_(k-1)(C))|, and when H_*(C) is torsion-free every torsion prime of H_k(C_P) divides p"
- 素数位数の巡回群でも余不変複体は torsion を持ちうる
- 自由加群の商は自由とは限らない
- doily/Sylow5 の Z/5 は本物
relations:
- type: extends
  target: K2421
  note: "round 101 は rank H_*(C^H) = rank H_*(C_H) を証明した。本項はその相棒で、階数だけでなく torsion がどこから来るかを言う: H_*(C_H) は coker((t-1)_*) と ker(alpha) の拡大である。K2421 の系(iii)（H_*(C) が torsion-free なら torsion の素数支持は |H| の素数）は本項の分解と両立し、|P| が素数のとき支持は {p} に落ちる"
- type: related
  target: K2115
  note: "round 86 の Sylow 行の p-primary 観測を、位数素数に限れば長完全列の2項から読む。数値は書き換えない"
- type: depends_on
  target: K2114
  note: "C^P が部分複体であること、作用が符号付きであることを使う。本項の証明は (t-1) が次数写像であること（t d = d t）と、0 -> C^P -> C -> C -> C_P -> 0 の次数ごとの完全性だけによる"
- type: related
  target: K2118
  note: "K2118 は L の階数と C^H の階数を比べた。本項は C_H 側の torsion の出所を与える。L を経由しない"
artifacts:
- role: source
  path: research/experiments/w3q-prime-order-coinvariants-20261216/census.py
  note: "recursion と型の数え上げ"
- role: verifier
  path: research/experiments/w3q-prime-order-coinvariants-20261216/test_census.py
  note: "13 テスト。2つの証人（R --N--> R と doily/Sylow5 の保存値）を固定し、自由加群の商が自由でない例 coker(Z --3--> Z) も持つ"
- role: data
  path: research/experiments/w3q-prime-order-coinvariants-20261216/output/census.json
  note: "digest bacbed60。failures 0"
---

# K2460 素数位数巡回群の余不変複体

## 命題

`P = <t>` を位数 `p` の巡回群、`C` を `P` が作用する自由アーベル群の複体、
`C^P` を固定部分複体、`C_P = C ⊗_{ZP} Z` を余不変複体（round 88 の `C_H`）とする。

1. 複体の短完全列 `0 → C^P → C --(t−1)--> C → C_P → 0` は各次数で完全である。
   よって長完全列があり、`β_k = (t−1)_* : H_k(C) → H_k(C)`、
   `α_k : H_k(C^P) → H_k(C)` として
   `0 → coker β_k → H_k(C_P) → ker α_{k−1} → 0` が完全。
2. したがって `|tor H_k(C_P)| = |tor coker β_k| · |tor ker α_{k−1}|`。
3. `H_*(C)` が torsion-free なら、`H_k(C_P)` の torsion の素数はすべて `p` を割る。

## 何が偽か

「`H_*(C)` が torsion-free なら `H_*(C_P)` も torsion-free」は**偽**。
自然な議論は (1) の両端が自由アーベル群の部分商だから自由、と言うが、
**自由アーベル群の商は自由とは限らない**（部分群だけが自由）。`coker(Z --p--> Z) = Z/p`。

最小証人: `C = (ZP --N--> ZP)`、`N = Σ t^i`。
`H_0(C) = coker N = Z^{p−1}`、`H_1(C) = ker N = Z^{p−1}` でどちらも自由。
一方 `C_P = (Z --p--> Z)`（余不変上で `N` は `p` 倍）なので `H_0(C_P) = Z/p`。
`test_census.FixtureTest` が固定している。

幾何証人: doily の `delta` と `P = Sylow5`。複体 `C` の整係数ホモロジーは
`(Z, 0, Z^10, 0, 0)`（torsion-free）だが、余不変行は次数 1 と 3 に `Z/5` を持つ
（round 101 の保存値と `probe.py` の独立計算が一致）。

## 含意

- `Sylow5` の `Z/5` は計算機の産物ではない。round 101 が「予算外」とした4行にも
  本物の torsion がある。
- 逆向きに、`|P|` が素数で `H_*(C)` が torsion-free なら、`H_k(C_P)` の torsion は
  `{p}` のみ。round 101 の支持ゲート 184/184 はこれを裏づける。
- `coker β_k = H_k(C)/(t−1)H_k(C)` は**格子**（`H_k(C) ≅ Z^{r_k}`）の商なので
  有限部分は `p`-冪。その指数的な細部は K2461 の予想の側にある。

## 注意

(3) は `H_*(C)` の torsion-free 性を使う。一般の複体では `q ≠ p` の torsion が
そのまま `C_P` に流れる（例: 自明作用の `Z/q`）。
`p` が素数でない場合（`Sylow3` の位数 81、`Sylow2` の位数 64/128）は
2項分解が使えず、本項は何も言わない — `Z/9` と `Z/4` はその領域で実際に出ている。
