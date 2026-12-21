# 2026-12-20 0630z claim (task 4): s=10 ep- universal form-sign scan (formscan) (fast lane s11)

## Status: CLOSED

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

## Outcome (2026-12-20 0630z 実行)

CLOSED。K2698 (定理 S10-EP--FORMSCAN) + kit
research/experiments/s10epminus-formscan-0630z-20261220 として main 反映。

- 結果: always-below 320 / never-below 37 / conditional-1 ちょうど 6
  / identical-to-box 1。**363 形式中ちょうど 6 つだけが box_q0 と
  開窓内で交差し、すべて高 t 側 below**。
- うち 3 本は prescan 既知 (+f10+1, +g4+f8, +g6+f8)、**3 本は新発見
  (+2f10, +21, +f10+g10: B≤40 の below-set に一度も現れない未達成交差、
  K2697 の +2g10 と同型)**。6 交点とも無理点で相異なる (1e-15 bracket
  確定・共通因子 3 ペア検査で窓内共有根 0)。
- **+g4+f8 の正確な交差 (6548211459234561, 6548211459234562)·10⁻¹⁵ は
  prescan dense-scan float 6.5482114592345635 から ~2.5e-15 修正**
  (float64 限界、本 bracket が正)。
- 境界縮退 (m4 | P_h、t0 ちょうど) 8 形式 (ep+ と 7 形式共通)、
  at-t2 縮退 0。
- 有理一致排除: 363 形式とも開窓内有理根なし、below-somewhere 326
  形式 52,975 ペアで有理一致 0。
- 有限突合: 156 spot (Sturm 厳密列挙、prescan b40 と集合一致) ×
  364 形式 = 56,784 exact 符号一致。prescan always 26 ⊆ always-below
  320。決定性: formscan 2 回・refine 2 回とも byte 一致。
- 実装メモ: formscan10p.js 移植時に BR 宣言順バグ (startup check が
  BR.lo を宣言前に参照) を修正。refine 初版で belowSubs bracket[1] から
  幅 1 と誤推定 (+2f10/+f10+g10 は実際は幅 3) を formout 実 bracket で
  修正。詳細は research/log/2026-12-20-s10epminus-formscan-0630z.md。
