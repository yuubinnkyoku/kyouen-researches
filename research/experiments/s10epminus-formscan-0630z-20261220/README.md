# s=10 ep- universal form-sign scan (fast lane s11, 0630z, 2026-12-20)

s=10, ep<0 (Re(z^10) > 0 ⟺ φ ∈ (π/21, π/20), t = cot φ ∈
(cot(π/20), cot(π/21)) = (6.31375…, 6.63457…)) の **全 364 原子線形候補形式**
(単原子 13×{±1,±2} = 52 + 2 原子 C(13,2)×{±1±1} = 312) について、
box_q0 = +g2+g12 (K2685 QG) との差 h = form − box_q0 の
**開窓上の符号構造を全称確定**する。K2697 (ep+ formscan) の姉妹実験。
P_h(t) = (1+t²)^6·h ∈ Z[t] (deg ≤ 12)、B^12·P_h(A/B) === ゲーム整数差
(固定スケール 2K=12)。全演算 BigInt exact。実装は K2697 kit の
formscan10p.js を ep− 用に移植 (rnorm 修正済み・gcd 共因子境界根判定
・Sturm 厳密窓内判定はそのまま)。

## 手法 (すべて厳密・K2697 と同一)

1. **有理根**: 有理根定理で全列挙。開窓内判定は Sturm 厳密判定
   (inWindowRational): p/q ∈ 開窓 ⟺ I20 := Im((t+i)^20) が (p/q, 10^6)
   に根 0 個 かつ I21 := Im((t+i)^21) が根 ≥1 (t0/t2 は各 I の
   bracket 内唯一根)。I20/I21 は bracket 上方に有理根を持たない
   (I20 の有理根 {0, ±1} = cot(kπ/20), k=10,5,15 はすべて窓の下、
   I21 は有理根なし)。
2. **根の分離・分類**: squarefree 化 + Sturm 二分 (10^12 scale)。
   left-of-window / in-window / at-t0 / at-t2 / right-of-window。
   **境界根は位置ではなく共因子で判定**: t0 は I20 の bracket 内唯一根、
   t2 は I21 の bracket 内唯一根なので gcd(sq, I_k) の bracket 内
   Sturm 根個数 = 1 ⟺ 根が窓端そのもの。整合性: at-t0 根 ⟺
   m4 | reduced (m4 = t⁴−4t³−14t²−4t+1 は cot(π/20) の最小多項式・K2696)
   が 8/8 で一致。I21 は既約でないため at-t2 には整除要件を課さない
   (nT2 は情報として記録、全形式 0)。
3. **符号構造**: 開窓内根 k 個で開窓を k+1 個の部分区間に分割、
   根不在性は sturmCount(sq, T0HI, T2LO) === k で保証、各区間の符号は
   有理 probe 点での exact 符号評価。
4. **below-somewhere 形式間の有理一致排除**: 全ペアの差多項式の
   有理根を列挙し開窓内厳密判定。
5. **交差の精密化 (refine10m.js)**: 条件付き形式の開窓内交差を
   signAt の exact 二分で 1e-15 bracket に精密化。

## 主な結果 (allOK=true、決定性 2 回 byte 一致・timestamp 除く)

1. **分類 (364 形式)**: always-below **320** / never-below **37** /
   conditional-1 **6** / identical-to-box 1 (+g2+g12 自身)。
   **363 形式中ちょうど 6 つだけが box_q0 と開窓内で交差し、
   すべて below ⟺ t > t_cross (高 t 側 below)**。交差は窓内で
   t0 < 6.43365… (+2f10) < 6.48605… (+f10+1) < 6.54821… (+g4+f8) <
   6.57133… (+g6+f8) < 6.60884… (+f10+g10) < 6.62515… (+21) < t2
   の順に並ぶ (すべて無理点: 全形式とも開窓内有理根なし)。
   - **既知 (prescan b40 条件付き 3 本)**: +f10+1, +g4+f8, +g6+f8。
     1e-15 bracket は prescan float と 1e-12 一致。
     **+g4+f8 の正確な交差は (6548211459234561, 6548211459234562)·10⁻¹⁵**
     で、prescan dense-scan float 6.5482114592345635 は ~2.5e-15
     ずれていた (float64 精度の限界。本 bracket が正)。
   - **新発見 3 本**: **+2f10** ∈ (6433653617762498, 6433653617762499)·10⁻¹⁵、
     **+21** ∈ (6625151965965637, 6625151965965638)·10⁻¹⁵、
     **+f10+g10** ∈ (6608842052199753, 6608842052199754)·10⁻¹⁵。
     B≤40 の below-set (達成値) に一度も現れない (未達成) ため
     prescan の条件付き集合に含まれない (K2697 の +2g10 と同型)。
     ただし below としては B≤40 spot の 98 / 4 / 12 個で成立
     (exact 突合と整合)。
2. **境界縮退 (m4 | P_h、根は t0 ちょうど) は 8 形式**:
   -f2+g2, -f2+g8, -f2+f12, +g2+f8, +f8+g8, +f8+f12, +g8+g12,
   +f12+g12 (always-below 7 / never-below 1 (+g8+g12) / conditional 0)。
   **at-t2 縮退は 0 形式** (右端 = cot(π/21) は全形式無交差)。
   ep+ (K2697) と m4div 8 形式のうち 7 が共通 (ep+ の +g2+g12 に代わり
   ep− では +f12+g12。box 自身の違いによる)。
3. **有理一致排除 (全称)**: 全 363 形式とも開窓内有理根なし ⟹
   **box_q0 と有理 spot で同値になる形式は存在しない**。
   below-somewhere 326 形式 52,975 ペアの開窓内有理一致 0 ⟹
   **below-set 内の値はすべて相異なる**。条件付き 6 本の交差も
   共有多項式 (3 ペアが deg 1/1/2 の共通因子を持つ) を調べたが
   窓内共有根 0 ⟹ 6 交点はすべて相異なる点。
4. **有限突合 (exact)**: B≤40 spot を Sturm 厳密列挙 (**156 個、
   prescan b40 と集合完全一致**)、364 形式 × 156 spot =
   **56,784 個の exact ゲーム整数差符号が分類予測と全一致**。
   prescan always 26 形式 ⊆ always-below 320 (追加分 294)。
   決定性: formscan 2 回・refine 2 回とも byte 一致 (timestamp 除く)。

## 出力

- `outputs/formscan10m.json`: 全 364 形式の分類・根 bracket・probe 符号・
  pairwise 有理一致・156 spot 突合・prescan 照合。
- `outputs/refine10m.json`: 条件付き 6 本の 1e-15 bracket・prescan float
  一致検査。
- `formscan10m.js` / `refine10m.js`: 検証スクリプト (BigInt exact)。

## 限界 (正確な記載)

- 符号構造は 364 候補多項式に対する機械的全称確定。**below-値がすべて
  support≤2 形式で書けるという完全性は別課題**で、rank (27..30, B≤40
  観測) の全称化 (certify) には達成可能性の一般論がさらに必要。
- 新規条件付き 3 本 (+2f10, +21, +f10+g10) の達成可能性は B≤40 では
  不成立。大 B での達成は未調査。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
