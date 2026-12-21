---
id: K2916
title: "結合分布 (t_1, #有理直線) でも exact formula と整合 — q=2 (N=619, 13 セル) TV .0630 p .088/.355、q=3 (N=570, 15 セル) .0671 p .096/.251。size 比例は両方で棄却 (TV .135/.114, p 0)"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- joint distribution of trace and number of rational lines matches the exact prediction
relations:
- type: extends
  target: K2914
  note: "#有理直線の周辺分布 (K2914) と t_1 の周辺分布 (K2907) を同時にとり、結合分布を検定"
- type: extends
  target: K2910
  note: "exact formula の予測: Pr[t_1=t, #lines=w] = sum_{C: trace=t, #1cycles=w} |C|P_C(q)/(51840q^4)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/joint_lines_trace_census.py
  role: solver
  note: "q=2 2000 標本→619 滑らか, q=3 1000→570。各曲面について #X(F_q) と #有理直線 を両方数える"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/joint_lines_trace.json
  role: data
  note: "結合ヒストグラム (13/15 セル)、exact/size 比例の TV・chi2・p"
---

## 方法

各標本の滑らかな曲面について `t_1`（`#X(F_q)` から）と `#有理直線`（`#Fix(g)` = 1-サイクル数）を
**同時に**数え、結合分布 `(t_1, #lines)` を exact formula の予測

```
Pr[t_1=t, #lines=w] = sum_{C: trace(C)=t, #1cycles(C)=w} |C| P_C(q) / (51840 q^4)
```

と比べた（`joint_lines_trace_census.py`）。q=2: 2000 標本 → **619 滑らか**、q=3: 1000 → **570 滑らか**。

## 結果

| q | N | セル数 | exact TV | exact χ² (df) | p_tv | p_χ² | size 比例 TV | size 比例 p_tv |
|---|---|---|---|---|---|---|---|---|
| 2 | 619 | 13 | **0.0630** | 15.0 (14) | **0.0877** | **0.3547** | 0.1354 | 0.0000 |
| 3 | 570 | 15 | **0.0671** | 17.9 (15) | **0.0960** | **0.2513** | 0.1138 | 0.0000 |

- 結合分布でも **exact formula と整合**（p_tv は .09 前後とやや低めだが、χ² では p .25–.35）。
  size 比例は両方で強く棄却（TV 0.135 / 0.114、p_tv 0）。
- 観測セルの例（q=2）: `(1,1)` 165、`(0,0)` 119、`(1,0)` 96、`(2,2)` 79、`(2,1)` 56、`(2,3)` 32、
  `(3,5)` 26、`(0,1)` 19、`(-1,0)` 18、`(4,9)` 4、…。
- 周辺分布は K2914（#lines）と K2907（trace）で別々に検定済み; ここは両者の**相関も含めた**
  結合分布の検定。

## 検証

- ゲート `JOINT/*`、テスト `JointLinesTraceTests`。

## 限界

- q=2,3 のみ。
- セル数は 13–15 で、予測確率が小さいセルもある。p_tv は .09 程度で境界的。
- 統計のみ。
