---
id: K3441
title: "SIGMA-MAX-COUNT（全称・R2-COUNT の σ=2h−2 スライスの閉形式と完全特徴付け: N(h,2h−2) = #{d : d|C', 1≤v₂(d)≤v₂(C')−1, d²<C'}・C'=h(h−1)((h−1)²+1)・N=0 ⟺ h≡3 (mod 4)・h≢3 (mod 4) では明示的 witness で N≥1）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- divisor-function
- parity
aliases:
- SIGMA-MAX-COUNT (proved, universal): R2-COUNT (K3440) の最大 σ スライス σ=2h−2 は g=2 に帰着し、X=2X'・Y=2Y' と置くと X'Y'=C'=h(h−1)((h−1)²+1)。偶奇条件 X≡Y (mod 4) は X'≡Y' (mod 2) で、C' 偶より両奇は不可能・同奇偶なら両偶、すなわち v₂-窓 1≤v₂(X')≤v₂(C')−1（M-H2-COUNT と同一パターン）。N(h,2h−2)=0 ⟺ v₂(C')=1 ⟺ h≡3 (mod 4)。h≢3 (mod 4) では N≥1 が明示的 witness（h 偶: d=2(h−1)・h≡1 (mod 4): d=(h−1)/2^{v₂(h−1)−1}）で構成できる。
relations:
- type: specializes
  target: K3440
  note: R2-COUNT の σ=2h−2 スライスの閉形式化・ゼロ判定の完全特徴付け
- type: extends
  target: K3439
  note: M-H2-COUNT の v₂-窓パターン（σ=h スライス）が g=2 のスライスでも同一構造で現れることを示す
- type: depends_on
  target: K3432
  note: MN-REDUCE・CASEA-WINDOW が前提
artifacts:
- path: research/experiments/kparam-thm-1050z-20261226/README.md
  role: experiment-report
  note: SIGMA-MAX-COUNT の定理・証明全文・機械検証（K3440 セクション後に追記）
- path: research/experiments/kparam-thm-1050z-20261226/scripts/sigmax.js
  role: verification
  note: R2-COUNT 約数公式 vs 閉形式の照合 + ゼロ判定 + witness 構成の直接検証（決定的）
- path: research/experiments/kparam-thm-1050z-20261226/outputs/sigmax-2-500.json
  role: data
  note: h=2..500 の照合結果（16,640・不一致 0・witness 373/373）
- path: research/experiments/kparam-thm-1050z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256（K3441 追加分を含む更新版・18 エントリ）
scope: SIGMA-MAX-COUNT は手証明（全称・初等・約数と偶奇のみ）。対象は Case-A root-2 積分 MN 解の σ=2h−2 スライス（h≥3・h=2 は σ=h の退化スライス）。機械検証（h=2..500・不一致 0・witness 373/373）は独立確認であって証明の必要条件ではない。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明（g=2 による same-parity 崩壊・v₂(C') の計算・ゼロ判定と witness 構成）+ 機械検証（h=2..500: 約数公式=閉形式=16,640・不一致 0・h≡3 (mod 4) で N≠0 の例外 0・h≢3 (mod 4) で N=0 の例外 0・witness 373/373 OK）
---

# K3441: σ = 2h−2 スライスの閉形式と完全特徴付け（SIGMA-MAX-COUNT）

## 概要

R2-COUNT (K3440) の最大 σ スライス σ = 2h−2 を閉形式化し、
ゼロ判定を完全に特徴付けた:

```
N(h, 2h−2) = #{d : d | C', 1 ≤ v₂(d) ≤ v₂(C')−1, d² < C'}
  where C' = h(h−1)((h−1)² + 1)
N(h, 2h−2) = 0 ⟺ h ≡ 3 (mod 4)
```

h ≢ 3 (mod 4) では明示的 witness（h 偶: d = 2(h−1)・
h ≡ 1 (mod 4): d = (h−1)/2^{v₂(h−1)−1}）で N ≥ 1 を構成できる。

機械検証: h=2..500 で約数公式 = 閉形式 = 16,640・不一致 0・
witness 373/373。

## 未解決（次課題）

1. 他の σ 族の閉形式（σ = 2・σ = h±2・g が小さい族の系統的分析）。
2. R2-GCD の gcd(tb,h) ≥ 2 と X の合同条件の関係の理論化
   （K3438/K3439/K3440 と共有）。
3. k の構造特徴付け（K3433/K3434 と共有・並走リスク注意）。
