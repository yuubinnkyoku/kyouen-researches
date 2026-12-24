---
id: K3123
title: "**mixed fourth cumulants の全正値性**: 10 自然集合の X_S について、全 **715** 個の mixed fourth cumulants κ(X_a,X_b,X_c,X_d) (4 positions の全 set partition の Möbius 和) が **Haar と q=2 の両方で厳密に正** (zeros/negatives 0)。Haar min=57, max=811530 (single sixerline κ4); q2 min=1561/256≈6.0977, max=3248251/128≈25377。よって 1–4 次の全 joint cumulants (single/mixed) が Haar/q2 で正 (K3121 の third と合わせて)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "all 715 mixed fourth cumulants of the 10 configuration counts are strictly positive at Haar and q=2"
- "Haar fourth cumulant min 57 max 811530; q=2 min 1561/256 max 3248251/128"
- "joint cumulants of orders 1 through 4 are all positive for configuration counts at Haar and q=2"
relations:
- type: extends
  target: K3121
  note: "K3121 の mixed third cumulants (220) を mixed fourth (715) に拡張"
- type: related
  target: K3085
  note: "分布多項式 / 高次モーメント"
- type: related
  target: K3110
  note: "同じ Haar/q=2 weights; cumulants の正値性"
- type: related
  target: K3115
  note: "同 round の条件付き分散; joint cumulants と対照"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/fourth_cumulants.py
  role: solver
  note: "全715 mixed fourth cumulants を set partition Möbius 公式で exact Fraction 計算; sign census と min/max"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/fourth_cumulants.json
  role: data
  note: "mixed_fourth_cumulants (Haar/q2 715 each), summary (min/max/positive/zero/negative), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/fourth_cumulants.log
  role: log
  note: "実行ログ: min/max/sign census/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CUMUL4/* ゲート (追加予定)"
---

## 設定

X_S=π_S(C) の 4 次 joint cumulant を

    κ(X_a,X_b,X_c,X_d) = Σ_{π partition of 4 positions}
        (|π|−1)! (−1)^{|π|−1} ∏_{B∈π} E[∏_{i∈B} X_i]

で計算 (multiset a≤b≤c≤d; C(10+4−1,4)=715 cases; Haar / q=2 weights)。

## 結果 (fourth_cumulants.py)

- **全 715 mixed fourth cumulants が Haar・q=2 両方で厳密に正**:
  - Haar: 715 positive, 0 zero, 0 negative; **min=57, max=811530**。
  - q=2: 715 positive, 0 zero, 0 negative; **min=1561/256≈6.0977,
    max=3248251/128≈25377**。
- single κ4 (S^4) は K3121 の Haar κ4 と一致
  (lines59, ds91, tri133, sixers1104, int9249, skew54464, pairs392273,
  flags9249, sixerline811530, dsline811530)。
- K3121 (third cumulants 220 個正) と合わせて、**1–4 次の全 joint cumulants
  (single/mixed) が Haar/q2 で正**。
- 検証: counts715 both, all positive both, no zero/negative, single κ4 expected
  — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3121/K3085 と整合)。

## 検証

- ゲート `CUMUL4/*` (run.py)、テスト `FourthCumulantsTests`。

## 限界

- 正値性は有限計算 (Haar/q2) のみ; 一般の q や一般の集合族では未証明。
- 5 次以上は未計算。
- 独立検証は未依頼。
