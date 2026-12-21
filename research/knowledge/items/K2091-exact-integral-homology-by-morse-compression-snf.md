---
id: K2091
title: "有限複体の整数 homology は Morse 圧縮複体の Smith 標準形で素数走査なしに確定できる。H_p = Z^β_p + Σ_{D_{p+1} の d>1} Z/d、β_p = c_p − rank D_p − rank D_{p+1}。F_p rank は Z と Z/p を区別しないので、従来の『p ≤ 97 で torsion なし』は群の主張ではなかった。RP² が Z/2、RP²∨S¹ が Z+Z/2 を返す control で手法の感度を固定する"
kind: method
status: active
topics: [verification, geometry]
aliases:
- "exact integral homology by Morse compression plus Smith normal form"
- "the prime scan is unnecessary: read the invariant factors instead"
- "Morse 圧縮 + SNF で整数 homology を確定する"
- "F_p rank による torsion 判定の限界"
relations:
- type: depends_on
  target: K2010
  note: "圧縮 differential の Schur 符号。符号を落とすと ∂² ≠ 0 になり、SNF の入力自体が壊れる"
- type: depends_on
  target: K2011
  note: "Morse 圧縮複体と係数体ごとの Betti。本項は同じ圧縮複体を rank ではなく不変因子で読む"
- type: related
  target: K2060
  note: "F_p rank を p ∈ {2,3,5,7} で比べた較正（RP² が F₂ で (0,1,1)、F₃ で (0,0,0)）。本項の RP² は群として Z/2 を返す。rank の一致は群の一致ではない"
- type: supports
  target: K2090
  note: "9 型のリンクの整数 homology をこの方式で確定させた"
artifacts:
- path: research/experiments/w33-link-spheres-20261211/exact.py
  role: solver
  note: "invariant_factors: 残りの小行列の最小非零成分を pivot にし、余りつき除算で行・列を掃き、pivot が残りのブロックを割るまで繰り返す。rank（Q 上の消去）も同梱"
- path: research/experiments/w33-link-spheres-20261211/run.py
  role: solver
  note: "control 8 個と 9 型のリンクを同じ pipeline にかけ、critical vector・pairs・drops・f-vector とともに artifact に書く"
- path: research/experiments/w33-link-spheres-20261211/test_sphere.py
  role: verifier
  note: "17 tests。SNF は diag(2,3)→[1,6]、[[0,2],[2,0]]→[2,2]、det=−8 の [[2,4],[6,8]]→[2,4]、零行列→[]、単位行列→[1,1]。閉路検出は三角形の境界を 3 対で組むと閉 V-path になること、quota 恒等式 p₁=3・p₂=3、Euler 障害で単一 critical cell が 2 球面を証明できないことを固定する"
---

## 方式

 `X` を有限複体、`D_p` を acyclic な離散 Morse matching から作った圧縮
differential（K2010 の V-path 漸化式、Schur 符号）とする。critical cell 数を `c_p`、
`D_p` の不変因子を `d_1 | d_2 | …` とすると

    H_p(X;Z) = Z^{β_p} ⊕ (⊕_{d>1, d | 不変因子 of D_{p+1}} Z/d),
    β_p = c_p − rank D_p − rank D_{p+1}.

torsion が `D_{p+1}` からしか来ないのは `H_p = ker D_p / im D_{p+1}` の torsion が
`coker D_{p+1}` の torsion に等しいため。素数は式に現れないので、取りこぼしようがない。

## なぜ rank では足りないか

 `F_p` 係数の Betti 数は

    β_i(F_p) = β_i(Z) + t_i(p) + t_{i−1}(p)

で、自由加群 `Z` と `Z/p` が同じ寄与をする。したがって「p ≤ 97 のすべてで球面の Betti」
は「整数で球面の homology」を含意しない。K2011 は Q 上の rank と p ∈ {2,3,5,7,11} の
一致まで、K2061 は 25 素数まで進んだが、どちらも群の主張ではなかった。本方式は
`Z/2` を `(β, torsion) = (0, [2])` として直接返す。

## 較正

| 複体 | f-vector | critical | `H_*` |
|:--|:--|:--|:--|
| `C₄` / `C₅` | (4,4) / (5,5) | (1,1) | `Z`, `Z` |
| ∂Δ³ / 八面体 | (4,6,4) / (6,12,8) | (2,1,1) | `Z`, 0, `Z` |
| 16-cell | (8,24,32,16) | (1,4,4,1) | `Z`, 0, 0, `Z` |
| torus | (7,21,13) | (1,2,0) | `Z`, `Z²` |
| `RP²` | (6,15,10) | (1,1,1) | `Z`, `Z/2` |
| `RP² ∨ S¹` | (8,18,10) | (1,2,1) | `Z`, `Z + Z/2` |

 `RP² ∨ S¹` は自由部分と torsion が同時に立つ例で、`Z + Z/2` を 1 行で返せたときに
はじめて「両方を読めている」と言える。

## 限界

- 入力は acyclic matching。貪欲 matching は閉 V-path を作るので、閉路を 1 対ずつ落として
  修復する（落とすと critical cell が増えるだけで、閉路は増えない）。修復後の圧縮率は
  matching の質に依存する。
- コストは SNF の大きさで決まる。本実装は gcd 消去の素朴版で、342 × 199 は 6 s だが
  盤面（39,964 faces、K2011 の matching で 1,132 cells）は本ラウンドの時間内に終わらない。
- 「perfect matching が存在しない」は主張しない。探索は正整数方向にしか使っていない
  （K2090 の限界を参照）。
