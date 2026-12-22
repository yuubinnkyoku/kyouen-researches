---
id: K2938
title: "q=4 の結合分布 (t1, #有理直線) — N=566、15 セル。exact TV .0541 (p .421)、size 比例 .0882 (p .0083) で棄却。q=2,3 (K2916) に続き q=4 でも exact 支持"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- joint (trace, number of lines) distribution at q=4 fits the exact formula
relations:
- type: extends
  target: K2916
  note: "q=2,3 の結合分布検定を q=4 に拡張 (fast_count + fast_lines で安価に)"
- type: extends
  target: K2937
  note: "fast_lines の別用途 (q=4 は 357 直線)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/joint_lines_trace_q4.py
  role: solver
  note: "800 標本 (seed 99999) → 566 滑らか; t1 は fast_count(4), #lines は fast_lines(4); fast_lines は q=4 で count_lines と 10/10 一致"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/joint_lines_trace_q4.json
  role: data
  note: "15 セルの結合ヒスト、exact/prop の TV・chi2・p"
---

## 方法

q=4 の各滑らかな曲面について t1 と #F4 有理直線 (= #Fix(g) = 1-サイクル数) を同時に数え、
結合分布を exact formula の予測

```
Pr[t1=t, #lines=w] = sum_{C: trace=t, #1cycles=w} |C| P_C(4) / (51840 * 4^4)
```

と比べる。可能な (t,w) セルは 19 個。

- 800 標本 (seed 99999) → **566 滑らか**、観測 15 セル。
- t1 は fast_count(4)、#lines は fast_lines.count_lines_fast(4) (357 本、4 点プローブ)。
- fast_lines は q=4 でも `count_lines` と 10/10 一致 (先頭 10 曲面で確認)。

## 結果

| | TV | χ² (df 18) | p_tv | p_χ² |
|---|---|---|---|---|
| **exact** | **0.0541** | 16.0 | **0.421** | **0.425** |
| size 比例 | 0.0882 | 27.1 | 0.0083 | 0.073 |

- **exact と整合、size 比例は棄却**。
- q=2 (N=619, 13 セル)・q=3 (N=570, 15 セル) の `K2916` に続き、q=4 でも結合分布が
  exact formula を支持。
- 費用も安い: fast_count(4) + fast_lines(4) で 800 標本が 33 秒。

## 検証

- ゲート `JOINT4/*`、テスト `JointQ4Tests`。
