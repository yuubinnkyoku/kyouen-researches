# 2026-12-20 0610z claim: s=10 ep<0 crossing structure T-IRR (fast lane s11)

## Status: CLOSED

## Result

K2695 (定理 S10-EP−-CROSS, proposition/proved) として出版完了。
kit: research/experiments/s10tstar-0610z-20261220/ (s10tstar.js +
outputs/s10tstar.json + README + MANIFEST)。log:
research/log/2026-12-20-s10tstar-0610z.md。

計画通り、さらに以下を達成 (計画超過):

1. **12 interior 交差はすべて無理数 [PROVED]** (有理根定理・有理根は
   すべて t∈{0,±1} で窓外)。
2. **各 pair の窓内交差はちょうど 1 本 [PROVED]** (Sturm 厳密根個数・
   squarefree 化・(6.3137, 6.6346) で全 14 pair count=1)。prescan の
   mono 観測を昇格。
3. **12 交差は相異なる無理点 [PROVED]** (pairwise gcd の共有因子は
   すべて窓外 t, t±1, (t−1)·m4)。s=8 の t6 型一致は s=10 に存在せず。
4. **境界機構完全特定 [PROVED]**: t0 = cot(π/20) は m4 =
   t⁴−4t³−14t²−4t+1 (既約・deg 4) の根、m4 | P13, m4 | P14 (exact)。
   両境界縮退はちょうど t0。prescan の「次数 5 共通因子」= (t−1)·m4。
5. **窓端排除 [PROVED]**: ep=0 有理 spot なし (Re(z^10) 有理根 ±1 のみ)、
   cot(π/21) 無理数 (Im((t+i)^21) 有理根なし)。
6. **box_q0 位相方向 [PROVED]**: t1(+f10+1) < t2(+g4+f8) < t3(+g6+f8)
   の厳密 bracket (10^-15) + 窓両側有理点での exact 符号 (左正・右負)
   → 条件付き 3 形式が box_q0 未満は t > t_cross 側。
7. exact 突合 308/308 (22 spot × 14 pair)、published reduced 係数 14/14
   一致 (符号正規化込み)、float maxRel 6.2e-12、決定性 2 回 byte 一致。

rank 値 27..30 と below-set 完全性は引き続き [COMPUTED] (certify は別課題)。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。

## Original scope (staked at 06:16Z)

s=10, ep<0 の 14 交差の整数多項式構造: 有理根定理・Sturm・境界 minpoly・
ep=0 排除・厳密二分。K2693 addendum (tstar8) の s=10 版。
