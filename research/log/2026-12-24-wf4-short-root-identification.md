# H の24-line orbit = F4 の24 short roots; K = long-root W(D4) (新ゴール round 53 / 丸 428–430, 2026-12-24)

round 53 は K3140 の H≅W(F4), K≅W(D4) を permutation action で直接比較し、
H の24-line orbit が F4 の24 short roots、K が long-root W(D4) であることを
cycle-type distribution の完全一致で示した (K3141)。

## K3141: W(F4) short-root identification (wf4_short_root_identification.py)

- F4 roots (scaled): short=24 (8+16), long=24。
- **H の24-line orbit**: cycle-type **19 types**、W(F4) の24 short roots 作用と
  全1152要素で分布完全一致。
- **K の24-line orbit**: cycle-type **8 types**、WD4 (long-root reflections,
  order192) の24 short roots 作用と分布完全一致; orbits **8+8+8**。
- H24/WF4 short は transitive 24; K24/WD4 short は 8+8+8。
- 検証: H24=WF4 short, K24=WD4 short, transitive, 8+8+8, WD4 order192 —
  checks all True。
- よって H の24点作用は **F4 short-root action**、K は **normal W(D4)** (long root
  reflections) と同定。残り3点 (plane41 の3線) は H/K≅S3 の自然3点作用。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3129/K3138/K3140 と整合)。

## 検証・数値

- **971 ゲート 0 失敗** (前回 968 + WF4SHORT 3)、**648 テスト OK** (前回 645 + 3)。
- K3141 validation エラー 0。
- 新規 K: **K3141**。
- 新規 script: `wf4_short_root_identification.py`;
  出力: `output/wf4_short_root_identification.{json,log}`,
  `output/run_round53_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 24 lines ↔ 24 short roots の explicit bijection / H の3線作用との整合。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `wf4_short_root_identification.py`
- `output/wf4_short_root_identification.{json,log}`, `output/run_round53_checks.log`
- K: `research/knowledge/items/K3141-wf4-short-root-action-identification.md`
