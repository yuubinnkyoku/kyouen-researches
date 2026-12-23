# 全 exterior / symmetric power schemes も同じ index-2 格子 (新ゴール round 29 / 丸 378–380, 2026-12-24)

round 29 は K3100/K3101 の k=1..12 を **全 k=1..|S|** に拡張し、exterior powers
∧^k C[S] と symmetric powers Sym^k C[S] (各 1881 characters) が同じ index2 格子を
生成し続けることを確認した (K3104)。

## K3104: full exterior/symmetric powers (full_exterior_symmetric_lattice.py)

- 10 schemes (sizes 27..432), k=1..|S|：
  - exterior (subset counts [t^k]∏(1+t^L)): **1881 chars** → **rank25, SNF [1²⁴,2]**,
    rank mod2=24, mod3=25, mod5=25; R-parity zero all。
  - symmetric (multiset counts [t^k]∏(1−t^L)^{−1}): 同じく **1881 chars** →
    **rank25, SNF [1²⁴,2]**, mod2=24, mod3,5=25; R-parity zero。
- ⇒ index2 格子 L (R-parity 条件; K3102) は **全 exterior/symmetric powers でも不変**;
  高次の exterior/symmetric power は 2-torsion を消さない。
- 対照: ordered tensor powers (K3103) は rank23, SNF [1²¹,3,30], index90。
- 検証: num1881, rank25/SNF, mod p ranks, R-parity — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3100–K3103 と整合)。

## 検証・数値

- **896 ゲート 0 失敗** (前回 893 + FULLEXT 3)、**573 テスト OK** (前回 570 + 3)。
- K3104 validation エラー 0。
- 新規 K: **K3104**。
- 新規 script: `full_exterior_symmetric_lattice.py`;
  出力: `output/full_exterior_symmetric_lattice.{json,log}`,
  `output/run_round29_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **外積/対称冪の lattice 不変性**の表現論的理由; Schur functor 一般での挙動。
2. ordered tuple lattice の直交補空間 dim2 の明示 basis; R の 17 項選択の理由。
3. g の意味/37 の起源, C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証,
   Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
   zeta pullback, twist/H¹。

## ファイル

- `full_exterior_symmetric_lattice.py`
- `output/full_exterior_symmetric_lattice.{json,log}`, `output/run_round29_checks.log`
- K: `research/knowledge/items/K3104-full-exterior-symmetric-power-lattice.md`
