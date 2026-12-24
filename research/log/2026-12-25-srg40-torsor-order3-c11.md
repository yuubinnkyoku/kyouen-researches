# 3個の group-preserving distance2 iso は order3 W(E6) 要素 (C11) の torsor (新ゴール round 67 / 丸 456–458, 2026-12-24)

round 67 は K3158 の3個の group-preserving isomorphisms の pair 合成を解析し、
order3 W(E6) 要素 s (class C11) の torsor であることを示した (K3159)。

## K3159: torsor order3 C11 (ovoid40_canonical_iso_torsor.py)

- 3個の iso の任意の pair 合成 s=iso_j∘iso_i^{-1} は **order3**;
  3 pair の合成集合は **{s,s²}** (2個)。
- s の27 lines 上の cycle type = **3⁹**; 9個の3-cycle は **O の9 plane-triangles
  と完全一致**。
- s は **O の9 planes を全て固定** (各 plane の3 lines を3-cycle)。
- 45 planes への作用: **9 fixed +12 3-cycles**。
- **s∈W(E6)**; 27-line 3⁹ と tri45 `9 fixed +12 3-cycles` から **class C11**
  (order3, tri45 fixed9) と同定。
- よって3 iso は order3 要素 s の torsor。
- 検証: pair orders, {s,s²}, line cycles3⁹=O planes, s fixes O, s∈W,
  plane cycle type, class C11 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3148/K3158 と整合)。

## 検証・数値

- **1013 ゲート 0 失敗** (前回 1010 + GQ40TORSOR 3)、**690 テスト OK** (前回 687 + 3)。
- K3159 validation エラー 0。
- 新規 K: **K3159**。
- 新規 script: `ovoid40_canonical_iso_torsor.py`;
  出力: `output/ovoid40_canonical_iso_torsor.{json,log}`,
  `output/run_round67_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. s (C11) の具体的共役位置/幾何的意味; 全 iso 数。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `ovoid40_canonical_iso_torsor.py`
- `output/ovoid40_canonical_iso_torsor.{json,log}`, `output/run_round67_checks.log`
- K: `research/knowledge/items/K3159-srg40-canonical-isos-torsor-order3-c11.md`
