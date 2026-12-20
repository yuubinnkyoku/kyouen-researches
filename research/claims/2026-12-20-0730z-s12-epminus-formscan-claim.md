# 2026-12-20 0730z claim (task 9): s=12 ep- universal form-sign scan + general-k at-t0 degenerate family (fast lane s11)

## Status: CLOSED

## Scope

K2702 (S12-PRESCAN) の次段階。s=12 ep− 窓
(phi ∈ (pi/25, pi/24)、t ∈ (cot(pi/24), cot(pi/25))) の
**全 480 原子線形候補形式** (単原子 15×{±1,±2} = 60 + 2 原子
C(15,2)×{±1±1} = 420) について、box_q0 = +g2+g14 (K2685 定理 QG) との差
h = form − box_q0 の開窓上の符号構造を Sturm / BigInt exact で全称確定
(K2698 の s=12 版)。

1. 分類: always-below / never-below / conditional (below ⟺ t > cross) /
   identical-to-box。条件付きは prescan の 2 本 (+f12+1, +g4+f10) の
   ほかに新規候補 (+2f12, +21, +f12+g12 が前回実行で出現済み)。
2. 境界縮退: at-t0 (t0 = cot(pi/24)、minpoly m24 = t^4−8t^3+2t^2+8t+1)
   の整除形式、at-t2 (cot(pi/25)) の有無。
3. 有理一致排除: 全形式の開窓内有理根 0、below-somewhere 全ペアの
   開窓内有理一致 0。
4. 有限突合: B≤40 spot × 全形式の exact 符号一致、prescan always 40
   形式 ⊆ always-below、prescan 条件付き bracket の精密化。
5. **派生 (一般化)**: 前回実行で m24div 8 形式が s=10 の m4div 8 形式と
   指標を 2 つずらした同じ族であることを発見。一般 k (s = 2k−2) の
   at-t0 縮退族 {−f2+g2, −f2+g_{2k−4}, −f2+f_{2k}, +g2+f_{2k−4},
   +f_{2k−4}+g_{2k−4}, +f_{2k−4}+f_{2k}, +g_{2k−4}+g_{2k}, +f_{2k}+g_{2k}}
   が三角恒等式で h(t0) = 0 を満たすことを手証明 + 機械検証 (k=4..12)
   で確定、K 項目として出版。s=10 両窓 (K2697/K2698)・s=12 ep− の
   m4/m24 整除 8 形式リストをすべて導出。

K2703 (formscan、kind: proposition, status: proved) + K2704 (一般 k
at-t0 縮退族、kind: proposition, status: proved) として出版予定。

## Epistemic status (planned)

- formscan: 機械的全称確定 ([PROVED] as machine-verified universal
  statement over the 480-form universe; K2698 と同型)。実装バグの通常の
  留保付き。前回実行で m24 little-endian 係数順のバグを発見・修正済み
  (s=10 の m4 は回文多項式で同バグの影響なし、K2697/K2698 は無影響)。
- 一般 k 族: 三角恒等式による手証明 ([PROVED]) + 80 桁固定小数点機械
  検証 (k=4..12) + s=10/12 での minpoly 整除との一致。
- 11x11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## Notes

- 0720z task 8 (K2702 S12-PRESCAN) の直接の継続。同 claim の
  「次回レジューム候補 1」が本 task。
- 並走: 0740z 以降のセッションはこの claim を見たら skip すること。

## Outcome (2026-12-20 0730z 実行)

CLOSED。K2703 (定理 S12-EP--FORMSCAN) + K2704 (定理 GEN-K-ATT0) +
kit 2 件 (s12-epminus-formscan-0730z-20261220・
genk-att0-family-0730z-20261220) として main 反映。

- **m24 little-endian バグを発見・修正** (前回実行の 7 形式未分類の
  原因): [1,−8,2,8,1] は逆順 (相互多項式)、正しく [1,8,2,−8,1]。
  s=10 の m4 は回文のため K2697/K2698 は無影響 (dbg.js/dbg2.js/
  dbg3.js の exact 評価・gcd 次数で確定)。
- **prescan 条件付き照合を修正**: 格子中点 float 包含 → exact bracket
  ⊆ rankByT 格子区間 + 位相方向。
- **K2703**: allOK=true。480 形式 = always 424 / never 50 /
  conditional 5 (+2f12, +f12+1, +f12+g12, +21, +g4+f10、すべて高 t 側、
  1e-12 bracket) / identical 1。新規 3 本は s=10 の新規 3 本と指数 +2
  の完全平行。m24div 8 形式 (always 7 / never 1)、atT2 0。
  pairwise 91,806 対有理一致 0。156 spot × 480 = 74,880 exact 一致。
  prescan always 40 ⊆ always 424、条件付き bracket は格子区間を精密化。
  決定性 2 回 byte 一致。
- **K2704**: 全偶数 s ≥ 6 の at-t0 縮退族を三角恒等式で証明
  (2(k−1)φ = π/2 at φ = π/(4k−4) から対縮退 f_{s+2} = g_{s−2}・
  g_{s+2} = f_{s−2} (t0 値) と 9 形式同一値 2cos(π/s))。
  K2697 (+g2+g12 差し替え含む)・K2698・K2703 の m4/m24 整除リストを
  すべて導出、s=8/s=14 への反証可能な予言。k=4..12 を 80 桁固定小数点
  (π は Machin) で機械検証 (相対誤差 ≤ 4e-79 = 精度床)。
- 詳細は research/log/2026-12-20-s12-epminus-formscan-0730z.md。
