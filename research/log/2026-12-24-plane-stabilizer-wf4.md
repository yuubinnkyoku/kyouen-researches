# plane41 stabilizer H ≅ W(F4), line kernel K ≅ W(D4) (新ゴール round 52 / 丸 426–428, 2026-12-24)

round 52 は K3137 の plane41 stabilizer (order1152) の内部構造を解析し、
**H ≅ W(F4)**、**K ≅ W(D4)** の強い同定証拠を得た (K3140)。

## K3140: plane stabilizer (plane_stabilizer_wf4.py)

- W(E6) 51840 を列挙; plane41 stabilizer **H order=1152**。
- H は plane の3線 [9,14,15] を置換 → H→S3 全射 (image order6);
  kernel **K order=192**。
- H の 27 lines orbits: **[24,3]**; K の orbits: **8,8,8,1,1,1**
  (3 plane lines は固定; 他24は3つの8-orbit)。
- **element-order distribution**:
  - H = W(F4): {1:1,2:139,3:80,4:228,6:464,8:144,12:96}
  - K = W(D4): {1:1,2:43,3:32,4:84,6:32}
- **conjugacy classes**:
  - H/W(F4): **25 classes**, class-size multisets 完全一致。
  - K/W(D4): **13 classes**, class-size multisets 完全一致。
- center: |Z(H)|=2, |Z(W(F4))|=2。
- よって **H ≅ W(F4), K ≅ W(D4)** (order/order-dist/classes/center の全一致;
  明示同型写像は未構成)。
- 検証: orders/image/line orbits, order distributions, classes/sizes, centers —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3129/K3133/K3137 と整合)。

## 検証・数値

- **968 ゲート 0 失敗** (前回 965 + WF4STAB 3)、**645 テスト OK** (前回 642 + 3)。
- K3140 validation エラー 0。
- 新規 K: **K3140**。
- 新規 script: `plane_stabilizer_wf4.py`;
  出力: `output/plane_stabilizer_wf4.{json,log}`,
  `output/run_round52_checks.log`。
- 注: 当初 K3138 として push したが、他レーンが K3138-oddq-shadow-kernel-identity と
  K3139 を使用したため **K3140 へ再採番** (自分のファイル・参照のみ更新)。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. H≅W(F4), K≅W(D4) の explicit isomorphism / F4 root subsystem の同定。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `plane_stabilizer_wf4.py`
- `output/plane_stabilizer_wf4.{json,log}`, `output/run_round52_checks.log`
- K: `research/knowledge/items/K3140-plane-stabilizer-wf4-kernel-wd4.md`
