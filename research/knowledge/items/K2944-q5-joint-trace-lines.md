---
id: K2944
title: "q=5 の結合分布 (t1, #F5 直線) — N=94, 11 セル。exact TV .1782 (p .064)・χ² 14.3/df17 (p .465)、size 比例 .1753 (.083)。最初 F25 直線を数えて大外れ (TV .52) → F5 直線に修正"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- joint (trace, number of lines) distribution at q=5
- "fix: count F5-lines (not F25) for the q=5 joint test"
relations:
- type: extends
  target: K2938
  note: "q=2,3,4 の結合分布検定に q=5 を追加"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/joint_lines_trace_q5.py
  role: solver
  note: "120 標本 (seed 77777) → 94 滑らか; t1 fast_count(5), #F5 直線 fast_lines(5)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/joint_lines_trace_q5.json
  role: data
  note: "11 セルの結合ヒスト、exact/prop の TV・chi2・p"
---

## 方法

120 標本 (seed 77777) → **94 滑らか**。各曲面で t1 (#X(F5)=26+5t1, fast_count) と
**#F5 有理直線** (= #Fix(g) = 1-サイクル数; `fast_lines.count_lines_fast(5,f)`, 806 本) を数え、
`Pr[t1=t, #lines=w] = sum_{C: trace=t, #1cycles=w} |C|P_C(5)/(51840·625)` と比較。

## はまり: F25 直線を数えてしまった

最初 `count_lines_fast(25, f)` を使った → これは **#F25 直線 = #Fix(g²)** であって、
結合分布の予測 (#1-cycles = #Fix(g)) とは別物。TV .52, χ² 365 の大外れになった。
**#F5 直線** (806 本) に直したら整合 (下)。 (q=4 では #F4 直線 = #Fix(g) だったので気づきにくかった。)

## 結果

hist (11 セル): `{−1,0:3, 0,0:24, 0,1:2, 1,0:24, 1,1:16, 2,0:1, 2,1:5, 2,2:5, 2,3:8, 3,3:1, 3,5:5}`。

| | TV | χ² (df 17) | p_tv | p_χ² |
|---|---|---|---|---|
| **exact** | 0.1782 | 14.3 | **0.0635** | **0.465** |
| size 比例 | 0.1753 | 15.2 | 0.0825 | 0.4968 |

- χ² では整合 (p .465)。 N=94 と小さく 11 セルでスパースなため TV の p は .064 と際どい。
- q=2 (N=619)・q=3 (N=570)・q=4 (N=566) の結合分布 (`K2916`・`K2938`) に q=5 を追加。
  小 N ながら exact と大きく矛盾しない。

## 検証

- ゲート `JOINT5/*`、テスト `JointQ5Tests`。
