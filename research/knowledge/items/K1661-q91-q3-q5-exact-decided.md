---
id: K1661
title: "Q9.1 の q=3, q=5 を厳密求解で決着: W(3,3) に 3-ovoid は存在せず（スプレッド横断 4^10 = 1,048,576 の完全全列挙で 0 個、独立実装・ILP・DFS の三方式が一致）、W(3,5) には存在し（ILP と DFS が独立に 78 点解を発見、5 項目の整数検算に合格）、W(3,3) の 2-ovoid はちょうど 432 個 — q=7 は ILP 930 秒で実行可能解すら出ず、DFS 10^87 空間で未決"
kind: proposition
status: proved
topics: [geometry, maximum-safe, verification, search-methods]
aliases:
- Q9.1 is decided at q=3 (no 3-ovoid) and q=5 (a 3-ovoid exists)
- W(3,3) has no 3-ovoid
- W(3,3) has exactly 432 2-ovoids
- W(3,5) has a 3-ovoid of 78 points
- spread transversal enumeration of m-ovoids is complete
- exact search for m-ovoids of W(3,q) with HiGHS, DFS and brute force
relations:
- type: depends_on
  target: K1652
  note: "spread 分解が損失なし（m-ovoid は各 spread 直線とちょうど m 点で交わる）ことを使う。これが『横断の完全全列挙 = m-ovoid の完全全列挙』の根拠"
- type: depends_on
  target: K1660
  note: "検算に使う x − (m/(q+1))·1 ∈ V_s の同値（(q+1)x − m·1 が −(q+1) 固有ベクトル）を整数演算で検査する"
- type: related
  target: K1655
  note: "K1655 は q=7, m=3 に対して自然な 3 経路が盲目だと示した。本項は同じ問題を q=3, q=5 で厳密求解して決着させ、q=7 でその探索がどこで止まるかを実測する"
- type: related
  target: K1642
  note: "q=3 の m=1 と m=3 が同時に不可能、m=2 が存在するという結果は、m-ovoid のサイズ集合が補集合 m ↦ q+1−m で閉じるという K1642 の構造と一致する（q=3 では 1 と 3 が対、2 が自己対）"
artifacts:
- path: research/experiments/w37-3ovoid-search-20261205/q91_search.py
  role: solver
  note: "3 方式: HiGHS の 0/1 整数計画 (ilp)、spread 横断の DFS + 伝播 (dfs)、混合基数による完全全列挙 (brute)"
- path: research/experiments/w37-3ovoid-search-20261205/verify.py
  role: verifier
  note: "解の独立検算（0/1・全直線荷重・(q+1)x−m·1 の固有ベクトル性・p^⊥ 交点数）と、UNSAT 側の独立な完全全列挙（伝播も枝刈りもしない再帰）。python verify.py で exit 0"
- path: research/experiments/w37-3ovoid-search-20261205/output/q3_m3_brute.json
  role: certificate
  note: "q=3 の UNSAT の一次記録：4^10 の全横断を尽くして解 0 個（examined = transversals = 1,048,576、complete = true）。同じディレクトリの q3_m1_brute.json / q3_m3_ilp.json / q3_m3_dfs.json も同じ結論、q3_m2_brute.json は 432 個の陽性対照"
- path: research/experiments/w37-3ovoid-search-20261205/output/q5_m3_ilp.json
  role: certificate
  note: "q=5, m=3 の 78 点解（ILP、1.9 s、1 ノード、gap 0）。DFS の独立解は q5_m3_dfs.json、q=7 の実測は q7_m3_ilp.json / q7_m3_dfs.json / q7_m4_ilp.json"
