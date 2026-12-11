---
id: K2119
title: "8 複体 32 行の鏡の表 — 階数は 32/32 行で一致するが整 torsion は食い違い、しかもその食い違いは死んだ軌道のせいではない（doily/M・Sylow3 は死んだ軌道ゼロで C_H = L なのに、鏡側は torsion 無し・固定側は Z/3）"
kind: computation
status: computed
topics: [verification, geometry]
aliases:
- "rank H_*(L) equals round 86's rank H_*(C^H) on all 32 rows, which is the rank symmetry round 87 could not test"
- "the dead-free rows doily/M under Sylow 3 and W(3,3)/M under Sylow 3 have different integral torsion on the two halves even though C_H = L there"
- "doily/M under Sylow 3 is torsion-free on the coinvariant side and carries Z/3 on the invariant side"
- "W(3,3)/M under Sylow 2 has dim_F2 H_*(L) = [1,0,9,11,4,0,1] against dim_F2 H_*(C^H) = [2,1,2,8,8,0,1]"
- "the dead block is nonzero on 12 of 32 rows and the live-to-dead block on 10, so the E and B identities are vacuous on the rest"
- "階数は 32/32 一致するが torsion は死んだ軌道と無関係に食い違う"
- "死んだ軌道ゼロでも両半分の torsion は一致しない"
relations:
- type: depends_on
  target: K2118
  note: "ブロック分解 A（C = 0）と B（L は自由な商複体、奇数部分は C_H と一致）があって初めて L のホモロジーが計算できる。本項はその数値表"
- type: related
  target: K2113
  note: "round 85 の C^G の torsion（W(3,3)/Δ の Z/3、H(3,4)/Δ の Z/30、H(3,4)/M の Z/6）を不変側の列として引き、鏡側と並べた"
- type: related
  target: K2115
  note: "round 86 の Sylow 格子の行をそのまま不変側に使い、階数対称の照合先とした"
artifacts:
- path: research/experiments/w3q-coinvariant-blocks-20261211/run.py
  role: solver
  note: "32 行の駆動。死→生の消滅・3 関係式・生存数の round 86 との一致・階数対称・奇位数の死んだ軌道の不在・C_H ⊗ F_2 の d^2 をゲートにし、自由複体のホモロジーは素な Smith 標準形と round 84 の崩壊エンジンの二経路で照合する。階数対称のフラグは保存した 2 本の Betti ベクトルから計算する"
- path: research/experiments/w3q-coinvariant-blocks-20261211/output/blocks.json
  role: data
  note: "digest d0d81181b944b74529b72528127d8dbccbf65b3d28a893fc324cc45ce92362ed（計時を除いた内容で固定）。各行に生存/死んだ軌道数、L の整ホモロジー、C^H の丸ごと、4 つの F_2 Betti ベクトル、関係式の欠陥数、E と B の非零成分数"
- path: research/experiments/w3q-coinvariant-blocks-20261211/verify.py
  role: verifier
  note: "成果物だけを読み直す独立検査。死→生 0、階数対称を 2 本の Betti ベクトルから再計算、自由複体 L と C^H の普遍係数 32/32 行ずつ、C_H への同公式の不適用（12 行で負、最小 −36）、ブロックの充填度"
---

# 結果

4 盤（doily, `GQ(2,4)`, `W(3,3)`, `H(3,4)`）× 2 側（`Δ`, `M`）× 4 部分群
（`G`, `Sylow2`, `Sylow3`, `Sylow5`）の 32 行。死んだ軌道は合計 664 個。

| 検査 | 結果 |
|---|---|
| 死→生ブロックの消滅 | 32/32 行 |
| `rank H_*(L) = rank H_*(C^H)` | 32/32 行 |
| 奇位数の行で死んだ軌道を持つもの | 0/16 行 |
| 群全体の走査で生存判定をやり直した行 | 26 行、不一致 0 |
| 自由複体 `L` と `C^H` の普遍係数 | 各 32/32 行 |
| 両半分の mod 2 Betti ベクトルが一致 | 17/32 行（死んだ軌道の無い 16 行を全部含む） |
| 自由複体ホモロジーの二経路一致 | 28/32 行（残り 4 行は素な Smith の上限超え） |

