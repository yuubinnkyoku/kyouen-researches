---
id: K2912
title: "exact formula の追加の整合性 — 滑らかな三次形式の割合の予測 |GL4(F_q)|q⁴/q²⁰ が q=2..5 の観測と一致 (|z|≤0.83)。q=3 trace 残差も第2標本で再現せず (p .473、統合 p .643)"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- the predicted smoothness probability of a random cubic form matches the censuses
- the q=3 trace-level residual also disappears in the second batch
relations:
- type: extends
  target: K2910
  note: "exact formula の和則 Σ|C|P_C(q)=51840q⁴ の帰結: 滑らかな形式の割合 |GL4(F_q)|q⁴/q^20"
- type: extends
  target: K2911
  note: "K2911 で残った q=3 trace 残差 (batch1 p .007) を第2標本で検定し直した"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/das_consistency_checks.py
  role: solver
  note: "滑らかな形式の割合の予測 vs 観測（二項 z）、q=3 trace の第2標本・統合"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/das_consistency_checks.json
  role: data
  note: "smooth_fraction (q=2..5) と q3_trace (batch1/batch2/combined)"
---

## 1. 滑らかな三次形式の割合（exact formula の和則の帰結）

exact formula（`K2910`）の和則 `Σ_C |C| P_C(q) = 51840 q⁴` から

```
#{smooth cubic forms over F_q} = (q−1)·|PGL4(F_q)|·q⁴ = |GL4(F_q)|·q⁴,
|GL4(F_q)| = (q⁴−1)(q⁴−q)(q⁴−q²)(q⁴−q³),
```

つまり一様ランダムな三次形式が滑らかである確率の予測
`p_smooth(q) = |GL4(F_q)| q⁴ / q^20`。census の観測（滑らか数 / 標本数）と比べる:

| q | 観測 滑らか / n | 観測割合 | 予測 | z (二項) |
|---|---|---|---|---|
| 2 | 662 / 2200 | 0.3009 | 0.307617 | **−0.68** |
| 3 | 1354 / 2400 | 0.5642 | 0.563600 | **+0.06** |
| 4 | 831 / 1200 | 0.6925 | 0.689435 | **+0.23** |
| 5 | 674 / 900 | 0.7489 | 0.760637 | **−0.83** |

**全点で一致**（|z| ≤ 0.83）。census のサンプリング手続きと exact formula の正規化の
両方を独立に確認するチェックになっている（たとえば q=2 では 2^20 = 1,048,576 形式のうち
322,560 が滑らかと予測）。

## 2. q=3 の trace 残差も第2標本で再現しない

`K2911` では q=3 の trace レベル（t₁ のみ）で batch1 が p_tv .007 と境界的だった。

| 標本 | N | exact TV | p_tv | p_χ² |
|---|---|---|---|---|
| batch1 | 674 | 0.0596 | 0.007 | 0.115 |
| **batch2** | **680** | **0.0284** | **0.473** | **0.491** |
| 統合 | 1354 | **0.0174** | **0.643** | 0.816 |

- **batch2 単独で exact に整合**（p .473）、統合でも p .643。
- 統合データの size 比例は TV .0347, p_tv .067 で、exact のほうが良い（.0174, .643）。
- したがって K2910 で残っていた q=3 の残差は、bucket レベル（`K2911`）と同じく trace レベルでも
  **第1標本の揺れ**だった。exact formula は q=2,3,4,5 の bucket / trace の両方で整合。

## 検証

- ゲート `DASCHK/*`、テスト `DasConsistencyTests`。

## 限界

- 既存 census データの再集計。二項/多項の標本誤差のみを考慮。
- 表はモデル提供（`K2910`の限界と同じ）。ただし、ここでの一致も表の正しさの追加証拠。
