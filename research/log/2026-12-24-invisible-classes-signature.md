# C12,C13,C14 が ordered-tuple characters に不可視な理由 (新ゴール round 41 / 丸 402–404, 2026-12-24)

round 41 は K3119 の support {C12,C13,C14} の理由を fixed-count signature row の
一意性で説明した (K3120)。

## K3120: invisible classes (invisible_classes_signature.py)

- **C14 は唯一の all-zero row** (10 schemes 全て π_S=0)。
- **C12,C13 は唯一の重複 row ペア** (row = tri45 のみ1)。
- ordered-tuple character は r(C) のみの関数 ⇒ C14 を無視、C12/C13 を区別できない。
  これが K3118/K3119 の support {C12,C13,C14} の理由。
- 一方 subset/multiset は cycle 長を見るので分離:
  - **C12 vs C13**: tri45 k=2 で 4 vs 0 (最小 k)。
  - **C14**: tri45 k=3 で 3 (C14 の cycle type 9³; 最小 k)。
- 検証: unique zero row, unique duplicate pair, tri45-only row, witnesses —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3092/K3094/K3119 と整合)。

## 検証・数値

- **932 ゲート 0 失敗** (前回 929 + INVCLASS 3)、**609 テスト OK** (前回 606 + 3)。
- K3120 validation エラー 0 (relation type `explains`→`extends` 修正)。
- 新規 K: **K3120**。
- 新規 script: `invisible_classes_signature.py`;
  出力: `output/invisible_classes_signature.{json,log}`,
  `output/run_round41_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. C14 (order9, 9³) の class / C12,C13 pair の幾何的意味。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `invisible_classes_signature.py`
- `output/invisible_classes_signature.{json,log}`, `output/run_round41_checks.log`
- K: `research/knowledge/items/K3120-invisible-classes-signature-c12-c13-c14.md`
