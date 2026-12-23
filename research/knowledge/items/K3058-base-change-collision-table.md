---
id: K3058
title: "**base change は zeta 型を合流させるだけ: 24 gcd 型の collision table**: gcd(d,360)=g に対し 25 類は class(g^g) で合流し、像の数は 25→11(g=2)→13(g=3)→7(g=4)→23(g=5)→6(g=6)→…→1(g=360)。18 F2 類 (36 形) の zeta 型数は 18,10,12,7,17,6,6,11,9,4,… で tower の Frobenius 類数 (全 69 field) と一致。**300 類ペアの初合流 d 分布** {2:27,3:19,4:29,5:2,6:67,8:9,9:4,10:8,12:69,15:5,18:11,20:8,24:12,30:15,36:6,40:2,45:1,60:4,72:1,90:1} (最大 90)。36 形 630 ペア中 32 ペアは q=2 で既に isospectral (同 F2 類)、残りは base change で合流。g|h ⇒ partition_h は partition_g より粗い (0 違反)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "base change merges zeta types: 24 gcd-type collision table; images of 25 classes 25,11,13,7,23,6,6,12,10,4,..."
- "first base-change degree where two W(E6) classes become isospectral: distribution max 90; C1/C2 merge at d=2 and separate again at d=3"
- "630 pairs of F2 forms: 32 already isospectral at q=2; all merge by first-degree <= 90"
- "18 F2 class zeta-type counts over q=2^d match tower n_frobenius_classes for all 69 fields"
relations:
- type: extends
  target: K3054
  note: "L_C の zeta 型が base change d で L_{C^d} になることの collision 解析"
- type: extends
  target: K3055
  note: "36 F2 形の 18 zeta 型が base change でさらに合流; 多重度分布の変化表"
- type: extends
  target: K3005
  note: "細分順序束 (gcd の整除) と整合: g|h ⇒ partition_h が粗い (0 違反)"
- type: related
  target: K3003
  note: "class(g^d) の gcd(d,360) 依存 (24 型) をそのまま zeta 型に適用"
