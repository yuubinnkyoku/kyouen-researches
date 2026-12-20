# s=12 ep+ universal form-sign scan (fast lane s11, 0730z task 10, 2026-12-20)

s=12, ep>0 (Re(z^12) < 0 ⟺ φ ∈ (π/24, π/23), t = cot φ ∈
(cot(π/23), cot(π/24)) = (7.2755403221…, 7.5957541127…)) の
**全 480 原子線形候補形式** (単原子 15×{±1,±2} = 60 + 2 原子
C(15,2)×4 = 420) について、box_q0 = +f14+g14 (K2685 定理 QG、
prescan K2702) との差 h = form − box_q0 の**開窓上の符号構造を全称確定**
する。K2697 (s=10 ep+ formscan) の s=12 版、K2703 (s=12 ep−) の姉妹実験。
P_h(t) = (1+t²)^7·h ∈ Z[t] (deg ≤ 14)、B^14·P_h(A/B) === ゲーム整数差
(固定スケール 2K=14)。全演算 BigInt exact。実装は K2703 kit の
formscan12m.js を ep+ 窓に反転移植 (formscan12p.js)。

## 手法 (すべて厳密・K2703 と同一、窓の反転のみ)

1. **有理根**: 有理根定理で全列挙。開窓内判定は Sturm 厳密判定:
   p/q ∈ 開窓 ⟺ I23 := Im((t+i)^23) が (p/q, 10^12) に根 0 個 かつ
   I24 := Im((t+i)^24) が根 ≥1 (t0 = cot(π/23) は I23 の、
   t2 = cot(π/24) は I24 の bracket 内唯一根)。
   I23 は有理根なし (23 は奇素数、cot(kπ/23) ≠ 0, ±1)、I24 の有理根は
   {0, ±1} = cot(kπ/24), k=12,6,18 のみ (すべて窓の下) ⟹ Sturm 厳密判定
   は bracket 上方で健全。
2. **根の分離・分類**: squarefree 化 + Sturm 二分 (10^12 scale)。
   left-of-window / in-window / at-t0 / at-t2 / right-of-window。
   境界根は位置ではなく共因子で判定: gcd(sq, I_k) の bracket 内
   Sturm 根個数 = 1 ⟺ 根が窓端そのもの。**整合性 (ep− からの役割交換)**:
   m24 = t^4−8t^3+2t^2+8t+1 (little-endian [1,8,2,−8,1]) は
   **t2 = cot(π/24) (RIGHT 端点)** の最小多項式。at-t2 根 ⟺
   m24 | reduced が 8/8 で一致。I23 は既約でないため (cot(π/23) の
   最小多項式は次数 11) at-t0 には整除要件を課さない (nT0 は情報として
   記録、全形式 0)。
3. **符号構造**: 開窓内根 k 個で開窓を k+1 個の部分区間に分割、
   根不在性は sturmCount で保証、各区間の符号は有理 probe 点での
   exact 符号評価。
4. **below-somewhere 形式間の有理一致排除**: 全ペアの差多項式の
   有理根を列挙し開窓内厳密判定。
5. **有限突合**: B≤40 spot を Sturm 厳密列挙 (Re((A+Bi)^12) < 0 が
   ep+ 条件; **158 個**)、480 形式 × 158 spot の exact ゲーム整数差符号
   vs 分類予測。
6. **prescan 照合**: K2702 の ep+ always 37 形式 ⊆ always-below、
   条件付き候補 0 本との整合。
7. **K2704 反証可能予言の検証**: at-t2 (cot(π/24)) の m24 整除
   8 形式が GEN-K-ATT0 の 9 形式縮退族 − ep+ box (+f14+g14) =
   {−f2+g2, −f2+g10, −f2+f14, +g2+f10, +g2+g14, +f10+g10, +f10+f14,
   +g10+g14} と一致するか (K2704 出版後に初めて実行した
   pre-registered な反証可能テスト)。

## 実装ノート (formscan12m.js からの差分)

- 窓の反転: t0 = cot(π/23) (左・新)、t2 = cot(π/24) (右・旧 t0)。
  BR = (7.27, 7.60)。T0 enclosure = (7275540322183, 7275540322184)·10⁻¹²
  (Sturm 二分で bootstrap、startup check で再検証)。
  T2 enclosure = (7595754112725, 7595754112726)·10⁻¹² (ep− と同一値を
  Sturm 再検証)。
- box_q0 = +f14+g14 (boxq0[12] = boxq0[13] = 1)。
- m24 整除整合の対応づけが t0 → t2 に交換 (m24 は cot(π/24) の minpoly
  であり、ep+ 窓では cot(π/24) が右端点)。
