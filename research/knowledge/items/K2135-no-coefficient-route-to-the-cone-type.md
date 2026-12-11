---
id: K2135
title: "C_H は自由加群の複体ではないので、係数の技法（Bockstein・Tor・普遍係数・mod 4・mod 2^r）では積分ホモロジーの型を読めない。死軌道をもつ 16 行すべてで鎖加群が (Z/2)^dead を含み、積分の答えがある 90 次数のうち 28 次数で普遍係数の公式が実際に破れる"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "every chain module of C_H is Z^(live) + (Z/2)^(dead), and dead is nonzero on exactly the sixteen rows with dead orbits, so Tor_1(C_k, F_2) = C_k[2] is nonzero"
- "the coefficient sequence 0 -> C_k (+) A -> C_k (+) B -> C_k (+) F_2 -> 0 is exact only when Tor_1(C_k, F_2) = 0, so for A torsion-free it fails on every degree with dead chains; the long exact sequence in homology is therefore unavailable"
- "the same failure covers the integral Bockstein (0 -> Z --2--> Z -> F_2), mod 4, mod 2^r, the Tor formula and the hyperhomology spectral sequence; round 90's retraction and round 93's 'integer kernel of a residue block' are the same obstruction"
- "measured: on the 90 degrees with an integral answer the universal coefficient formula dim H_k(C;F_2) = rank H_k + N_k + N_(k-1) fails on 28, with deviation from -11 to +8; 6 degrees fail upward and 22 downward, and six of the sixteen rows contain both signs"
- "the smallest witness is C = [Z/2 --0--> Z/2]: H_1 = H_0 = Z/2 so the formula predicts 2, while dim H_1(C;F_2) = 1"
- "consequence: round 92's prescription to redo the cone numbers with mod 4 is impossible, and round 93's exponent bound P4 is the sharpest statement structural input can give; the invariant factors require chain-level lattice algebra"
- 係数の技法は使えない
- 普遍係数の破れ 28 次数
- 最小の反例
relations:
- type: depends_on
  target: K2130
  note: "C_H = Cone(B) の鎖加群が Z^(live) + (Z/2)^(dead) であるという模型を使う"
- type: supports
  target: K2133
  note: "係数で読めないからこそ、拡大の分裂という構造だけが位数 4 を判定できる。K2133 の必要性を与える"
- type: refutes
  target: K2132
  note: "round 92 が次段階として残した mod 4 の処方を、実行可能性ではなく原理の面で不可能とする"
- type: depends_on
  target: K2126
  note: "同じ非射影性が round 90 の hyperhomology 撤回の原因だった。ここでは 2-torsion という具体的な形で現れる"
artifacts:
- path: research/experiments/w3q-type-obstruction-20261211/obstruct.py
  role: solver
  note: "census と定理 A の判定。degree_census は直前次数の H(C_H) の torsion を Tor 項に取る（H(L) の側ではない）"
- path: research/experiments/w3q-type-obstruction-20261211/output/obstruction.json
  role: data
  note: "16 行 90 次数の census。digest 3be1fde37f5809d3658eba209679a1d9a17df9db50840a7371abc9dbf86e1811"
- path: research/experiments/w3q-type-obstruction-20261211/verify.py
  role: verifier
  note: "盤から全数を再計算し、分裂判定は別の消去順（最小の自由変数を pivot）で解き直す。破れ 0"
- path: research/experiments/w3q-type-obstruction-20261211/test_obstruct.py
  role: verifier
  note: "22 個の対照。定理 A の 2 項複体の証人と、分裂しえない合成記録を含む"
---

## 主張

`C_H` の鎖加群はすべて `Z^(live_k) (+) (Z/2)^(dead_k)` の形で、`dead_k > 0` となる次数は
死軌道をもつ 16 行にちょうど限る（残り 16 行は `D = 0` で `C_H = L`、自由）。

`dead_k > 0` なら `Tor_1(C_k, F_2) = C_k[2] != 0` である。`A` が torsion-free の係数完全列
`0 -> A -> B -> F_2 -> 0` を `C_k` でテンソルすると

    Tor_1(C_k, F_2) -> C_k (+) A -> C_k (+) B -> C_k (+) F_2 -> 0

が得られ、左端が非零なので `0 -> C_k(+)A -> C_k(+)B -> C_k(+)F_2 -> 0` は完全でない。
したがってホモロジーの長完全列が存在せず、Bockstein も普遍係数の公式も使えない。

これは特定の係数環の話ではない。`0 -> Z --2--> Z -> F_2` では `Z/2` 上の `·2` が零写像で
あることが同じ破れを与え、`Z -> Z -> Z/2^r`、`0 -> F_2 -> Z/4 -> F_2` も同じである。
`Tor` 公式と hyperhomology も同じ非射影性の言い換えで、round 90 の撤回（`K2126`）と
round 93 の「剩余ブロックの整数核は何の核でもない」は同一の障害の別の現れである。

結論として、錐の列から言える最良の構造的言明は round 93 の指数上界 `P4`（`K2132`）であり、
不変因子（型）は鎖の格子演算を経なければ得られない。

## 測定

積分の答えがある 90 次数で、公式

    dim H_k(C; F_2) = rank H_k + N_k + N_(k-1)

（`N` は 2 冪の不変因子の個数）を実際に評価した。

| 量 | 値 |
| --- | --- |
| 公式が破れる次数 | 90 中 28 |
| 偏差の最大（正） | +8 |
| 偏差の最小（負） | -11 |
| 上に外れる次数 | 6 |
| 下に外れる次数 | 22 |

両方向に外れることが重要である。片方向だけなら既知の形の補正項で直せるが、16 行のうち
6 行は同一行の中に両符号の偏差をもつ。自然な補正の候補は 2 つ試して両方棄却した。

| 候補 | 結果 |
| --- | --- |
| `dev = -dim H_(k-1)(D;F_2)`（複体として分裂した場合に一致するはず） | 90 中 78 で成立。偶然であって恒等式ではない |
| 公式が成り立つ次数 = 次数ごとに `H_k(C_H) = H_k(L) (+) H_k(D)` となる次数 | 90 中 58 |

どちらも結果としては報告しない。自然な推測であり、そして誤りであるという記録である。

最小の証人は 2 項複体 `C = [Z/2 --0--> Z/2]` で、`H_1 = H_0 = Z/2` なので公式は次数 1 で
`0 + 1 + 1 = 2` を予言するが、mod 2 の複体から直接計算した `dim H_1(C; F_2)` は 1 である。

## 限界

- 測定は「公式が破れる」ことの証明であって、破れの大きさを与える公式ではない。`dev` を
  `dead_k` や `dim H_k(D;F_2)` から予測する規則は見つかっていない。
- `C_H` が自由複体でないことは `D` の鎖加群が elementary であること（`K2130`）から従う。
  `D` の存在しない 16 行では公式は定理であり、破れは 0 である。
- したがって本項目は「係数で読めない」ことの証明であって、「鎖の格子演算で読める」ことの
  構成ではない。後者は `K2137` が一部の行で、残りは未解決である。
