# ordered-tuple (tensor-power) schemes の格子 (新ゴール round 28 / 丸 376–378, 2026-12-24)

round 28 は ordered k-tuples の permutation characters (`π^k` と falling factorial `(π)_k`)
を 25 既約に分解し、subset/multiset (rank25, index2) とは異なる
**rank23, SNF [1²¹,3,30], index90** の格子を張ることを見つけた (K3103)。

## K3103: ordered-tuple schemes (ordered_tuple_scheme_lattice.py)

- all ordered k-tuples: `T_{S,k}(C)=π_S(C)^k`;
  ordered distinct k-tuples: `D_{S,k}(C)=(π_S(C))_k`。
  10 schemes × k=1..12 = 各120 chars を 25 既約に分解。
- **両者 (および union) は同じ rank23 格子**。
- **SNF = [1²¹, 3, 30]**, product = **90 = 2·3²·5** (index90)。
  - p-divisible counts: 2:1, 3:2, 5:1。
- **support union = 全 25 既約** (全既約が現れるが rank23; 直交補空間 dim2)。
- **rank mod p**: 2:22, 3:21, 5:22, 7:23, 11:23。
- 対照: subset schemes (K3100) / multiset schemes (K3101) は **rank25・index2**;
  ordered tuple schemes は rank23・index90 でかなり小さい格子。
- 検証: both SNF, combined same, index90, support all25, ranks mod p,
  p-divisible counts — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3100/K3101 と整合)。

## 検証・数値

- **893 ゲート 0 失敗** (前回 890 + OTUPLAT 3)、**570 テスト OK** (前回 567 + 3)。
- K3103 validation エラー 0。
- 新規 K: **K3103**。
- 新規 script: `ordered_tuple_scheme_lattice.py`;
  出力: `output/ordered_tuple_scheme_lattice.{json,log}`,
  `output/run_round28_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. ordered tuple lattice の直交補空間 dim2 の明示 basis / 表現論的意味。
2. R の 17 項選択の理由, e_2 幾何, exterior power schemes。
3. g の意味/37 の起源, C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証,
   Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
   zeta pullback, twist/H¹。

## ファイル

- `ordered_tuple_scheme_lattice.py`
- `output/ordered_tuple_scheme_lattice.{json,log}`, `output/run_round28_checks.log`
- K: `research/knowledge/items/K3103-ordered-tuple-scheme-lattice.md`
