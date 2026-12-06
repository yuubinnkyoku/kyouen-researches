---
id: K1741
title: "Sp(4,7) の素数位数 9 類すべてで g 不変な 3-ovoid は存在しない（12 代表元の完全な表、較正と正の対照つき）: 位数 3 の 2 類・位数 5 の 1 類・位数 7 の 6 類を、forcing が単独で矛盾を出す 4 セルと軌道商の全数探索 6 セルで閉じる。探索は C 実装で 1523683 / 650521 / 647347 / 27519 / 3817 ノード、いずれも capped=0 で完走。系は K1739 のもので、独立な Python 実装と 3 セルでノード数が一致する。系として K1610 の自明安定化群の主張が完全な根拠を得る"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the number of 3-ovoids of W(3,7) is zero or a multiple of 138297600
- no g-invariant 3-ovoid of W(3,7) exists for any element of prime order in Sp(4,7)
- 1 plus 8 times 6 is not 3
relations:
- type: related
  target: K1610
  note: "安定化群が自明という命題は K1610 が持つ。ただし K1610 の表は位数 7 を 3 類としており（[4], [2,2], [2,1,1] に 1 代表元ずつ）、K1734・K1735 が示した 6 類のうち 3 類が抜けている。本項が 9 類すべてを列挙して閉じるので、K1610 の命題はここで完全な根拠を得る。命題の正本は K1610 のままとし、本項は類の列挙と判定の正本にする"
- type: depends_on
  target: K1735
  note: "素数位数の類表（位数 3 が 2 類、5 が 1 類、7 が 6 類）と 12 個の代表元、および代表元から類への対応（p7_03=q7_211a, p7_04=q7_22b, p7_05=q7_4b）を与える。9 類で尽くされることが本項の前提"
- type: depends_on
  target: K1734
  note: "fixed_shapes.py の固定点・固定直線の全数計算と、p3_00 の 2 段の手証明（forcing のみで矛盾）を与える"
- type: depends_on
  target: K1714
  note: "非中心的対合が m ∈ {0,8} を強制するので q=7 では m=3 が不可能。位数 2 の類はこれで閉じる。本項は残る奇素数位数をすべて閉じて Cauchy を適用する"
- type: depends_on
  target: K1736
  note: "固定直線補題が位数 7 の 3 類（67200, 2822400, 2822400）を計算なしで排除する。本項の表では p7_04, p7_05, q7_4a が 1 ノードで落ちるのがこれにあたる"
- type: depends_on
  target: K1738
  note: "位数 7 の (2,1,1) 2 類を固定平面上の二重数え上げで排除する。本項は同じ 2 セルを全数探索でも 0 と確認し、証明と計算が一致することを記録する"
- type: depends_on
  target: K1739
  note: "軌道商の 0/1 系と、その C 実装（quotient_search）を与える。本項の表はすべてこの系の全数探索で、K1739 の Python 実装と 3 セルでノード数が完全一致する（805, 27519, 3817）"
- type: related
  target: K1740
  note: "p3_01 の 16 本の固定直線が完全二部 K_{2,8} であることを示す。本項で最後まで残ったセルがこの類なので、配置の剛性が分かっても排除には全数探索が要る、という役割分担になっている"
artifacts:
- path: research/experiments/w37-quotient-exact-20261206/quotient_search.c
  role: solver
  note: "軌道商の 0/1 系（方程式は sum_i w_i x_i = rhs、重みは一般）を全数探索する C 実装。単位伝播（残需要 0 で残りを 0、残需要が残り重み和に等しければ 1）、完了数最小の等式での分岐、ノード上限と時間上限、capped フラグ。--heur, --branch, --varpick, --nu で探索順を変えられる"
- path: research/experiments/w37-quotient-exact-20261206/dump_system.py
  role: source
  note: "quotient.py の model_for を呼んで系をテキストに書き出す。幾何を C 側で再実装しないための境界。dump_matches_model を検査する"
- path: research/experiments/w37-quotient-exact-20261206/census_all.py
  role: source
  note: "9 類 12 代表元すべてを回し、較正（W(3,3), m=2 -> 432）と正の対照（p5_02 直線側 -> 140 解）を同時に検査する。解 0 でないセルや capped のセルがあれば例外で止まる"
