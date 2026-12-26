---
id: K3442
title: "SIGMA-4-COUNT（全称・R2-COUNT の σ=2h−4 スライスの閉形式と完全特徴付け: h奇 ⟹ N=0（C''≡3 (mod 4) で mod-4 類が常に逆）・h偶=2k ⟹ N=#{d : d|4C'(k), 1≤v₂(d)≤v₂(C'(k))+1, d²<4C'(k)}・完全ゼロ判定 N=0 ⟺ h奇・witness d=h−2）"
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
- SIGMA-4-COUNT (proved, universal): R2-COUNT (K3440) の第2最大 σ スライス σ=2h−4（g=4）の完全決定。h 奇では σh ≡ 2 (mod 4) より X=2X'・Y=2Y'（X', Y' 奇）で X'Y' = C'' = h(h−2)((h−2)²+4)（奇・≡3 (mod 4) がすべての奇 h で成立）となり、偶奇条件 X' ≡ Y' (mod 4) が C'' ≡ 3 (mod 4) のために決して成立しない。h 偶 = 2k では σh ≡ 0 (mod 8) より X = 4X'・C = 64C'(k) で、v₂-窓 1 ≤ v₂(X') ≤ v₂(C'(k))+1 の閉形式（C'(k) = k(k−1)((k−1)²+1) は K3441 の定数）。完全ゼロ判定: N(h,2h−4) = 0 ⟺ h 奇（h ≥ 3）。h 偶では witness d = h−2 で N ≥ 1。
relations:
- type: specializes
  target: K3440
  note: R2-COUNT の σ=2h−4 スライスの閉形式化・ゼロ判定の完全特徴付け
- type: extends
  target: K3441
  note: σ=2h−2（g=2・ゼロ ⟺ h≡3 (mod 4)）に続き σ=2h−4（g=4・ゼロ ⟺ h奇）で上位2つの σ スライスが完全決定。h 偶の閉形式は K3441 の定数 C'(k) が h/2 で再帰的に現れる
- type: depends_on
  target: K3432
  note: MN-REDUCE・CASEA-WINDOW が前提
artifacts:
- path: research/experiments/kparam-thm-1050z-20261226/README.md
  role: experiment-report
  note: SIGMA-4-COUNT の定理・証明全文・機械検証（K3441 セクション後に追記）
- path: research/experiments/kparam-thm-1050z-20261226/scripts/sig4.js
  role: verification
  note: R2-COUNT 約数公式 vs 閉形式の照合 + ゼロ判定 + witness 構成の直接検証（決定的）
- path: research/experiments/kparam-thm-1050z-20261226/outputs/sig4-3-600.json
  role: data
  note: h=3..600 の照合結果（20,933・不一致 0・witness 299/299）
- path: research/experiments/kparam-thm-1050z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256（K3442 追加分を含む更新版・20 エントリ）
scope: SIGMA-4-COUNT は手証明（全称・初等・約数と偶奇のみ）。対象は Case-A root-2 積分 MN 解の σ=2h−4 スライス（h≥3）。機械検証（h=3..600・不一致 0・witness 299/299）は独立確認であって証明の必要条件ではない。g≥6 のスライスは対象外（g=6 帯 h=4..300 で総計 5,082・非零多数・今後の課題）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明（g=4 での mod-4 類の解析・C''≡3 (mod 4)・σh≡0 (mod 8) による v₂-窓・witness d=h−2 の構成）+ 機械検証（h=3..600: 約数公式=閉形式=20,933・不一致 0・h奇で N≠0 の例外 0・h偶で N=0 の例外 0・witness 299/299 OK）
---

# K3442: σ = 2h−4 スライスの閉形式と完全特徴付け（SIGMA-4-COUNT）

## 概要

R2-COUNT (K3440) の第2最大 σ スライス σ = 2h−4（g = 4）を閉形式化し、
ゼロ判定を完全に特徴付けた:

```
h 奇 (h ≥ 3):  N(h, 2h−4) = 0
h 偶 = 2k:     N(h, 2h−4) = #{d : d | 4C'(k), 1 ≤ v₂(d) ≤ v₂(C'(k))+1, d² < 4C'(k)}
完全ゼロ判定:  N(h, 2h−4) = 0 ⟺ h 奇
```

C'(k) = k(k−1)((k−1)²+1) は K3441 の定数（h/2 での再帰的出現）。
h 偶では witness d = h−2 で N ≥ 1。

機械検証: h=3..600 で約数公式 = 閉形式 = 20,933・不一致 0・
witness 299/299。

## 未解決（次課題）

1. g ≥ 6 のスライスの構造（g=6 帯 h=4..300 で総計 5,082・非零多数・
   same-parity 崩壊の一般条件の解明）。
2. R2-GCD の gcd(tb,h) ≥ 2 と X の合同条件の関係の理論化
   （K3438〜K3441 と共有）。
3. k の構造特徴付け（K3433/K3434 と共有・並走リスク注意）。
