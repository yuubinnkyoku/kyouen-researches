---
id: K1741
title: "Aut(W(3,7)) = PGSp(4,7) の素数位数元すべてで g 不変な 3-ovoid は存在しない（Sp(4,7) の 9 類 + 外側の対合 1 類の完全な表、較正と正の対照つき）: 位数 3 の 2 類・位数 5 の 1 類・位数 7 の 6 類・外側の対合 1 類を、forcing が単独で矛盾を出す 4 セルと軌道商の全数探索 7 セルで閉じる。探索は C 実装で 1523683 / 650521 / 647347 / 27519 / 3817 ノード、いずれも capped=0 で完走。系は K1739 のもので、独立な Python 実装と 3 セルでノード数が一致する。系として K1610 の自明安定化群の主張が完全な根拠を得る"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- the number of 3-ovoids of W(3,7) is zero or a multiple of 138297600
- no g-invariant 3-ovoid of W(3,7) exists for any element of prime order in Aut(W(3,7)) = PGSp(4,7)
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
- path: research/experiments/w37-quotient-exact-20261206/outer_involution.py
  role: source
  note: "外側の対合（相似倍率 -1、g^2=I）を構成し、g^2=I と g^T B g = -B を検査したうえで固定点 16・固定直線 2 本（各 8 点、互いに素）を確認し、同じ軌道商を C 実装用に書き出す。B が V_+ と V_- のそれぞれで消えること、dim が 2 ずつであることが complementary Lagrangian 対の判定にあたる"
- path: research/experiments/w37-quotient-exact-20261206/output/outer_involution.json
  role: data
  note: "similitude=6（= -1 mod 7、すなわち外側）、fixed_points=16、fixed_lines=2、fixed_line_sizes=[8,8]、2 本は互いに素、model は 208 変数・206 本で forced=0・trivial_fail=false、探索は 21670 ノードで解 0"
- path: research/experiments/w37-quotient-exact-20261206/output/search_runs/summary.json
  role: data
  note: "各セルの生ログ・解ファイル・検証結果を 1 枚にまとめた表。dump_matches_model、全方程式の再検査、quotient.verify_solution による全 400 直線の検査を通した結果が入る"
- path: research/experiments/w37-quotient-exact-20261206/p3_01_exact_probe.py
  role: verifier
  note: "forcing 後の p3_01 の系を GF(2), GF(3), GF(5), GF(7), GF(11), GF(13) に落として rank と consistency を厳密に判定する。全素数で consistent（rank 81, 72, 81, 81, 81, 81）なので有限体緩和では排除できない"
- path: research/experiments/w37-quotient-exact-20261206/p3_01_ilp.py
  role: solver
  note: "同じ系を HiGHS の整数計画に渡す。p3_01 は infeasible を返すが、これは浮動小数点の判定で証明ではない（K1717）。LP 緩和は feasible なので、緩和と整数の差だけが障害であることを示す対比として残す"
- path: research/experiments/w37-quotient-exact-20261206/output/p3_01_structure.json
  role: data
  note: "forcing 後の p3_01 の系の形: 130 変数・145 本、重みは 1 と 3 のみ、等式のサイズは 2 が 16 本・7 が 16 本・8 が 112 本・130 が 1 本。16 本のサイズ 2 が K1740 の 16 本の固定直線にあたる"
- path: research/experiments/w37-quotient-exact-20261206/p3_01_lp.py
  role: verifier
  note: "forcing 後の系の LP 緩和を HiGHS で解き、infeasible なら双対から Farkas 証明書を取り出して Fraction で厳密に検算する。結果は p3_01・p5_02・q7_22a のいずれも LP feasible（分数変数はそれぞれ 74/130、44/80、32/64）なので、Farkas 証明書は存在せず、排除は全数探索に依らざるを得ない"
- path: research/experiments/w37-quotient-exact-20261206/output/p3_01_lp.json
  role: data
  note: "p3_01: lp_status=0（feasible）, n_fractional=74, sum_x=50。p5_02（44/80）と q7_22a（32/64）も feasible。第 38 巡に「12 セルすべてで LP は feasible、Farkas は無い」と記録したのと同じ結論が、forcing 後の小さな系でも成り立つ"
- path: research/experiments/w37-quotient-exact-20261206/output/census_prime_order.json
  role: data
  note: "12 代表元の status / solutions / nodes / capped と 2 個の対照。all_excluded=true, calibration_ok=true, positive_control_ok=true"
- path: research/experiments/w37-quotient-exact-20261206/verify_solutions.py
  role: verifier
  note: "見つかった解を点集合に展開し、400 本すべての直線で |S cap L| = 3 を検査する。p3_01 は解 0 なので検査対象は無いが、正の対照 p5_02 直線側の 140 解はこの検査を通る"
---

## 主張

`N` を `W(3,7)` の 3-ovoid の個数とする。任意の 3-ovoid `S` について `Aut(W(3,7)) = PGSp(4,7)` 内の安定化群は自明で、したがって

```
N = 0   または   N ≡ 0 (mod |Aut(W(3,7))| = |Sp(4,7)| = 276595200)
```

`PSp(4,7)` に限れば `N ≡ 0 (mod 138297600)` で、こちらは外側の対合を使わずに従う。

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
| 外側の対合 | 2 | multiplier -1 | exhausted | 0 | 21670 | 全数探索 |

