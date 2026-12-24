# 200 ovoids は40個の parallel classes (5 disjoint ovoids) に分解 (新ゴール round 70 / 丸 462–464, 2026-12-24)

round 70 は K3161 の S_40 orbit 分解から、200 ovoids が **40個の parallel classes**
(5個の pairwise disjoint ovoids、45 planes を分割) に分かれることを示した (K3165)。

## K3165: ovoid parallel classes (ovoid_parallel_classes.py)

- 40-orbit O の disjoint 4-orbit (S_40 orbit size4) + O = **5 disjoint ovoids
  (各9点) が45 planes を分割** → **ovoidal parallel class**。
- W(E6) で移して **40 distinct parallel classes**。
- 各 class: **40-orbit から1個 + 160-orbit から4個**。
- **200 ovoids の各々がちょうど1 class に属する** (sum incidences 200; 40·5=200,
  40·1=40, 40·4=160)。
- 検証: base partition45, 40 classes, each5 disjoint union45, orbit type,
  each ovoid once, incidences200 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3161 と整合)。

## 検証・数値

- **1022 ゲート 0 失敗** (前回 1019 + GQ40PAR 3)、**699 テスト OK** (前回 696 + 3)。
- K3165 validation エラー 0。
- 新規 K: **K3165**。
- 新規 script: `ovoid_parallel_classes.py`;
  出力: `output/ovoid_parallel_classes.{json,log}`,
  `output/run_round70_checks.log`。
- 注: 当初 K3162 予定だったが、他レーンが K3162–K3164 を使用したため **K3165** とした。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. parallel classes の幾何的解釈 / ovoidal resolution。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ovoid_parallel_classes.py`
- `output/ovoid_parallel_classes.{json,log}`, `output/run_round70_checks.log`
- K: `research/knowledge/items/K3165-ovoid-parallel-classes-40-of-5.md`
