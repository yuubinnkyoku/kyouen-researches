# W(3,5) の 28 点ブロッキング集合の非存在（τ = 29 の決定）

2026-12-02。`w35-close-k1-tau-20261201` で τ(W(3,5)) ∈ {28,29}, K(5) ∈ {127,128} まで
絞ったのを受け、28 点ブロッキング集合の存在・非存在を決着させる試み。

## 盤

`research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt`
（先頭 2 整数 `156 156`、続いて 156 行 × 6 点番号）。

W(3,5) = GQ(5,5): 156 点、156 直線、各直線 6 点、各点 6 直線、共線グラフ srg(156,30,4,6)。

## 既知（この実験の入力）

- τ ≥ 28: 27 点は不可能（HiGHS の厳密 infeasible + 組合せ的縮約、`w35-close-k1-tau-20261201/independent_tau`）。
  文献では Klein–Metsch 2005 Thm 1.3 が q=5 で ≥ 28 を与える。
- τ ≤ 29: 明示的 witness W29（直線ヒストグラム {1:145, 2:5, 3:5, 4:1}）。
- よって τ ∈ {28,29}、K(5) ∈ {127,128}。

## この実験の新しい構造的知見

1. **spread による完全還元**。spread（26 本の互いに交わらない直線で 156 点を分割）が存在する
   （`spread_exists.py`、および `independent_struct`）。任意の spread S に対し、ブロッキング集合 C
   （|C|=28）は各類 L_i と交わり、Σ|C∩L_i| = 28 なので C = T ∪ {e1,e2}、T は横断（各類から 1 点）。
   → **28 点の完全探索 = 12090 個の extra 対 × 横断 CSP**。これは C(156,28) の完全列挙より
   はるかに小さい。
2. **各直線は高々 3 点**。spread S に対し Σ_{L∈S}(|C∩L|−1) = 28−26 = 2、各項 ≥ 0 より
   各 spread 直線は高々 3 点。全ての直線はある spread に属するので、28 点集合では
   **どの直線も C を 4 点以上含まない**。
3. **spread の類の間の共線は完全マッチング**。i ≠ j に対し、L_i の各点は L_j のちょうど 1 点と
   共線で、それは全単射。
4. **29 点 witness の正体 = 「二重鉛筆」**。共線な 2 点 x=77, y=146（いずれも C ∉）、直線 xy に 4 点、
   x を通る他の 5 直線に各 2 点、y を通る他の 5 直線に各 3 点、合計 4+10+15 = 29。
   一般 q では (q−1) + q(q−1)/2 + q(q+1)/2 = q²+q−1。

## 走査

| ディレクトリ | 手法 | 内容 |
|---|---|---|
| `independent_sat/` | SAT（python-sat / CaDiCaL） | 12090 extra 対の完全 sweep |
| `independent_dfs/` | C の完全 DFS | 横断 DFS（E_T ≤ 16 枝刈り + 被覆伝播） |
| `independent_mip/` | HiGHS MIP | 「各直線 ≤ 3」+ 対バイナリ E ≤ 18 を足した強化モデル |
| `independent_pencil_ilp/` | HiGHS MIP | 二重鉛筆（perp(x) ∪ perp(y)）内の最小ブロッキング集合 |
| `independent_pencil/` | 構成 + 証明 | 二重鉛筆の一般 q 構成とその計数 |
| `independent_struct/` | 独立検証 | spread 数、完全マッチング、E ≤ 18、witness 構造 |
| `independent_census/` | SAT | K=27 の制御、29 点集合の census |
| `independent_lit/` | 文献 | τ(W(3,q)) の既知値、Klein–Metsch / Govaerts |

## 主要な数値

- spread 数（全数）: `independent_struct`
- 二重鉛筆内の最小ブロッキング集合: 共線対で **29**（28 は infeasible）、非共線対で **30**。
  したがって W29 は二重鉛筆内で最小。
- 28 点の完全探索: `independent_sat` / `independent_dfs` の結果を参照。
