# Aut(distance2 graph)=Aut(Schlafli−9K3)=S_40 order1296; 全 isos 1296 (新ゴール round 68 / 丸 458–460, 2026-12-24)

round 68 は K3157/K3158/K3159 の distance2 graph B と S=Schläfli−9K3 について、
Aut(B), Aut(S) を計算し、S_40 (ovoid stabilizer order1296) と同定した (K3160)。

## K3160: automorphism groups (ovoid40_automorphisms.py)

- networkx GraphMatcher: **|Aut(B)|=1296**, **|Aut(S)|=1296**。
- **S_40 (order1296) の B 上作用**: transitive (orbit27), faithful (kernel1)
  → image order1296 ⇒ **Aut(B)=S_40**。
- **B→S の全 isomorphism = 1296** (=|Aut(B)|); うち **group-preserving 3**
  (K3158; 割合1/432)。
- 検証: AutB/AutS/S40 order, orbits/kernel, total isos/group3 — checks all True。
- 注: Aut count は networkx (`uv run --with networkx python ovoid40_automorphisms.py`);
  S40 action 等は pure Python。独立 DSH subagent 再計算は未依頼。

## 検証・数値

- **1016 ゲート 0 失敗** (前回 1013 + GQ40AUT 3)、**693 テスト OK** (前回 690 + 3)。
- K3160 validation エラー 0。
- 新規 K: **K3160**。
- 新規 script: `ovoid40_automorphisms.py`;
  出力: `output/ovoid40_automorphisms.{json,log}`,
  `output/run_round68_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. Aut(B)=S_40 の純粋 Python/群論的証明; s (C11) の共役位置。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ovoid40_automorphisms.py`
- `output/ovoid40_automorphisms.{json,log}`, `output/run_round68_checks.log`
- K: `research/knowledge/items/K3160-srg40-automorphism-groups-s40-total-isos-1296.md`
