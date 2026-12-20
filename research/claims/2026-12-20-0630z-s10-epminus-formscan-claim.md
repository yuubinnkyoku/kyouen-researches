# 2026-12-20 0630z claim (task 4): s=10 ep- universal form-sign scan (formscan) (fast lane s11)

## Status: OPEN

## Scope

s=10, ep<0 (Re(z^10) > 0, phi in (pi/21, pi/20)) の全原子線形形式 (support<=2、
係数 {±1, ±2}: 単原子 26×2 + 2 原子 312 = 364 候補) について、
box_q0 = +g2+g12 (K2685 QG) との差 h = form - box_q0 の開窓
(cot(pi/20), cot(pi/21)) 上の符号構造を全称確定する。

1. 各 364 形式の P_h ∈ Z[t] (deg<=12) を Sturm + 有理根定理 + m4 整除
   (t0 = cot(pi/20) 縮退) + gcd 共因子による境界根判定で分類:
   always-below / never-below / conditional (交差) / identical-to-box。
2. 条件付き形式の交差 bracket を 1e-15 に精密化 (prescan 既知 3 本
   (+f10+1, +g4+f8, +g6+f8) の照合を含む)。
3. below-relevant 形式間の有理一致排除 (全ペア)。
4. B<=40 spot (156 個) との exact 突合・prescan b40 照合・決定性 2 回。

## Epistemic status (planned)

- 形式レベルの符号構造・有理 spot での一致排除: [PROVED] (機械的・全称)。
- 帰結 (below-値がすべて support<=2 形式なら rank の二分法): 条件付き全称。
- 11x11 空盤 UNKNOWN (不変)。verdicts 不消費。

## Notes

- 0630z task 3 (K2697, ep+ formscan) の直接の続き・姉妹実験。
  rnorm・境界根判定・スケール変換の教訓を適用済み実装 (formscan10m.js) で。
- 並走: 0700z 以降のセッションはこの claim を見たら skip すること。