`p3_00` と `p7_04`・`p7_05`・`q7_4a` は探索が根で止まる。`p3_00` は 16 個の固定点がすべて forcing で 0 になり、固定点しか通らない固定直線の等式が `0 = 3` になるため。位数 7 の 3 類は固定直線上に 3 個未満しか固定点がないので `f_S ≡ 3 (mod 7)` が満たせず、等式が単独で不可能になる（例: 重み `7` の軌道 1 個だけの等式 `7 x_0 + x_1 = 3`）。

## なぜ全数探索しかないか

forcing の後でも LP 緩和は feasible である。`p3_01` の 130 変数・145 本の系は重みが 1 と 3 だけなので、LP が infeasible なら双対から Farkas 証明書が出て証明になるはずだが、HiGHS は feasible を返す。しかも頂点は 130 変数中 74 個が分数で、整数点から遠い（`p3_01_lp.json`）。したがって `Fraction` による厳密な検算にかけられる Farkas 証明書は存在せず、LP はこのセルについて何も言わない。第 38 巡に「強制なしの 12 セルすべてで LP は feasible」と記録したのと同じ壁が、強制後の小さな系にも残る。有限体上の緩和も同じで、`p3_01` の系は GF(2), GF(3), GF(5), GF(7), GF(11), GF(13) のいずれでも consistent（rank 81, 72, 81, 81, 81, 81）。したがって本項の 6 セルは全数探索で閉じる以外にない。

## 外側の対合（`PGSp` の `PSp` でない剰余類）

`PGSp(4,7)/PSp(4,7) = Z/2` なので、位数 3・5・7 の元は自動的に `PSp` に入る。位数 2 だけは外側にあり得るので、別に扱う。`g^2 = I`、`g^T B g = lambda B` とすると `lambda^2 = 1` から `lambda = +-1`。`lambda = 1` が K1714 の扱う内部の対合（`V_+`, `V_-` が双曲平面）で、`lambda = -1` が外側である。外側では `u, v in V_+` に対して `B(u,v) = -B(gu,gv) = -B(u,v)` なので `V_+` と `V_-` はどちらも全等方、しかも `B` が `V_+ x V_-` で消えないので `dim V_+ = dim V_- = 2` の complementary Lagrangian 対になる。したがって `P(V_+)` と `P(V_-)` は **W(3,7) の等方直線**で、互いに交わらない（内部の対合では非等方直線だったのと対照的）。Witt によりこの形の対合はすべて共役なので 1 類。

実測でも固定点はちょうど 16 個で、その全体が 8 点の 2 本の等方直線になり、2 本は交わらない。3-ovoid は各直線と 3 点で交わるので固定点をちょうど 6 個含み、残り 144 点が 72 個の 2-軌道になる。整合的だが存在は別問題で、軌道商（208 変数・206 本、固定点 16 個は 1 点軌道、他は 2 点軌道）を全数探索すると **21670 ノードで解 0**（`capped=0`）。Python 実装と C 実装が同じ 21670 ノードを返す。

これで `Aut(W(3,7))` の素数位数元がすべて閉じた。`|Aut(W(3,7))| = |PGSp(4,7)| = |Sp(4,7)| = 276595200` なので、3-ovoid の個数は 0 か `276595200` の倍数になる。

## 対照

この表が意味をもつのは次の 3 つが同時に成り立つからである。

1. **較正**: `W(3,3)`、恒等元、`m = 2` で 432 解（K1716 の記録と一致）、805 ノード。K1739 の Python 実装も 805 ノードで、木が同一であることを示す。
2. **正の対照**: `p5_02` の直線側（= 双対により `Q(4,7)` の 3-ovoid）では 140 解が見つかる。同じ実装・同じ幾何で解が出るので、点側の 0 は「この pipeline が体系的に infeasible」ではない。直線側に不変 3-cover が実在するという K1734 の観察と一致する。
3. **実装間の一致**: `p5_02` 点側は 27519 ノード、`q7_22a` は 3817 ノードで、独立な Python 実装（K1739）とノード数まで完全に一致する。分枝順を 4 通りに変えた `p3_01` の実行は 1523683 / 1519886 / 2733045 / 2733045 ノードでいずれも `exhausted`・解 0。

## 限界

- **有限計算への依存**: 上の表の 6 セルは全数探索の完走に依存する。`capped=0` を確認しているので「途中で打ち切った 0」ではない。ただし C 実装の健全性は、独立実装とのノード数一致（3 セル）と、証明済みの K1738 の 2 セルで 0 を再現したことで担保している。証明そのものではない。
- **群の範囲**: 本項の表は `Aut(W(3,7)) = PGSp(4,7)`（位数 276595200）の素数位数元をすべて覆う。内部の対合（相似倍率 +1）は K1714、外側の対合（相似倍率 -1）は本項の外側の節、位数 3・5・7 は 9 類の表が担う。位数 2 の 2 分岐が尽きていることは、`g^2 = I` から `lambda^2 = 1`、すなわち `lambda = +-1` しかないことによる。なお `Aut(W(3,7)) = PGSp(4,7)` という同定自体は本項では証明していない（`PΓSp` に体自己同型はなく、双対は W を Q(4,7) に移すので入らない、という標準的事実を使う）。
- `N` の値を決めない。`N = 0` か `N >= 138297600` までしか言えない。粗い上界 `C(400,150)/138297600` は桁が違いすぎて 0 を強制しない。
- 位数 7 の `(2,1,1)` 2 類は K1738 の証明と本項の全数探索の両方で 0。証明が先にあるので本項の寄与は独立検証である。
