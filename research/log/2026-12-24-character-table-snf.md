# W(E6) 指標表の Smith normal form (新ゴール round 21 / 丸 362–364, 2026-12-24)

round 21 は 25×25 通常指標表の整数 Smith normal form を計算した (K3095)。
SNF は [1⁶,2⁶,6⁴,12²,24³,72,144,720,51840]、det=2⁴¹3¹⁹5²、最大 invariant factor は
|W(E6)|=51840。K3091 の p-ranks/nullities と完全整合。

## K3095: character table SNF (character_table_snf.py)

- invariant factors: **[1⁶, 2⁶, 6⁴, 12², 24³, 72, 144, 720, 51840]** (25 個; all divide 51840)
  - mult: 1:6,2:6,6:4,12:2,24:3,72:1,144:1,720:1,51840:1。
  - 最大 = **51840 = |W(E6)|**。
- **|det C| = 2⁴¹·3¹⁹·5² = 63895999874124585369600**, det sign +1;
  Bareiss det と SNF の積が一致。
- **p-divisible 数 = nullity = 25−rank_Fp**:
  p=2: rank6/nullity19/div19; p=3: 12/13/13; p=5: 23/2/2; p=7,11,13: 25/0/0
  (K3091 と完全一致)。
- transpose の SNF も同じ。
- 検証: snf expected, det=product, det factorization, divisible=nullity,
  p-ranks, largest=51840, transpose same — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3091 と整合)。

## 検証・数値

- **872 ゲート 0 失敗** (前回 869 + CHTSNF 3)、**549 テスト OK** (前回 546 + 3)。
- K3095 validation エラー 0。
- 新規 K: **K3095**。
- 新規 script: `character_table_snf.py`;
  出力: `output/character_table_snf.{json,log}`, `output/run_round21_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. SNF [1⁶,2⁶,6⁴,12²,24³,72,144,720,51840] の表現論的意味 (decomposition matrix
   との関係; 一般の formula はあるか)。
2. det=2⁴¹3¹⁹5² の一般 formula; 他の Weyl 群との比較。
3. C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証, Hecke 代数,
   分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `character_table_snf.py`
- `output/character_table_snf.{json,log}`, `output/run_round21_checks.log`
- K: `research/knowledge/items/K3095-character-table-smith-normal-form.md`
