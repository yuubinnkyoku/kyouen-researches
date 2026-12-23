# R (17 irreps) の正体 — character table の mod2 relation (新ゴール round 27 / 丸 374–376, 2026-12-24)

round 27 は K3100/K3101 の index2 lattice の parity 集合 R が、W(E6) の既約指標の
**mod2 関係** であることを示した (K3102)。

## K3102: R is a mod-2 character-table relation (R_mod2_character_relation.py)

- **R = {2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24}** (weight17;
  degrees 6,6,10,15⁴,20²,24²,30²,60²,80,90)
- **Σ_{i∈R} χ_i(C) ≡ 0 (mod 2) が全 25 類 C で成立**。
  ⇒ R は character table の left mod2 nullspace (dim19; rank_F2=6; K3091) の元。
- complement = **{0,1,9,18,19,20,22,23}** (weight8; degrees 1,1,20,60,64,64,81,81)。
- したがって subset/multiset scheme lattice の
  `L={v∈Z²⁵: Σ_{i∈R}v_i≡0 mod2}` という parity 条件は subset schemes 固有の
  偶然ではなく、**W(E6) の既約指標の mod2 関係**に由来する。
- 検証: sum_R mod2 all0, weight17/complement8, complement expected, rank_F2 6 /
  left_nullity19, degrees — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3091/K3100 と整合)。

## 検証・数値

- **890 ゲート 0 失敗** (前回 887 + RMOD2 3)、**567 テスト OK** (前回 564 + 3)。
- K3102 validation エラー 0 (当初 slug が大文字 R で schema error → lowercase
  `K3102-r-mod2-character-relation.md` に rename)。
- 新規 K: **K3102**。
- 新規 script: `R_mod2_character_relation.py`;
  出力: `output/R_mod2_character_relation.{json,log}`,
  `output/run_round27_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **R がなぜこの 17 項か**: dim19 の mod2 left nullspace の中での R の位置づけ、
   Brauer/decomposition matrix 的解釈。
2. e_2 2-torsion generator の幾何的意味; exterior power / ordered tuple schemes。
3. g の意味/37 の起源, C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証,
   Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
   zeta pullback, twist/H¹。

## ファイル

- `R_mod2_character_relation.py`
- `output/R_mod2_character_relation.{json,log}`, `output/run_round27_checks.log`
- K: `research/knowledge/items/K3102-r-mod2-character-relation.md`