- path: research/experiments/w37-quotient-exact-20261206/output/search_runs/summary.json
  role: data
  note: "各セルの生ログ・解ファイル・検証結果を 1 枚にまとめた表。dump_matches_model、全方程式の再検査、quotient.verify_solution による全 400 直線の検査を通した結果が入る"
- path: research/experiments/w37-quotient-exact-20261206/output/p3_01_structure.json
  role: data
  note: "forcing 後の p3_01 の系の形: 130 変数・145 本、重みは 1 と 3 のみ、等式のサイズは 2 が 16 本・7 が 16 本・8 が 112 本・130 が 1 本。16 本のサイズ 2 が K1740 の 16 本の固定直線にあたる"
- path: research/experiments/w37-quotient-exact-20261206/p3_01_lp.py
  role: verifier
  note: "forcing 後の系の LP 緩和を HiGHS で解き、infeasible なら双対から Farkas 証明書を取り出して Fraction で厳密に検算する。結果は p3_01・p5_02・q7_22a のいずれも LP feasible（p3_01 で 130 変数中 0 個が分数解）なので、Farkas 証明書は存在せず、排除は全数探索に依らざるを得ない"
- path: research/experiments/w37-quotient-exact-20261206/output/p3_01_lp.json
  role: data
  note: "p3_01: lp_status=0（feasible）, n_fractional=0。p5_02 と q7_22a も feasible。第 38 巡に「12 セルすべてで LP は feasible、Farkas は無い」と記録したのと同じ結論が、forcing 後の小さな系でも成り立つ"
- path: research/experiments/w37-quotient-exact-20261206/output/census_prime_order.json
  role: data
  note: "12 代表元の status / solutions / nodes / capped と 2 個の対照。all_excluded=true, calibration_ok=true, positive_control_ok=true"
- path: research/experiments/w37-quotient-exact-20261206/verify_solutions.py
  role: verifier
  note: "見つかった解を点集合に展開し、400 本すべての直線で |S cap L| = 3 を検査する。p3_01 は解 0 なので検査対象は無いが、正の対照 p5_02 直線側の 140 解はこの検査を通る"
---

## 主張

`N` を `W(3,7)` の 3-ovoid の個数とする。任意の 3-ovoid `S` について `PSp(4,7)` 内の安定化群は自明で、したがって

```
N = 0   または   N ≡ 0 (mod |PSp(4,7)| = 138297600)
```

## 論法

`|Sp(4,7)| = 7^4 (7^2-1)(7^4-1) = 2^9 · 3^2 · 5^2 · 7^4 = 276595200`、`|PSp(4,7)| = 138297600`。よって `PSp(4,7)` の元の位数の素因子は `2, 3, 5, 7` に限る。`G_S != 1` とすると Cauchy の定理から `G_S` は素数位数の元をもつ。以下で素数位数の元がすべて排除されるので `G_S = 1`。安定化群が自明なら `S` の軌道は大きさ `|PSp(4,7)|` で、軌道は互いに素だから `N` は `138297600` の倍数（または 0）。

## 素数位数 9 類の全数表

`S` が `g` 不変なら `S` は `<g>` 軌道の合併なので、点軌道を変数、直線軌道あたり 1 本の等式 `sum w_i x_i = 3` とサイズ等式 `sum |O| x_O = 150` からなる 0/1 系の解と 1 対 1 に対応する（K1739）。K1736 の forcing で落とせる変数は先に落としてある。全数探索の結果は次のとおり。

| 代表元 | 位数 | 型 | 状態 | 解 | ノード | 機構 |
|---|---|---|---|---|---|---|
| `p3_00` | 3 | (0,2,2) | trivial_fail | 0 | 0 | forcing のみ（K1734 の手証明と同値） |
| `p3_01` | 3 | (2,1,1) | exhausted | 0 | 1523683 | 全数探索 |
| `p5_02` | 5 | Φ_5 既約 | exhausted | 0 | 27519 | 全数探索 |
| `p7_03` = `q7_211a` | 7 | (2,1,1) | exhausted | 0 | 650521 | 全数探索（K1738 の証明と一致） |
| `q7_211b` | 7 | (2,1,1) | exhausted | 0 | 647347 | 全数探索 |
| `q7_22a` | 7 | (2,2) | exhausted | 0 | 3817 | 全数探索 |
| `p7_04` = `q7_22b` | 7 | (2,2) | exhausted | 0 | 1 | K1736 の補題（根で `7 x_0 + x_1 = 3` が不可能） |
| `p7_05` = `q7_4b` | 7 | (4) | exhausted | 0 | 1 | K1736 の補題 |
| `q7_4a` | 7 | (4) | exhausted | 0 | 1 | K1736 の補題 |

