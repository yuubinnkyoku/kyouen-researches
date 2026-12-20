# 2026-12-20 0730z claim (task 10): s=12 ep+ universal form-sign scan (fast lane s11)

## Status: CLOSED

## Scope

K2703 (S12-EP--FORMSCAN) の姉妹タスク。s=12 ep+ 窓
(phi ∈ (pi/24, pi/23)、t ∈ (cot(pi/23), cot(pi/24))) の
**全 480 原子線形候補形式** (単原子 15×{±1,±2} = 60 + 2 原子
C(15,2)×{±1±1} = 420) について、box_q0 = +f14+g14 (K2685 定理 QG、
prescan K2702) との差 h = form − box_q0 の開窓上の符号構造を
Sturm / BigInt exact で全称確定 (K2697 の s=12 版)。

1. 分類: always-below / never-below / conditional / identical-to-box。
2. **K2704 反証可能予言の検証**: at-t2 (t2 = cot(pi/24)、RIGHT 端点、
   minpoly m24 = t^4−8t^3+2t^2+8t+1) の m24 整除 8 形式が
   {−f2+g2, −f2+g10, −f2+f14, +g2+f10, +g2+g14, +f10+g10, +f10+f14,
   +g10+g14} (9 形式縮退族 − ep+ box +f14+g14) と一致するか。
   at-t0 (cot(pi/23)、minpoly deg 11) の縮退形式の有無 (情報)。
3. 有理一致排除: 全形式の開窓内有理根、below-somewhere 全ペアの
   開窓内有理一致。
4. 有限突合: B≤40 spot × 全形式の exact 符号一致、prescan always 37
   形式 ⊆ always-below、prescan 条件付き 0 本との整合。
5. ep+ 宇宙レベル条件付き (prescan 達成集合外) の発見可能性:
   s=10 ep+ では +2g10 (低 t 側)・−f2+g8 (高 t 側) の 2 本があった。

K2705 (kind: proposition, status: proved 想定) として出版予定。
K2701 (GEN-K-ATOMID)・K2685 (QG)・K2702 (prescan)・K2703/K2704 に依存。

## Epistemic status (planned)

- [PROVED] as machine-verified universal statement over the 480-form
  universe (K2697/K2703 と同型)。実装バグの通常の留保付き。
- 11x11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## Notes

- 0730z task 9 (K2703/K2704) の直接の継続 (同セッション)。
- 並走: 0740z 以降のセッションはこの claim を見たら ep+ formscan を
  skip すること。s=12 certify (別 claim OPEN) は本タスクと無関係。

## Outcome (2026-12-20 0730z 実行)

CLOSED。K2705 (定理 S12-EP+-FORMSCAN) + kit
(s12-epplus-formscan-0730z-20261220) として main 反映。

- **K2704 予言 完全的中**: m24div (at-t2 = cot(pi/24)) 8 形式が
  予言の {−f2+g2, −f2+g10, −f2+f14, +g2+f10, +g2+g14, +f10+g10,
  +f10+f14, +g10+g14} にちょうど一致 (missing 0・extras 0)。
  **at-t0 (cot(pi/23)) 縮退は 0 形式** — K2703 と合わせ、s=12 両窓で
  縮退は K2704 点 cot(pi/24) にちょうど 8 形式集中、他端 0。
- **分類**: always 420 / never 58 / conditional 1 / identical 1。
  479 形式中ちょうど 1 本 +2g12 が交差 (cross ∈ (7361541009022,
  7361541009025)·10⁻¹²、低 t 側 below、無理点)。s=10 ep+ の +2g10
  と平行 (+2·g_s 族)。−f2+g10 (s=10 の −f2+g8 対応) は K2704 縮退族
  に吸収され always-below。
- 有理一致排除: 479 形式とも開窓内有理根なし、below-somewhere 421
  形式 88,410 ペア有理一致 0。
- 有限突合: 158 spot (B≤40) × 480 = 75,840 exact 一致。
  prescan always 37 ⊆ always 420、条件付き候補 0 と整合。
  +2g12 は未達成と派生 (達成 below-set は always 37 + box で完結)。
- 決定性 2 回 byte 一致 (timestamp 除く)。
- 詳細は research/log/2026-12-20-s12-epplus-formscan-0730z.md。