- type: related
  target: K3020
  note: "q=2,4,8,16,32,64 の twist 数 (F_q 形数) と zeta 型数の関係"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/zeta_base_change_collisions.py
  role: solver
  note: "24 gcd 型ごとの 25/18/36 の像分割・衝突群・最大群; 300/153/630 ペアの初合流 d 分布; tower nfrob 照合"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_base_change_collisions.json
  role: data
  note: "rows 24 (gcd_type, n_images_*, collision_group_sizes_*, collision_groups_*, largest_*), tower_fields 69, first_merge_degree_* hist, first_merge_examples_*, checks 7 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_base_change_collisions.log
  role: log
  note: "実行ログ: 24 型の像数、refinement True, tower nfrob==zeta types True, first merge hist, q2 pairs 32"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ZETABC/* ゲート"
---

## 設定

K3054: 25 個の L_C は相異なる。base change F_{2^d}/F_2 でクラスは C → C^d := class(g^d)、
zeta 型は L_C → L_{C^d} に変わる。K3003 により C^d は gcd(d,360)=g のみに依存する。
本項目は g ごとに「どのクラスが同じ zeta 型に合流するか」を全 24 型で計算する。

## 結果 (zeta_base_change_collisions.py)

24 gcd 型 (g | 360) ごとの像の数:

| g | 25 類の像数 | 18 F2 類 (=36 形) の zeta 型数 | 25 類の衝突群サイズ (大→小) |
|---:|---:|---:|---|
| 1 | 25 | 18 | — |
| 2 | 11 | 10 | 5,4,4,3,2,2 |
| 3 | 13 | 12 | 4,4,3,2,2,2,2 |
| 4 | 7 | 7 | 9,5,4,3,2 |
| 5 | 23 | 17 | 2,2 |
| 6 | 6 | 6 | 15,4,2,2 |
| 8 | 6 | 6 | 10,5,4,3,2 |
| 9 | 12 | 11 | 5,4,3,2,2,2,2 |
| 10 | 10 | 9 | 7,4,4,3,2 |
| 12 | 4 | 4 | 21,2 |
| 15 | 11 | 10 | 5,4,4,2,2,2,2 |
| 18 | 5 | 5 | 16,4,2,2 |
| 20 | 6 | 6 | 11,5,4,3 |
| 24 | 3 | 3 | 22,2 |
| 30 | 5 | 5 | 17,4,2 |
| 36 | 3 | 3 | 22,2 |
| 40 | 5 | 5 | 12,5,4,3 |
| 45 | 10 | 9 | 6,4,4,2,2,2,2 |
| 60 | 3 | 3 | 23 |
| 72 | 2 | 2 | 23,2 |
| 90 | 4 | 4 | 18,4,2 |
| 120 | 2 | 2 | 24 |
| 180 | 2 | 2 | 24 |
| 360 | 1 | 1 | 25 |

- `n_images_18` (=36 形の zeta 型数) は全 69 field で保存 Frobenius 類数
  (`tower_summary.n_frobenius_classes` 64 + 追加 5 field の `classes.n`) と一致。
  q=2 (g=1): 18 型; q=4 (g=2): 10; q=8 (g=3): 12; q=16 (g=4): 7; q=32 (g=5): 17;
  q=64 (g=6): 6; …; d=360 (g=360): 1。
- **細分**: g|h ⇒ partition_h は partition_g より粗い (0 違反; 全 g|h ペアで確認)。
  実際 f_h = f_{h/g}∘f_g。よって base change は zeta 型を「合流させる」だけで、
  新しい型を生まない。
- **初合流 d** (d≥1 で初めて class(g_i^d)=class(g_j^d) となる最小 d):
  - 25 類 300 ペア: {2:27, 3:19, 4:29, 5:2, 6:67, 8:9, 9:4, 10:8, 12:69,
    15:5, 18:11, 20:8, 24:12, 30:15, 36:6, 40:2, 45:1, 60:4, 72:1, 90:1}
    (合計 300; 最大 90)。
  - 18 F2 類 153 ペア: {2:11, 3:7, 4:10, 5:1, 6:31, 8:4, 9:2, 10:3, 12:33,
    15:4, 18:8, 20:4, 24:10, 30:12, 36:4, 40:2, 45:1, 60:4, 72:1, 90:1}。
  - 36 F2 形 630 ペア: {1:32, 2:29, 3:13, 4:28, 5:2, 6:69, 8:30, 9:4, 10:6,
    12:127, 15:10, 18:26, 20:12, 24:114, 30:42, 36:18, 40:24, 45:4, 60:24,
    72:12, 90:4}。**32 ペアは q=2 で既に isospectral** (同一 F2 類; K3055 の
    多重度から Σ C(n_i,2) = 8+3+6+15 = 32)。
  - 初合流は一過的: 例 C1/C2 は d=2 で C1 に合流するが d=3 では C1/C2 に
    分離する (d の倍数上では合流が持続する: (g^d)^m = g^{dm})。
- 例: g=2 (F4) の 25 類→11 像; 最大衝突群 5 (C1,C2,C3,C16,C17 がすべて C1 に)。
  g=360 (d=360) は全クラス C1 に合流 (自明)。
- 全 collision 群 (クラス名・36 形 reps 込み) は JSON の `collision_groups_25/18/36`。

## 検証

- ゲート `ZETABC/*` 2 個、テスト `ZetaBaseChangeCollisionTests`。
- lead 計算 + 全 69 field との nfrob 照合。
- opencode muse のフォローアップ提案 (base-change collision table) に基づく;
  lead が全 24 型・全ペアを計算。

## 限界

- zeta 型の合流を class 写像から計算したもので、幾何的な F_q-同型類の合流
  (twist 数の変化) とは別の概念 (K3020 の twist 数は F_q-同型類の数)。
- 「初合流 d」は一過的であり、d の順序に単調ではない (整除束に沿ってのみ単調)。
- q = 2^d の tower のみ (gcd(d,360) 型の分類は任意の d に適用可能だが、
  点カウント側の検証は 2-power のみ)。
