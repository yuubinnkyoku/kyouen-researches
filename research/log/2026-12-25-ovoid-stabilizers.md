# GQ(4,2) ovoid 2 orbit の stabilizer 構造 (新ゴール round 60 / 丸 442–444, 2026-12-24)

round 60 は K3148 の ovoid 2 orbits (40,160) の stabilizer を全列挙し、
order distribution・45 planes への orbits・9点/27 lines への推移性を調べた (K3149)。

## K3149: ovoid stabilizers (ovoid_stabilizers.py)

| orbit size | \|S\| | 45 planes orbits | 9 ovoid points | 27 lines | element orders |
|---:|---:|---|---|---|---|
| **40** | **1296** | **9+36** | transitive (9) | transitive (27) | 1:1,2:117,3:98,4:54,6:450,8:324,9:144,12:108 |
| **160** | **324** | **9+9+27** | transitive (9) | transitive (27) | 1:1,2:63,3:44,6:180,9:36 |

- 両 stabilizer とも O の9点に推移的、27 lines にも推移的。
- **45 planes への orbit が2 orbit を区別**: 40-orbit stabilizer は 9+36、
  160-orbit stabilizer は 9+9+27。
- 検証: orders1296/324, order distributions, plane orbits, 9-point/27-line
  transitive — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3146 と整合)。

## 検証・数値

- **992 ゲート 0 失敗** (前回 989 + GQOVSTAB 3)、**669 テスト OK** (前回 666 + 3)。
- K3149 validation エラー 0。
- 新規 K: **K3149**。
- 新規 script: `ovoid_stabilizers.py`;
  出力: `output/ovoid_stabilizers.{json,log}`,
  `output/run_round60_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. stabilizer 1296/324 の抽象群同定; 40-orbit ovoid の幾何的特徴付け。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ovoid_stabilizers.py`
- `output/ovoid_stabilizers.{json,log}`, `output/run_round60_checks.log`
- K: `research/knowledge/items/K3149-ovoid-stabilizers-structure.md`
