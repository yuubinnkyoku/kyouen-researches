---
id: K1753
title: "K1741 の 12 セルは全て整数緩和が可解（係数 |a| ≤ 4 の証人）— 排除は全て 0/1 条件によるもので、K1610 (6) の「障害は mod 3/mod 7 の算術」を訂正する"
kind: computation
status: computed
topics: [geometry, search-methods, verification]
aliases:
- "every cell of the prime-order census of W(3,7) 3-ovoids is boolean-obstructed, not arithmetically obstructed"
- "the 12 quotient systems of K1741 are all integrally feasible"
- "correction: the exclusion of the 12 classes is not a mod 3 or mod 7 congruence phenomenon"
- "the only arithmetic inconsistency in the census is p3_00 after fixed-line forcing, at p = 2"
relations:
- type: related
  target: K1741
  note: "12 代表元すべての完全 0/1 全数探索の表。本項はその各セルについて 0/1 条件を外した整数緩和を解き、空である理由を算術と Boolean に仕分ける。"
- type: related
  target: K1610
  note: "(6) 末尾の「障害は mod 3 / mod 7 の算術でのみ現れる」を訂正する。非強制の 12 セルすべてで整数解が存在し、p ∈ {2,3,5,7,11,13,17,19} のいずれでも rank([A|c]) > rank(A) は起きない。算術的不整合は強制後の p3_00（p=2、rank 79→80）だけであり、それはサイズ補題（census の trivial_fail）そのものである。K1519 (7) も p ≤ 71 で mod p の障害がないことを既に記録しており、本項はそれを 12 セル・p ≤ 19 の rank 差全探索と整数証人で確定させる。"
- type: related
  target: K1736
  note: "固定直線強制は {0,1} 解について健全（poss == [0] のときだけ除去）だが、整数緩和については健全でない。本項は強制あり／なしの両方を測り、両者が一致しない唯一のセルが p3_00 であることを示す。"
- type: related
  target: K1752
  note: "同じ手法の全体版。400 変数の被覆系は全 m で整数可解（{-1,0,1} 証人）。本項はそのセル版で、12 セルすべてが Boolean 障害であることを示す。"
artifacts:
- path: research/experiments/w37-lattice-obstruction-20261207/cell_anatomy.py
  role: solver
  note: "quotient.model_for(force=False/True) で 12 セルの系を作り、p ∈ {2,3,5,7,11,13,17,19} の rank 差を探し、差がなければ整数点を MILP で探して厳密検算する。強制あり／なしの両方を記録。"
- path: research/experiments/w37-lattice-obstruction-20261207/output/cell_anatomy.json
  role: data
  note: "12 セル × {unforced, forced} の判定、rank_p 表、整数証人、bound_used、certificate_l1。非強制は 12/12 が boolean_only（|a| ≤ 4、p3_01 と p5_02 は |a| ≤ 1）、強制は 11/12 が boolean_only で p3_00 のみ arithmetic（p=2）。"
- path: research/experiments/w37-lattice-obstruction-20261207/verify.py
  role: verifier
  note: "各セルの証人を model_for から系を作り直して厳密整数で再検算し、算術セルは素数 p での rank 差を再計算する（36 検査、ALL CHECKS PASS）。"
- path: research/experiments/w37-lattice-obstruction-20261207/README.md
  role: manifest
  note: "セル表・手法・K1610 への訂正・再現手順。"
