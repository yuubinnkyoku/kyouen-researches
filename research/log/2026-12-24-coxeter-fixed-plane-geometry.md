# Coxeter 固定 tritangent plane と regular9 の cycle 幾何 (新ゴール round 47 / 丸 414–416, 2026-12-24)

round 47 は K3124/K3125 の fixed counts/cycle type から、C13=Coxeter の固定
tritangent plane と C14=regular order9 の 3-cycle 構造を読んだ (K3128)。

## K3128: Coxeter fixed-plane geometry (coxeter_fixed_plane_geometry.py)

- **C13 (Coxeter)**: tri45 に **1** 点固定・lines 0 固定; lines cycle type **[12,12,3]**。
  - 唯一の固定 tritangent plane の3線は置換される; 固定 line なし ⇒3-cycle;
    3-cycle は1個だけ ⇒ **その3線 = 唯一の3-cycle**。他の24 lines は2つの12-cycle。
- **C12=C13²**: tri45=1・lines=0; lines **[6⁴,3]**。C13 の唯一の固定平面は
  C12 も固定 (どちらも固定平面1) ⇒ 3-cycle は同じ平面の3線; 他は6-cycle×4。
- **C14 (regular order9)**: tri45=0・lines=0; tri45 **[9⁴,3³]**; lines [9³] (free)。
  - **9 tritangents が3つの3-cycle** = **C14³=C11 の固定点**; C11 (order3) は
    tri45 に **9点**固定・lines 0。
- 検証: fixed tri/line, cycle types, 3-cycle count9=C11 fixed9, C13/C12 unique plane —
  checks all True。
- 独立 DSH subagent: row3-verifier は partial (K3112/K3117 CONFIRM, K3118以降 fail);
  K3128 は lead exact integer (K3092/K3124/K3125 と整合)。

## 検証・数値

- **950 ゲート 0 失敗** (前回 947 + COXGEO 3)、**627 テスト OK** (前回 624 + 3)。
- K3128 validation エラー 0。
- 新規 K: **K3128**。
- 新規 script: `coxeter_fixed_plane_geometry.py`;
  出力: `output/coxeter_fixed_plane_geometry.{json,log}`,
  `output/run_round47_checks.log`。
- 注: 当初 K3126 として push したが、他レーンが `K3126-oddq-twin-delta-bridge.md`
  を追加したため、**K3128 へ再採番** (自分のファイル・参照のみ更新; 他レーンの
  K3126 は変更せず; K3127 も他レーン使用済み)。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 固定平面の明示同定 (どの tritangent か) と幾何的応用。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `coxeter_fixed_plane_geometry.py`
- `output/coxeter_fixed_plane_geometry.{json,log}`, `output/run_round47_checks.log`
- K: `research/knowledge/items/K3128-coxeter-fixed-plane-geometry.md`