- spot 列挙条件の反転: Re((A+Bi)^12) < 0 (ep+)。
- prescan ep+ always 37 形式・条件付き候補 0 本を埋込み。
- K2704 予言 8 形式の埋込みと set 照合 (predicted ⊆ actual を allOK に
  織り込み、extras は新規縮退形式として別途報告)。

## 主な結果 (allOK=true、決定性 2 回 byte 一致・timestamp 除く)

1. **分類 (480 形式)**: always-below **420** / never-below **58** /
   conditional-1 **1** / identical-to-box 1 (+f14+g14 自身)。
   **479 形式中ちょうど 1 つだけが box_q0 と開窓内で交差**:
   **+2g12**、cross ∈ (7361541009022, 7361541009025)·10⁻¹²、
   **below ⟺ t < cross (低 t 側 below)** (ep− の条件付き 5 本がすべて
   高 t 側だったのと対照的)。交差は無理点 (開窓内有理根なし)。
   s=10 ep+ の条件付き +2g10 (低 t 側) と平行的 (**+2·g_s 族**:
   s=10 → +2g10、s=12 → +2g12)。s=10 ep+ の第 2 条件付き −f2+g8
   (高 t 側) の s=12 対応候補 −f2+g10 は K2704 縮退族に属し
   always-below (開窓内交差なし) — k-ladder のここだけ破綻 (縮退族
   参加による吸収)。
2. **K2704 予言 完全的中**: m24 整除 (at-t2 = cot(π/24)) はちょうど
   **8 形式** = 予言の 8 形式 (missing 0、**extras 0**)。
   atT2Forms も同一の 8。**at-t0 (cot(π/23)) 縮退は 0 形式**
   (全形式 nT0 = 0)。すなわち s=12 両窓で、K2704 点 cot(π/(2s)) =
   cot(π/24) にちょうど 8 形式が縮退し、他端 (cot(π/23), cot(π/25))
   には 1 つも縮退しない — 縮退は K2704 点に集中する。
3. **有理一致排除 (全称)**: 全 479 形式とも開窓内有理根なし ⟹
   **box_q0 と有理 spot で同値になる形式は存在しない**。
   below-somewhere 421 形式 C(421,2) = **88,410 ペア**の開窓内有理一致
   0 ⟹ **below-set 内の値はすべて相異なる**。
4. **有限突合 (exact)**: B≤40 spot を Sturm 厳密列挙 (**158 個**)、
   480 形式 × 158 spot = **75,840 個の exact ゲーム整数差符号が分類
   予測と全一致**。prescan always 37 形式 ⊆ always-below 420。
   prescan 条件付き候補 0 本と整合 (+2g12 は未達成: prescan の
   B≤20 spot は交差の両側にあるため、達成形式なら条件付き候補に
   出ていたはず)。
5. **派生**: +2g12 ∉ 達成 93 形式 (上記の論法で確定)。したがって
   ep+ の達成 below-set の全称構造は always 37 + box で完結
   (prescan rank 38 一定の基礎付け)。

## 出力

- `outputs/formscan12p.json`: 全 480 形式の分類・根 bracket・probe 符号・
  pairwise 有理一致・158 spot 突合・prescan 照合・K2704 予言照合・
  startup 検査 (150,380 bytes)。
- `formscan12p.js`: 検証スクリプト (BigInt exact)。

## 限界 (正確な主張の範囲)

- 480 形式宇宙 (support ≤ 2、係数 {±1,±2}) 内での全称。support ≥ 3 や
  |係数| ≥ 3 は K2701 の原子線形構造制約の下で別途。
- 達成 (achieved) 概念への依存は prescan 照合のみ。formscan 自体は
  480 形式の代数的全称。
- cot(π/23) の最小多項式 (次数 11) の既約性は主張せず、at-t0 には
  整除要件を課していない (nT0 = 0 の観測は gcd 共因子判定に基づく)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 次の接続

- **+2·g_s 族の一般化 (未証明)**: 偶数 s の ep+ 窓で +2·g_s が条件付き
  (低 t 側 below)、ep− 窓で +2·f_s が条件付き (高 t 側 below) —
  s=10, 12 の 4 観測で支持。s=8 (K2693/K2694)・s=14 で反証可能。
  GEN-2GS 候補として次タスクで検証。
- K2704 の s=14 ep− 予言 (m28div 8 形式) は次の s=14 formscan で
  反証可能テストになる。