scope: "W(3,7) の 3-ovoid に対する K1741 の 12 代表元（位数 3 が 2、5 が 1、7 が 6、外側対合 3）の軌道商 0/1 系。0/1 条件を外した整数緩和の可解性と、p ≤ 19 の rank 差。固定直線強制のあり／なし両方。Q9.1 の存在判定は含まない。"
evidence: "(1) **非強制の 12 セルは全て整数可解（計算・証人つき）**：`quotient.model_for(..., force=False)` が作る系（変数は軌道、等式は反対側の軌道 1 本につき 1 本、および |S|=150）に対し、MILP で整数点を探し、`A x = c` を厳密整数で検算した。12/12 が可解。最小の証人は p3_01（140 変数）と p5_02（80 変数）で `max|a| = 1`、残りは `max|a| = 4`。よってどのセルも合同によって排除されていない。(2) **素数証人は存在しない**：非強制の全セルで、p ∈ {2,3,5,7,11,13,17,19} のいずれでも `rank([A|c]) > rank(A)` は起きない。K1610 (6) 末尾の「障害は mod 3 / mod 7 の算術でのみ現れる」は、整数緩和については成り立たない。(3) **強制系では p3_00 だけが算術的に不整合**：`force=True` の p3_00 は 16 変数が強制され、p=2 で rank 79 → 80（0 = 1 の行）。ただし census 自身がこのセルを `trivial_fail`（サイズ補題で 0 変数）と記録しており、不整合はサイズ補題の反映であって独立の障害ではない。他の 11 セルは強制後も整数可解（p3_01, p5_02 は |a| ≤ 1）。(4) **強制の健全性の境界**：固定直線強制は {0,1} 解について健全（K1736）だが整数緩和には健全でない。本項の測定はその差が p3_00 にのみ現れることを示す。(5) **含意**：K1741 の 12 セルの排除はすべて 0/1 条件によるもので、算術ではない。K1752 の全体版と合わせると、Q9.1 の障害は 0/1 条件に閉じる。"
---

# 12 セルは全て整数緩和が可解である

## 1. 何を測ったか

K1741 は `Sp(4,7)` の素位数 9 類と外側対合 3 類の 12 代表元すべてについて、軌道商の 0/1 全数探索で解 0 を出した。本項はその各セルで **0/1 条件だけを外した整数緩和** を解き、セルが空である理由を仕分ける。

- 算術的（congruence）：ある素数 `p` で `rank([A|c]) > rank(A)`。この場合は素数が証明書になる。
- Boolean のみ：整数解が存在する（厳密検算つき）。この場合は 0/1 条件だけが障害。

## 2. 結果

| セル | 変数 | 非強制の整数緩和 | 最小 `max|a|` | 強制後 |
|---|---|---|---|---|
| p3_00 | 144 | 可解 | 4 | 算術（p=2, rank 79→80） |
| p3_01 | 140 | 可解 | 1 | 可解 |
| p5_02 | 80 | 可解 | 1 | 可解 |
| p7_03 | 106 | 可解 | 4 | 可解 |
| p7_04 | 64 | 可解 | 4 | 可解 |
| p7_05 | 58 | 可解 | 4 | 可解 |
| q7_211a | 106 | 可解 | 4 | 可解 |
| q7_211b | 106 | 可解 | 4 | 可解 |
| q7_22a | 64 | 可解 | 4 | 可解 |
| q7_22b | 64 | 可解 | 4 | 可解 |
| q7_4a | 58 | 可解 | 4 | 可解 |
| q7_4b | 58 | 可解 | 4 | 可解 |

非強制では 12/12 が整数可解。`p ∈ {2,3,5,7,11,13,17,19}` のいずれでも rank 差は出ない。強制後に算術的不整合になるのは `p3_00` だけで、これは census が `trivial_fail`（サイズ補題により変数 0）と記録しているセルそのものである。

## 3. K1610 (6) への訂正

K1610 の (6) は「障害は mod 3 / mod 7 の算術でのみ現れる」と述べているが、整数緩和については成り立たない。非強制の全 12 セルに整数証人が存在し、mod 3 でも mod 7 でも rank 差は出ない。12 セルを空にしているのは 0/1 条件である。

## 4. 強制の健全性の境界

固定直線強制は `{0,1}` 解について健全（`poss == [0]` のときだけ除去、K1736）だが、整数緩和については健全でない。実際、強制あり／なしで結論が変わるのは `p3_00` のみで、そこでは強制がサイズ補題の矛盾（0 = 1）を作っている。したがって「強制系が mod p で不整合」という観測から「セルが算術的に障害されている」を導いてはいけない。

## 5. 含意

K1741 の 12 セルの排除は全て 0/1 条件による。K1752 の全体版（400 変数、全 m で整数可解）と合わせると、Q9.1 の障害は 0/1 条件に閉じる。
