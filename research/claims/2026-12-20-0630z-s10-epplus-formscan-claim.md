# 2026-12-20 0630z claim (task 3): s=10 ep+ universal form-sign scan (formscan) (fast lane s11)

## Status: CLOSED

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
## Outcome (2026-12-20 0630z 実行)

CLOSED。K2697 (定理 S10-EP+-FORMSCAN) + kit
research/experiments/s10epplus-formscan-0630z-20261220 として main 反映。

- 結果: always-below 315 / never-below 46 / conditional-1 ちょうど 2
  (+2g10 [新発見], -f2+g8) / identical-to-box 1。
  **計画時期待 (always 22 / never 341) は prescan の below-set
  (達成値) と形式値の混同に基づく誤りだった**: prescan always 22 は
  「全 spot で達成かつ box_q0 未満」の形式、formscan always-below 315 は
  「開窓上で常に box_q0 未満 (達成不問)」の形式。22 ⊆ 315 は一致確認済み。
- -f2+g8 の bracket・位相は K2696 出版値と完全一致。+2g10 は新交差
  (無理点、below ⟺ t < 6.0036100798825789…)。
- 有理一致排除: 363 形式とも開窓内有理根なし、below-somewhere 317 形式
  50,086 ペアで有理一致 0。
- 有限突合: 155 spot (Sturm 厳密列挙、prescan b40 と集合一致) ×
  364 形式 = 56,420 exact 符号一致。決定性 2 回 byte 一致。
- バグ 5 件を発見・修正 (rnorm 分母符号 [K2695/K2696 再実行無害確認]、
  inWindowExact の mod 周期性 [Sturm 判定へ置換]、境界根の位置分類
  [gcd 共因子判定へ]、p09 照合のスケール変換、I20 有理根チェック緩和)。
  詳細は research/log/2026-12-20-s10epplus-formscan-0630z.md。