`p3_00` と `p7_04`・`p7_05`・`q7_4a` は探索が根で止まる。`p3_00` は 16 個の固定点がすべて forcing で 0 になり、固定点しか通らない固定直線の等式が `0 = 3` になるため。位数 7 の 3 類は固定直線上に 3 個未満しか固定点がないので `f_S ≡ 3 (mod 7)` が満たせず、等式が単独で不可能になる（例: 重み `7` の軌道 1 個だけの等式 `7 x_0 + x_1 = 3`）。

## なぜ全数探索しかないか

forcing の後でも LP 緩和は feasible である。`p3_01` の 130 変数・145 本の系は重みが 1 と 3 だけなので、LP が infeasible なら双対から Farkas 証明書が出て証明になるはずだが、HiGHS は feasible を返し（`p3_01_lp.json`、分数解 0 個）、`Fraction` による厳密な検算にかけられる証明書も存在しない。第 38 巡に「強制なしの 12 セルすべてで LP は feasible」と記録したのと同じ壁が、強制後の小さな系にも残る。有限体上の緩和も同じで、`p3_01` の系は GF(2), GF(3), GF(5), GF(7), GF(11), GF(13) のいずれでも consistent（rank 81, 72, 81, 81, 81, 81）。したがって本項の 6 セルは全数探索で閉じる以外にない。

## 対照

この表が意味をもつのは次の 3 つが同時に成り立つからである。

1. **較正**: `W(3,3)`、恒等元、`m = 2` で 432 解（K1716 の記録と一致）、805 ノード。K1739 の Python 実装も 805 ノードで、木が同一であることを示す。
2. **正の対照**: `p5_02` の直線側（= 双対により `Q(4,7)` の 3-ovoid）では 140 解が見つかる。同じ実装・同じ幾何で解が出るので、点側の 0 は「この pipeline が体系的に infeasible」ではない。直線側に不変 3-cover が実在するという K1734 の観察と一致する。
3. **実装間の一致**: `p5_02` 点側は 27519 ノード、`q7_22a` は 3817 ノードで、独立な Python 実装（K1739）とノード数まで完全に一致する。分枝順を 4 通りに変えた `p3_01` の実行は 1523683 / 1519886 / 2733045 / 2733045 ノードでいずれも `exhausted`・解 0。

## 限界

- **有限計算への依存**: 上の表の 6 セルは全数探索の完走に依存する。`capped=0` を確認しているので「途中で打ち切った 0」ではない。ただし C 実装の健全性は、独立実装とのノード数一致（3 セル）と、証明済みの K1738 の 2 セルで 0 を再現したことで担保している。証明そのものではない。
- **群の範囲**: 主張は `PSp(4,7)` に限る。`Aut(W(3,7)) = PGSp(4,7)` は位数 `276595200` で、外側のコセットがある。位数 3・5・7 の元は `PGSp/PSp ≅ Z/2` の像が自明なので自動的に `PSp` に入り、その部分は全群に拡張できる。位数 2 は拡張できない: 相似倍率 `-1` の対合は実在する（`V = V_+ ⊕ V_-` が complementary Lagrangian 対になる）。K1714 はこの外側の対合を扱っていないので、全群版は未解決として残す。
- `N` の値を決めない。`N = 0` か `N >= 138297600` までしか言えない。粗い上界 `C(400,150)/138297600` は桁が違いすぎて 0 を強制しない。
- 位数 7 の `(2,1,1)` 2 類は K1738 の証明と本項の全数探索の両方で 0。証明が先にあるので本項の寄与は独立検証である。
