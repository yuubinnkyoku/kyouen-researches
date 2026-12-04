# Q9.1 の厳密求解（q=3, q=5 決着 / q=7 挑戦）

`W(3,q)` の m-ovoid（各等方直線がちょうど m 点）を 3 方式で厳密に解く。

| 方式 | 実装 | 用途 |
|---|---|---|
| `ilp` | HiGHS（`scipy.optimize.milp`）で `A x = m·1`, x ∈ {0,1} | 一般 q の可否判定 |
| `dfs` | 固定した spread の横断を DFS、残りの直線で伝播 | 解の発見・ノード数の実測 |
| `brute` | spread 横断を混合基数で**完全全列挙**（伝播も枝刈りもしない） | q=3 の UNSAT 証明 |

spread（q²+1 本の互いに素な等方直線による点の分割）を固定すると、m-ovoid は各直線と
ちょうど m 点で交わる（K1652 の損失なし分解）。したがって横断を尽くせば m-ovoid を尽くす。
`brute` の完全性が q=3 の UNSAT の根拠になる。

## 結果（q=3, q=5 決着）

```
q=3 m=1: 1,048,576/1,048,576 横断 -> 0 個        ILP infeasible (0.34 s)
q=3 m=2: 60,466,176/60,466,176 横断 -> 432 個    ILP/DFS が 20 点解
q=3 m=3: 1,048,576/1,048,576 横断 -> 0 個        DFS 17 ノード完走, ILP infeasible
q=5 m=1:                                        ILP infeasible (8.6 s)
q=5 m=2:                                        ILP 52 点解
q=5 m=3:                                        ILP 78 点解 / DFS 78 点解（独立）
q=7 m=3:                                        ILP 930.6 s で時間切れ（実行可能解なし）
                                                DFS 600 s, 271,697 ノード, 解なし, 最深 389/400
q=7 m=4:                                        ILP が 200 点解（344.5 s, gap 0.164）— 較正
```

**W(3,3) に 3-ovoid は存在しない（完全全列挙による証明）**、**W(3,5) には存在する（明示解）**。
q=3 の 2-ovoid はちょうど 432 個。

## 検算

```sh
python verify.py                       # output/*.json の解を独立検算
python verify.py --unsat 3 1 3         # q=3 を伝播なしの再帰で完全再列挙（UNSAT の独立確認）
```

検算項目（すべて整数演算、数値固有分解を使わない）:
1. x ∈ {0,1} かつ |S| = m(q²+1)
2. 全等方直線の荷重がちょうど m
3. `u = (q+1)x − m·1` が `B u = −(q+1) u` を満たす（⇔ `x − (m/(q+1))1 ∈ V_s`、K1660）
4. `p^⊥` 交点数の二値（`1+(q+1)(m−1)` / `m(q+1)`）

## 実行例

```sh
python q91_search.py --q 3 --m 3 --method brute          # 約 2 秒
python q91_search.py --q 5 --m 3 --method ilp --limit 300
python q91_search.py --q 5 --m 3 --method dfs --limit 300 --seed 1
python q91_search.py --q 7 --m 3 --method ilp --limit 900   # 未決（K1661 の実測参照）
```
