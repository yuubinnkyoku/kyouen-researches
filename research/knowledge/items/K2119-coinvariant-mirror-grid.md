---
id: K2119
title: "8 複体 32 行の鏡の完全な表 — 階数は 32/32 行で一致するが torsion は一致せず（W(3,3)/Δ の Z/3 に対し鏡側は Z/12）、mod 2 の Betti 数は死んだ軌道を持つ 15 行で割れる"
kind: computation
status: computed
topics: [verification, geometry]
aliases:
- "rank H_*(L) equals round 86's rank H_*(C^H) on all 32 rows, which is the rank symmetry round 87 could not test"
- "W(3,3)/delta with its whole group has Z/12 on the coinvariant side against Z/3 on the invariant side"
- "the mod-2 Betti vectors of the two halves agree on all 16 dead-free rows and differ on 15 of the 16 rows that have a dead orbit"
- "W(3,3)/M under Sylow 2 has dim_F2 H_*(L) = [1,0,1,0,1,0,1] against dim_F2 H_*(C^H) = [2,1,2,8,8,0,1]"
- "the dead complex has nonzero mod-2 homology on 14 of the 32 rows"
- "階数は 32/32 一致するが torsion は一致しない"
- "W(3,3)/Δ/G の鏡側は Z/12、固定側は Z/3"
- "mod 2 の Betti 数は死んだ軌道の有無で割れる"
relations:
- type: depends_on
  target: K2118
  note: "ブロック分解 A（C = 0）と B（L は自由な商複体）があって初めて L のホモロジーが計算できる。本項はその数値表"
- type: related
  target: K2113
  note: "round 85 の C^G の torsion（W(3,3)/Δ の Z/3、H(3,4)/Δ の Z/30、H(3,4)/M の Z/6）を不変側の列として引き、鏡側と並べた"
- type: related
  target: K2115
  note: "round 86 の Sylow 格子の行をそのまま不変側に使い、階数対称の照合先とした"
artifacts:
- path: research/experiments/w3q-coinvariant-blocks-20261211/run.py
  role: solver
  note: "32 行の駆動。死→生の消滅・3 関係式・生存数の round 86 との一致・階数対称・奇位数の死んだ軌道の不在・C_H ⊗ F_2 の d^2 をゲートにし、自由複体のホモロジーは素な Smith 標準形と round 84 の崩壊エンジンの二経路で照合する"
- path: research/experiments/w3q-coinvariant-blocks-20261211/output/blocks.json
  role: data
  note: "digest d5e264563bc04eb5af660421fce0fd4cb25dcd88a635bf81285cd5575ea49ba3（計時を除いた内容で固定）。各行に生存/死んだ軌道数、L の整ホモロジー、C^H の丸ごと、4 つの F_2 Betti ベクトル、関係式の欠陥数"
- path: research/experiments/w3q-coinvariant-blocks-20261211/verify.py
  role: verifier
  note: "成果物だけを読み直す独立検査。死→生 0、階数対称 32/32、自由複体 L と C^H の普遍係数 32/32 行ずつ、C_H への同公式の不適用（12 行で負、最小 −36）を記録"
---

# 結果

4 盤（doily, `GQ(2,4)`, `W(3,3)`, `H(3,4)`）× 2 側（`Δ`, `M`）× 4 部分群
（`G`, `Sylow2`, `Sylow3`, `Sylow5`）の 32 行。死んだ軌道は合計 664 個。

| 検査 | 結果 |
|---|---|
| 死→生ブロックの消滅 | 32/32 行 |
| 階数対称 `rank H_*(L) = rank H_*(C^H)` | 32/32 行 |
| 3 つの関係式 | 32/32 行 |
| 奇位数の行で死んだ軌道を持つもの | 0/16 行 |
| 群全体の走査で生存判定をやり直した行 | 26 行、不一致 0 |
| 自由複体 `L` と `C^H` の普遍係数 | 各 32/32 行 |
| 両半分の mod 2 Betti ベクトルが一致 | 17/32 行（死んだ軌道の無い 16 行を全部含む） |

死んだ軌道の無い 16 行は奇位数の 16 行とちょうど一致し、そこで両半分は `F_2` 上
一致する。平均化写像が `|H|` で割るからで、そこでは `|H|` が奇数である。残り 15
行では一致しない。`W(3,3)/M`・Sylow 2 では

    dim_F2 H_*(L)   = [1,0,1,0,1,0,1]
    dim_F2 H_*(C^H) = [2,1,2,8,8,0,1]

で、次元の総数からして違う。

# torsion は一致しない

階数は一致するが整 torsion は一致せず、これが本項の最も鋭い事実である。

| 盤 / 側 / `H` | `H_*(L)` の torsion | round 85–86 の `H_*(C^H)` の torsion |
|---|---|---|
| `W(3,3)/Δ/G` | `Z/12` | `Z/3` |
| `H(3,4)/Δ/G` | `Z/18` | `Z/30` |
| `H(3,4)/M/G` | `Z/9` | `Z/6` |

すなわち round 85 が報告した `W(3,3)/Δ` の `Z/3` には、鏡側に `Z/4` が同伴して
いる。固定複体の指標では見えない。両者が一致する理由はどこにも無い——別の複体で
あり、一致が定理なのは階数と、`|H|` を割らない素数での局所化だけである（K2118 B）。

なお `f2L` と `f2CH` が一致する行が 1 行だけ死んだ軌道を持つのに一致している
（`H(3,4)/Δ/G`）。つまり「死んだ軌道が無い ⇒ mod 2 で一致」は定理だが、その逆は
観測にすぎない。

# 死んだ複体 `D`

`D` は `Z/2` のみから成る複体で、32 行のうち 14 行で mod 2 ホモロジーが非自明。
`W(3,3)/M`・Sylow 2 では `dim_F2 H_*(D) = [0,9,0,3,0,11,0]` で、死んだ軌道が作る
複体は可縮からはほど遠い。`L` と `D` を結ぶ `B` の鎖写像性（K2118 C の第 3 式）が
両者を噛み合わせている。

# 限界

- 生存判定は係数伝播で行っており厳密だが、群全体での再判定は `|H| ≤ 4096` の
  26 行でしか行えていない。
- `H_*(C_H)` の整ホモロジーは直接には計算していない。階数は `L` から定理で、
  mod 2 Betti 数は `C_H ⊗ F_2` から直接。`C_H` の整 torsion は主張しない。
- 上の `Z/12`, `Z/18`, `Z/9` は 1 つの格子についての観測であり、どの盤がどの素数を
  出すかの規則ではない。
- `W(3,4)`, `H(3,9)`, `q ≥ 8` は従来どおり未着手。