scope: "q = 3 と q = 5 の W(3,q) の m-ovoid（m = 1..q）。q=3 は完全全列挙なので UNSAT は証明。q=5 は SAT 側が構成的（明示解）、UNSAT 側は ILP の infeasible 報告。q=7, m=3 は未決（実測は本文）。"
evidence: |
  記号：Ω（v=(q+1)(q²+1) 点）、等方直線 L=v 本、m-ovoid は A x = m·1。
  spread = 点集合を q²+1 本の互いに素な等方直線に分割したもの。**m-ovoid はどの spread の
  各直線ともちょうど m 点で交わる**（K1652）ので、1 つの spread の横断（各直線で
  C(q+1,m) 通り）を尽くせば m-ovoid を尽くす。この完全性が q=3 の UNSAT の根拠である。

  **(1) q = 3（v=40、40 直線、各 4 点）— 決着**
  ```
    m=1: 全列挙 1,048,576/1,048,576 横断 -> 0 個       ILP: infeasible (0.34 s)
    m=2: 全列挙 60,466,176/60,466,176 横断 -> 432 個    ILP: SAT 20 点, DFS: 20 点 (5 ノード)
    m=3: 全列挙 1,048,576/1,048,576 横断 -> 0 個       ILP: infeasible (0.38 s)
                                                       DFS: 17 ノードで完走、解なし
  ```
  独立実装（`verify.py`、伝播なしの再帰）でも m=1, m=3 は 1,048,576/1,048,576 を尽くして
  **0 個**。よって **W(3,3) に 3-ovoid は存在しない（証明）**。同時に ovoid（m=1）も無く、
  **2-ovoid はちょうど 432 個**（|PSp(4,3)| / 432 = 60 = A_5 が 1 個の 2-ovoid の安定化群。
  432 は固定した spread の横断を尽くした数なので、spread に依らない総数である）。

  **(2) q = 5（v=156、156 直線、各 6 点）— 決着**
  ```
    m=3: ILP (HiGHS) SAT: 78 点, 1.9 s, 1 ノード, gap 0
         DFS (seed 1): 78 点, ノード 8
         m=1: ILP infeasible (8.6 s)   ← q 奇で ovoid 無し（Thas）と一致
         m=2: ILP SAT 52 点 (1.9 s)
  ```
  2 つの独立な求解器が同じ m=3 の解（78 点）を出し、`verify.py` の 5 項目
  （0/1、|S|=m(q²+1)、全 156 直線の荷重 = 3、`6x−3·1` が固有値 −6 の固有ベクトルであること
  を整数演算で、p^⊥ 交点数が 13/18）を満たす。よって **W(3,5) には 3-ovoid が存在する**。

  **(3) 手法の相互検証が実際にバグを捕まえた**
  最初の DFS は q=5, m=3 で「7 ノードで解なし」と報告したが、ILP は解を出した。
  原因は失敗した代入の巻き戻し漏れ（点を trail に積む前に整合性テストしていたため、
  cnt/und が壊れた状態で枝刈りしていた）。修正後は 8 ノードで解を発見する。
  **独立な 2 方式を必ず併走させること**がこの種の探索では本質的である（記録として残す）。

  **(4) q=7, m=3: 未決（ボトルネックの実測）**
  ```
    ILP (HiGHS, 900 s 制限):  930.6 s で打ち切り。実行可能解すら得られず
                              (primal_status = None、双対下界なし)
    DFS (600 s, seed 1):      271,697 ノード (約 453 ノード/秒)、解なし、
                              最深で 400 点中 389 点まで確定
    空間:                     spread 50 本 × C(8,3)=56 通り = 56^50 = 2.57×10^87

    較正 q=7, m=4（存在する）: ILP が 200 点解を発見し 5 項目の検算に合格。
                              ただし 344.5 s で時間制限、gap 0.164、双対下界 127、2116 ノード。
  ```
  つまり**解が存在する隣（m=4）は同じ符号化で到達できるのに、m=3 は 930 秒で
  実行可能点すら出ない**。q=5 では 8 ノードで解に達した DFS も、q=7 では 10^87 の
  横断空間に対して伝播だけで 453 ノード/秒しか進まず、枝刈りが効かない。
  改良の見込みは本実測では示せなかった。残る現実的な方向は clause learning 付き SAT と
  対称性除去である（並行レーンの minicard 記録では (7,1) が 0.86 s で UNSAT、
  (7,2) が 27.6 s で SAT しており、(7,3) はそこでも未決）。

  **(5) 検算の内容（すべて整数演算）**
  S の指示ベクトル x について
  ```
    (a) x ∈ {0,1},  |S| = m(q²+1)
    (b) 全ての等方直線 ℓ で Σ_{p∈ℓ} x_p = m
    (c) u = (q+1)x − m·1 が B u = −(q+1) u を満たす（⇔ x − (m/(q+1))·1 ∈ V_s、K1660）
    (d) |S ∩ p^⊥| = 1+(q+1)(m−1) (p∈S) / m(q+1) (p∉S)
  ```
  (c) は `V_s` の数値固有空間を経由せず整数で厳密に判定できる（K1660 の形の利点）。
---

# Q9.1: q=3 と q=5 の決着

## 1. 決着の内容

| q | m | 結論 | 根拠 |
|---|---|---|---|
| 3 | 1 | **存在しない** | spread 横断 4^10 = 1,048,576 の完全全列挙で 0 個（独立実装でも 0）、ILP も infeasible |
| 3 | 2 | **存在する（432 個）** | 同 6^10 = 60,466,176 の完全全列挙で 432 個。ILP と DFS も 20 点解を出す |
| 3 | 3 | **存在しない** | 4^10 の完全全列挙で 0 個、DFS は 17 ノードで完走、ILP は infeasible |
| 5 | 1 | 存在しない | ILP infeasible（8.6 s）。q 奇で ovoid 無し（Thas）と一致 |
| 5 | 2 | 存在する | ILP が 52 点解 |
| 5 | 3 | **存在する（78 点）** | ILP と DFS が独立に発見、5 項目の整数検算に合格 |

**なぜ完全全列挙が証明になるか**：spread（q²+1 本の互いに素な等方直線による点の分割）を
固定すると、m-ovoid は各直線とちょうど m 点で交わる（K1652）。したがって m-ovoid は必ず
「各直線で m 点を選ぶ」横断であり、横断を尽くせば m-ovoid を尽くす。q=3 では
C(4,m)^10 が 4^10〜6^10 と小さく、尽くせる。

## 2. 検算（独立・整数演算）

解は 5 項目で検査した：(a) 0/1 と |S| = m(q²+1)、(b) 全直線の荷重 = m、
(c) `u = (q+1)x − m·1` が `Bu = −(q+1)u` を満たす（⇔ `x − (m/(q+1))1 ∈ V_s`）、
(d) `p^⊥` 交点数の二値。数値固有分解を使わないので、丸め誤差の入る余地がない。

## 3. 途中で見つけたバグ

最初の DFS 実装は、整合性テストに失敗した代入を巻き戻さずに `cnt/und` を壊していた
（点を trail に積む前にテストしていた）。q=5, m=3 で「解なし」と誤報し、ILP の解との
食い違いで発覚した。q=3 の UNSAT は完全全列挙と ILP が独立に支えているため影響を受けない。