死んだ軌道の無い 16 行は奇位数の 16 行とちょうど一致し、そこで両半分は `F_2` 上
一致する。平均化写像が `|H|` で割るからで、そこでは `|H|` が奇数である。残り 15
行では一致しない。`W(3,3)/M`・Sylow 2 では

    dim_F2 H_*(L)   = [1,0,9,11,4,0,1]      （総和 26）
    dim_F2 H_*(C^H) = [2,1,2,8,8,0,1]      （総和 22）
    dim_F2 H_*(D)   = [0,9,0,3,0,11,0]

で、次数ごとに違う。なおこの行の `rank H_*(L)` は `[1,0,1,0,1,0,1]` であって、
上の `F_2` ベクトルとは別物である（差が 2-torsion。普遍係数で
`t_2 = 8`, `t_3 = 3` と読め、実際 `H_*(L)` の 2-torsion は `(Z/2)^8` と `(Z/2)^3`）。

# 階数は一致する。torsion は一致しない。しかも死んだ軌道のせいではない

これが本項の中心的な訂正である。`doily/M`・Sylow 3 は**死んだ軌道を 1 つも持たない**
ので `D = 0`、`C_H = L` が恒等的に成り立つ。それでも

    H_*(C_H) = H_*(L) は torsion 無し、  H_*(C^H) は Z/3 を持つ。

`W(3,3)/M`・Sylow 3 も同様に死んだ軌道ゼロで、鏡側 `7 × Z/3` に対し固定側は
`Z/9 ⊕ 7 × Z/3`。つまり**不変複体と余不変複体の整 torsion は本当に別物で、死んだ
軌道はその説明ではない**。死んだ軌道が説明するのは `Z/2` 和因子、mod 2 の食い違い、
そして普遍係数の破綻である。

| 盤 / 側 / `H` | 死んだ軌道 | `H_*(L)` の torsion | `H_*(C^H)` の torsion |
|---|---|---|---|
| `doily/M/Sylow3` | 無し | 無し | `Z/3` |
| `W(3,3)/M/Sylow3` | 無し | `7 × Z/3` | `Z/9 ⊕ 7 × Z/3` |
| `W(3,3)/Δ/G` | 有り | `Z/12` | `Z/3` |
| `H(3,4)/Δ/G` | 有り | `Z/18` | `Z/30` |
| `H(3,4)/M/G` | 有り | `Z/9` | `Z/6` |

round 85 が報告した `W(3,3)/Δ` の `Z/3` には、鏡側に `Z/12` が対応する。両者が
一致する理由はどこにも無い——別の複体である。一致が定理なのは階数（K2118 B）と、
`|H|` を割らない素数での局所化だけであり、後者は平均化写像が `|H|` で割れることから
出る（K2116 B の証明）。**この格子ではそれを試せていない**：現れる群の位数
720, 25920, 51840, 16, 64, 128, 9, 81, 5 はどれも 2, 3, 5 で割り切れ、`|H|` を
割らない素数が現れる行が無い。

なお `f2L` と `f2CH` が一致する行は死んだ軌道を持つ 16 行のうち 1 行だけ
（`doily/M/G`）である。「死んだ軌道が無い ⇒ mod 2 で一致」は定理だが、その逆は
観測にすぎない。

# 死んだ複体 `D` と、空虚でない行

`D` は `Z/2` のみから成る複体で、32 行のうち 14 行で mod 2 ホモロジーが非自明。
ただし `E` が非零なのは 12 行だけで、`W(3,3)` の死んだ軌道を持つ 4 行は `E ≡ 0`
——そこでは `D` は 27 個の自明な `Z/2` の直和であり、`H_*(D) = D` は当たり前で
「可縮から遠い」とは言えない。`E` が実際に働く行の方が情報を持つ。`L` と `D` を
結ぶ `B` が非零なのは 10 行で、鎖写像性（K2118 C の第 3 式）が内容を持つのは
その 10 行までである。

# 限界

- 生存判定は係数伝播で行っており厳密だが、群全体での再判定は `|H| ≤ 4096` の
  26 行でしか行えていない。
- `H_*(C_H)` の整ホモロジーは直接には計算していない。階数は `L` から定理で、
  mod 2 Betti 数は `C_H ⊗ F_2` から直接。`C_H` の整 torsion は主張しない。
  死んだ軌道の無い行では `C_H = L` なので、そこでだけは `C_H` の整ホモロジーが
  分かっている。
- 自由複体ホモロジーの二経路照合は 28/32 行。残り 4 行は崩壊エンジンの単独経路。
- 上の torsion の表は 1 つの格子についての観測であり、どの盤がどの素数を出すかの
  規則ではない。
- `W(3,4)`, `H(3,9)`, `q ≥ 8` は従来どおり未着手。
