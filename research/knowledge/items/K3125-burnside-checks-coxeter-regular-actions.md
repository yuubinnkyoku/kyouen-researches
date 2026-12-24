---
id: K3125
title: "**Coxeter / Coxeter² / regular9 の巡回作用の Burnside 検算**: g=C13 (order12), C12 (order6), C14 (order9) について固定点数表 #Fix_S(g^d) (d=0..order−1) を計算し、**Burnside 平均 (1/order)Σ_d #Fix_S(g^d) が K3124 の orbit 数と全 3類×10集合で一致**。例: C13 lines の固定点数 [27,0,0,3,0,0,3,0,0,3,0,0] → 36/12=3; C14 lines [27,0,…,0] →27/9=3; C12 lines →5。C13/C14 の power class 列も記録。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "Burnside orbit counts for Coxeter C13, Coxeter^2 C12 and regular order-9 C14 actions match K3124 orbit counts for all 3 classes x 10 sets"
- "C13 lines fixed counts by power: [27,0,0,3,0,0,3,0,0,3,0,0]; C14 lines: only identity fixes 27 points"
- "C13 powers: C1,C13,C12,C4,C11,C13,C3,C13,C11,C4,C12,C13; C14 powers: C1,C14,C14,C11,C14,C14,C11,C14,C14"
relations:
- type: extends
  target: K3124
  note: "orbit count 表の Burnside 検算; 固定点数表 #Fix_S(g^d) を追加"
- type: related
  target: K3122
  note: "C13=Coxeter, C12=Coxeter², C14=regular order9"
- type: related
  target: K3069
  note: "cycle type からの fixed counts / orbit counts"
- type: related
  target: K3092
  note: "power maps / classpow"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/coxeter_burnside_checks.py
  role: solver
  note: "C13/C12/C14 の全べきの class と fixed counts を計算; Burnside 平均と K3124 orbit counts を照合"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/coxeter_burnside_checks.json
  role: data
  note: "per_class (order, power_classes, fixed_counts_by_power, burnside_orbit_counts, matches_K3124), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/coxeter_burnside_checks.log
  role: log
  note: "実行ログ: C13/C14 lines fixed by power / checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "COXBURN/* ゲート (追加予定)"
---

## 設定

K3124 の Coxeter C13 (order12), C12 (order6), C14 (order9) の orbit 数が
Burnside の式

    #orbits_S(g) = (1/ord(g)) Σ_{d=0}^{ord(g)−1} #Fix_S(g^d)

と一致するか、全 3 類×10 集合で照合。`g^d` は classpow、Fix は π_S。

## 結果 (coxeter_burnside_checks.py)

- **全 3 類 × 10 集合で Burnside 平均 = K3124 orbit 数** (30/30 一致)。
- 例：
  - C13 lines: fixed counts by power d=0..11 =
    `[27,0,0,3,0,0,3,0,0,3,0,0]` → 36/12=**3**。
  - C14 lines: `[27,0,0,0,0,0,0,0,0]` → 27/9=**3** (nonidentity powers free)。
  - C12 lines: Burnside average **5**。
- C13 power classes: `C1,C13,C12,C4,C11,C13,C3,C13,C11,C4,C12,C13`。
- C14 power classes: `C1,C14,C14,C11,C14,C14,C11,C14,C14`。
- C12 power classes: order6 (C1,C12,C11,C3,C11,C12)。
- 検証: Burnside matches (30), power class lists, lines averages (3,3,5) —
  checks all True。
- 独立 DSH subagent `row3-verifier` に K3112/K3117/K3118/K3119/K3120/K3122/K3124
  の再検証を依頼 (K3125 は lead; 結果追記予定)。

## 検証

- ゲート `COXBURN/*` (run.py)、テスト `CoxeterBurnsideTests`。

## 限界

- Burnside 検算は K3124 の orbit 数データとの整合; 新規の幾何的主張はない。
- 独立検証は row3-verifier 依頼中 (K3125 自体は lead)。
