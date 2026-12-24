# explicit Coxeter element と固定 tritangent plane (新ゴール round 48 / 丸 416–418, 2026-12-24)

round 48 は K3128 の Coxeter 固定平面・3-cycle を、W(E6) の実際の 27-line
permutation で明示化した (K3129)。

## K3129: explicit Coxeter action (explicit_coxeter_action.py)

- `e6.generators()` の random product (seed1) から:
  - **p**: order12, lines cycle type [12,12,3] → Coxeter (C13)。
    45 planes cycle type [12,12,6,6,4,4,1] → **固定 plane は唯一 index 41**;
    **その lines は [9,14,15]**。
    p の lines 上の唯一の3-cycle は **[[9,14,15]]** で固定 plane の3線と一致。
  - **p² (C12)**: order6, lines [6,6,6,6,3]; 同じ unique plane (41) を固定;
    3-cycle も [9,14,15]; planes cycle type [6,6,6,6,3,3,3,3,2,2,2,2,1]。
  - **q**: order9, lines [9,9,9] → regular order9 (C14); **fixed plane 0**;
    planes cycle type [9⁴,3³]; q³ (order3, C11) が固定する **9 planes** が
    ちょうど q の 3-cycle planes と一致。
- 検証: p order12/ct, unique plane/ct, 3-cycle=plane lines, p² same plane,
  q order9/no fixed plane/ct, q³ fixed9=3-cycle planes — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead; e6 generators と一致)。

## 検証・数値

- **953 ゲート 0 失敗** (前回 950 + EXCOX 3)、**630 テスト OK** (前回 627 + 3)。
- K3129 validation エラー 0。
- 新規 K: **K3129**。
- 新規 script: `explicit_coxeter_action.py`;
  出力: `output/explicit_coxeter_action.{json,log}`,
  `output/run_round48_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 固定 plane (index 41, lines [9,14,15]) の幾何的特徴・他の構造との関係。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `explicit_coxeter_action.py`
- `output/explicit_coxeter_action.{json,log}`, `output/run_round48_checks.log`
- K: `research/knowledge/items/K3129-explicit-coxeter-element-fixed-plane.md`
