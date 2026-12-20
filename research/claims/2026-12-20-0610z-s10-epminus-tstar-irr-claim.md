# 2026-12-20 0610z claim: s=10 ep<0 crossing structure T-IRR (fast lane s11)

## Status: OPEN

## Scope

s=10, ep<0 (Re(z^10) > 0, phi in (pi/21, pi/20)) の q0 rank prescan
(s10epminus-prescan-0500z-20261220) が検出した 14 交差 (interior 12 + boundary 2)
について、K2693 addendum (tstar8, s=8 ep<0) と同じ枠組で厳密な整数多項式構造を確定する:

1. 全 14 交差の P_h(t) = (1+t^2)^6 * h in Z[t] (deg <= 12) を再構成し、
   prescan 出版済み reducedCoeffs と一致確認。
2. 有理根定理 (BigInt 全候補評価) で interior 12 交差の t はすべて無理数
   [PROVED]。box_q0 交差 3 本 (+f10+1 / +g4+f8 / +g6+f8) を含むため、
   全有理 spot で条件付き形式の box_q0 比較は曖昧さがない。
3. Sturm 厳密根個数認証 (有理数体演算・squarefree 化): 各 interior 交差の
   窓内 (cot(pi/20), cot(pi/21)) の根はちょうど 1 本 [PROVED]。
   prescan の mono/unique-crossing 観測を昇格。境界 2 交差は開窓内 0 本 +
   端点 t0 = cot(pi/20) での退化を別経路で確認。
4. 境界退化の厳密確認: t0 = cot(pi/20) = tan(81deg) は
   m4 = t^4-4t^3-14t^2-4t+1 (tan5x=1 の (t-1) 以外の因子・既約) の根。
   P13 = f8+g8+f2-g2, P14 = f12-g2 が m4 で割り切れることを exact 除算で確認
   [PROVED]。2 つの境界縮退は同一の t0 退化。
5. ep=0 / 窓端の spot 排除: Re(z^10)=0 の有理根は ±1 のみ (phi=pi/4 系、窓外)、
   Im((t+i)^21)=0 の有理根なし → cot(pi/21) も無理数。よって窓の両端は
   どの有理 spot にも一致しない [PROVED]。
6. 厳密二分 (exact BigInt sign evaluation, 10^15 scale) で 12 interior 交差の
   有理 bracket を確定。rank 4 相位 (27/28/29/30) の境界 t1 < t2 < t3 が
   すべて無理数として全有理 spot で total な二分法になる。

## Epistemic status (planned)

- 交差の無理数性・窓内一意性・境界退化・窓端排除: [PROVED] (機械的だが
  全称・有限手順の組合せ。実装バグ可能性は通常の機械検証と同様に残る)。
- rank の値そのもの (27..30) と below-set の完全性: 引き続き [COMPUTED]
  (prescan の有限列挙に基づく。certify は別課題)。
- 11x11 空盤: UNKNOWN (不変)。verdicts 不消費。

## Relations

- extends: K2693 (s=8 ep<0 T1/T3-IRR 枠組の s=10 版), s10epminus-prescan kit
- related: K2689, K2690

## Notes

- 0540z 並走セッション (s=8 ep+ rank=12) とはスコープ無関係。
- K 番号は出版時に main で空きを確認して採番する。
