# 2026-12-20 0630z claim (task 3): s=10 ep+ universal form-sign scan (formscan) (fast lane s11)

## Status: OPEN

## Scope

s=10, ep>0 (Re(z^10) < 0, phi in (pi/20, pi/19)) の全原子線形形式 (support<=2、
係数 {±1, ±2}: 単原子 26×2 + 2 原子 312 = 364 候補) について、
box_q0 = +f12+g12 (K2685 QG) との差 h = form - box_q0 の開窓
(cot(pi/19), cot(pi/20)) 上の符号構造を全称確定する。

1. 各 364 形式の P_h ∈ Z[t] (deg<=12) を Sturm (L/W/R 3 区間) + 有理根定理
   (窓内の rational root は Im((p+qi)^19)>0 ∧ Re((p+qi)^19)<0 の整数テストで
   厳密判定) + m4 整除 + スリバー有理点 exact 符号で分類:
   always-below / never-below / conditional (交差) / boundary-touch (m4 | h)。
2. below-relevant 形式間の一致 (rank の値の重複) が有理 spot で起こらないこと:
   全ペアの P_ij の有理根の窓内厳密判定。
3. 期待結果: always-below ちょうど 22、conditional 1 (-f2+g8、p09 交差)、
   never-below 残り 341。境界 touch (m4 | h) の完全リスト。

## Epistemic status (planned)

- 形式レベルの符号構造・有理 spot での一致排除: [PROVED] (機械的・全称)。
- 帰結 (below-値がすべて support<=2 形式なら rank ∈ {23,24} が全有理 spot
  で二分法): 条件付き全称。below-値の完全性 (gap cascade) と box_q0 達成の
  全称性は別課題のまま。
- 11x11 空盤 UNKNOWN (不変)。verdicts 不消費。

## Notes

- 0610z task 2 (K2696) の直接の続き。certify (rank exactly 全称化) の
  主要部品。並走: 0700z セッションはこの claim を見たら skip すること。
