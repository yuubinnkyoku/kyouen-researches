# 2026-12-20 0610z claim (task 2): s=10 ep+ prescan + crossing structure (fast lane s11)

## Status: CLOSED

## Result

計画した 2 点 (prescan [COMPUTED] + 交差構造 [PROVED] できれば) を
両方達成し、K2696 (定理 S10-EP+-CROSS, proposition/proved) として出版完了。

kit: research/experiments/s10epplus-prescan-0610z-20261220/ (prescan10p.js +
model.js + outputs/s10epplus-prescan-b40.json + README + MANIFEST)、
research/experiments/s10epplus-tstar-0610z-20261220/ (s10tstarp.js +
outputs/s10tstarp.json + README + MANIFEST)。
log: research/log/2026-12-20-s10epplus-0610z.md。

1. **prescan [COMPUTED]**: 155 spot (B≤40)、rank ∈ {23, 24} (105/50)、
   distinctTotal 67 不変、unidentified 0、always 22 + conditional 1
   (-f2+g8、rank-24 の 50 spot のみ)。交差 23 本 (interior 15 +
   boundary 8 at t0 = cot(π/20))。B=20/40 で交差集合完全一致。
   box_q0 = +f12+g12 (K2685 QG) は全 spot で q0count>0。
2. **15 interior 交差はすべて無理数 [PROVED]** (有理根定理・有理根は
   bracket 内 0 個)。
3. **各 interior pair の窓内交差はちょうど 1 本 [PROVED]** (Sturm 3 区間
   dissect L/W/R、interior (0,1,0)、boundary (0,0,1)、唯一根 bracket は
   開窓内部)。boundary 8 pair の開窓内根 0 本。
4. **15 交差は相異なる無理点 [PROVED]** (152 個の非自明 pairwise gcd
   すべて W 内 Sturm 根個数 0)。
5. **境界機構 [PROVED]**: m4 | P を 8/8 で exact 確認、p16 reduced =
   ±2·(t−1)·m4、各境界根 bracket が m4 と一致。さらに m4 | Q10 :=
   Re((t+i)^10) で t0 = ちょうど ep=0 点と確定。新発見: interior
   box_q0 交差 p09 も m4 | P09 で t0 縮退 (3 区間 (0,1,1)、窓外なので
   窓内構造に影響なし)。
6. **窓端排除 [PROVED]**: ep=0 有理 spot なし (Q10 有理根 ±1)、
   cot(π/19) 無理数 (Im((t+i)^19) 有理根なし)。
7. **box_q0 位相方向 [PROVED]**: interior box_q0 交差は p09 のみ
   ((6212146214304908, 6212146214304909)·10⁻¹⁵)、exact 符号 (左 +1・
   右 −1) → -f2+g8 が box_q0 未満は t > t_cross 側。prescan 155 spot
   の rank が t_cross の両側でちょうど分かれる (違反 0)。
8. exact 突合 3565/3565 (155 spot × 23 pair、固定スケール)、published
   reduced 係数 23/23 一致、float maxRel 6.2e-12、決定性 2 回 byte 一致。
9. **バグ修正 1 件 (記録)**: PevalRat のスケールを deg(P) から固定
   2K=12 に修正 (deg P < 12 の先頭項キャンセルで不整合)。ep− 出版済み
   prescan の同チェックは潜在バグだが deg 12 揃いで無害。

rank 値 23/24 と below-set 完全性は引き続き [COMPUTED] (certify は別課題。
ep+ 側は条件付き形式 1 本なので ep− 側より軽い)。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。

## Original scope (staked at 06:20Z)

s=10, ep>0 (Re(z^10) < 0, phi in (pi/20, pi/19)) の q0 rank prescan
(box_q0 = 2*Im(z^12) pin) + できれば交差構造の K2695 枠組での厳密化
(有理根定理 + Sturm + 境界 minpoly)。
