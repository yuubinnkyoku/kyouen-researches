# Coxeter / regular9 巡回作用の Burnside 検算 (新ゴール round 46 / 丸 412–414, 2026-12-24)

round 46 は K3124 の Coxeter/Coxeter²/regular9 の orbit 数を Burnside の式で
検算し、固定点数表 #Fix_S(g^d) を記録した (K3125)。

## K3125: Burnside checks (coxeter_burnside_checks.py)

- g=C13 (order12), C12 (order6), C14 (order9) について、**全 3類×10集合** で
  **(1/ord(g))Σ_d #Fix_S(g^d) = K3124 orbit 数** が一致 (30/30)。
- 例:
  - C13 lines: fixed counts by power d=0..11 = **[27,0,0,3,0,0,3,0,0,3,0,0]**
    → 36/12 = **3**。
  - C14 lines: **[27,0,0,0,0,0,0,0,0]** → 27/9 = **3** (nonidentity free)。
  - C12 lines: Burnside average **5**。
- C13 power classes: C1,C13,C12,C4,C11,C13,C3,C13,C11,C4,C12,C13。
- C14 power classes: C1,C14,C14,C11,C14,C14,C11,C14,C14。
- C12 power classes: order6。
- 検証: Burnside matches (30), power class lists, lines averages — checks all True。
- 独立 DSH subagent `row3-verifier` に K3112/K3117/K3118/K3119/K3120/K3122/K3124
  の再検証を依頼。**partial**: W(E6) を Cartan lattice から再構成 (51840, 25 classes,
  census 25×10 zero mismatch, character table 一致)、**K3112/K3117 は CONFIRM**;
  その後 K3118 以降の exact rank 計算で slow→subagent は PI_AI_ERROR で失敗し、
  完全 report は未完了。partial result/note を repo に保存。
  (K3125 は lead exact integer。)

## 検証・数値

- **947 ゲート 0 失敗** (前回 944 + COXBURN 3)、**624 テスト OK** (前回 621 + 3)。
- K3125 validation エラー 0。
- 新規 K: **K3125**。
- 新規 script: `coxeter_burnside_checks.py`;
  出力: `output/coxeter_burnside_checks.{json,log}`,
  `output/run_round46_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. Coxeter/regular の作用と幾何の橋渡し; C14 regular element の役割。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `coxeter_burnside_checks.py`
- `output/coxeter_burnside_checks.{json,log}`, `output/run_round46_checks.log`
- K: `research/knowledge/items/K3125-burnside-checks-coxeter-regular-actions.md`
