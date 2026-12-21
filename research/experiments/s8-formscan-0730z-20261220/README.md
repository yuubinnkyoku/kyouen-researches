# s=8 both-window universal form-sign scan (fast lane s11, 0730z task 11, 2026-12-20)

s=8 (k=5, NA=11) の両窓 (ep−: t ∈ (cot(π/16), cot(π/17)) =
(5.0273394921…, 5.3495275055…)、box_q0 = +g2+g10 (K2685 定理 QG、
K2693 rank anchors); ep+: t ∈ (cot(π/15), cot(π/16)) =
(4.7046301094…, 5.0273394921…)、box_q0 = +f10+g10 = 2Im(z^10)/(1+t²)^5
(K2685 定理 QG、K2694 rank anchors)) における**全 264 原子線形候補形式**
(単原子 11×{±1,±2} = 44 + 2 原子 C(11,2)×4 = 220) について、
h = form − box_q0 の**開窓上の符号構造を全称確定**する。
formscan 系列 (K2697/K2698 s=10、K2703/K2705 s=12) の k-ladder
**下方向**拡張 (k=7 → k=5)。P_h(t) = (1+t²)^5·h ∈ Z[t] (deg ≤ 10)、
B^10·P_h(A/B) === ゲーム整数差 (固定スケール 2K=10)。全演算 BigInt
exact。実装は formscan12m.js / formscan12p.js (K2703/K2705 kit) の
系統的置換 (K=5, NA=11, I15/I16/I17, m16, 窓定数, box, spot 条件)。

## 手法 (すべて厳密・K2703/K2705 と同一)

1. **有理根**: 有理根定理で全列挙。開窓内判定は Sturm 厳密判定:
   ep− 窓: p/q ∈ 開窓 ⟺ I16 := Im((t+i)^16) が (p/q, 10^6) に根 0 個
   かつ I17 := Im((t+i)^17) が根 ≥ 1 (t0 = cot(π/16) は I16 の、
   t2 = cot(π/17) は I17 の bracket 内唯一根)。ep+ 窓: I15 / I16
   (t0 = cot(π/15) は I15 の、t2 = cot(π/16) は I16 の唯一根)。
   I15/I16/I17 は bracket 上方に有理根なし (startup check) ⟹
   Sturm 判定は健全。I16 の有理根は {0, ±1} = cot(kπ/16), k=8,4,12
   のみ (すべて窓の下)。
2. **根の分離・分類**: squarefree 化 + Sturm 二分 (10^12 scale)。
   left-of-window / in-window / at-t0 / at-t2 / right-of-window。
   境界根は位置ではなく共因子で判定。**m16 = t^4−4t^3−6t^2+4t+1**
   (little-endian [1,4,−6,−4,1]、cot(π/16) の最小多項式、次数
   φ(16)/2 = 4) は ep− 窓では**左端点 t0**、ep+ 窓では**右端点 t2**。
   at-cot(π/16) 根 ⟺ m16 | reduced が全形式で 8/8 一致。
   m16 の既約性・m16 | I16・最大根 = cot(π/16) は bootstrap (boot8.js)
   で検証済み、startup check で再検証。
3. **符号構造**: 開窓内根 k 個で開窓を k+1 個の部分区間に分割、
  各区間の符号は有理 probe 点での exact 符号評価。
4. **below-somewhere 形式間の有理一致排除**: 全ペアの差多項式の
   有理根を列挙し開窓内厳密判定。
5. **有限突合**: B≤40 spot を Sturm 厳密列挙 (ep− は Re((A+Bi)^8) < 0
   かつ窓内で **166 個** = K2693 enum と完全一致、ep+ は **150 個** =
   K2694 enum と完全一致)、264 形式 × spot の exact ゲーム整数差符号
   vs 分類予測。
6. **prescan 照合**: K2693 の ep− 達成 always 15 形式 + 条件付き 2 本
   (candA=+g4+f6、crossF=+f8+1)、K2694 の ep+ 達成 always 11 形式
   (注意: K2694 の表記 g6−g10 / f10−g10 は本 kit の正規名では
   +g6−g10 / +f10−g10。K2694 記述の '-g10+g6'/'-g10+f10' と同一形式)。
7. **K2704 反証可能予言の検証** (両窓): at-cot(π/16) の m16 整除
   8 形式が GEN-K-ATT0 の 9 形式縮退族 − 各窓 box と一致するか
   (missing / extras)。
8. **GEN-2GS 予想の検証**: ep− 窓で +2f8 が条件付き (高 t 側 below)、
   ep+ 窓で +2g8 が条件付き (低 t 側 below) か
   (s=10/12 の 4 観測で支持されていた予想の s=8 テスト)。

## 主な結果 (両スクリプトとも allOK=true、決定性 2 回 byte 一致・timestamp 除く)

### ep− (formscan8m.js、K2693 窓)

1. **分類 (264 形式)**: always-below **231** / never-below **29** /
   conditional-1 **3** / identical-to-box 1 (+g2+g10 自身)。
   3 条件付きは**すべて below ⟺ t > t_cross (高 t 側 below)**:
   - **+2f8** ∈ (5173368361048, 5173368361051)·10⁻¹² — 新規
     (GEN-2GS ep− 半分 +2·f_s 族の s=8 支持観測)
   - **+g4+f6** ∈ (5174450414007, 5174450414009)·10⁻¹² —
     K2693 candA の 1e-15 bracket (5174450414008540,
     5174450414008541)·10⁻¹⁵ を包含
   - **+f8+1** ∈ (5235481030174, 5235481030177)·10⁻¹² —
     K2693 crossF の 1e-15 bracket (5235481030174335,
     5235481030174336)·10⁻¹⁵ を包含
   交差はすべて無理点 (開窓内有理根なし)。
2. **K2704 予言 完全的中**: m16 整除 (at-t0 = cot(π/16)、LEFT 端点)
   はちょうど **8 形式** = 9 形式縮退族 − ep− box (+g2+g10) =
   {−f2+g2, −f2+g6, −f2+f10, +g2+f6, +f6+g6, +f6+f10, +g6+g10,
   +f10+g10} (missing 0、**extras 0**)。**at-t2 (cot(π/17)) 縮退は
   0 形式** (全形式 nT2 = 0)。
3. **有理一致排除 (全称)**: 全 263 形式とも開窓内有理根なし ⟹
   box_q0 と有理 spot で同値になる形式は存在しない。
   below-somewhere 234 形式の C(234,2) = **27,261 ペア**の開窓内
   有理一致 0 ⟹ below-set 内の値はすべて相異なる。
4. **有限突合 (exact)**: 264 × 166 = **43,824 個**の exact ゲーム
   整数差符号が分類予測と全一致。prescan always 15 ⊆ always-below
   231、prescan 条件付き {+g4+f6, +f8+1} は両方とも universal scan
   でも条件付き (高 t 側 below) で整合。

### ep+ (formscan8p.js、K2694 窓)

1. **分類 (264 形式)**: always-below **225** / never-below **37** /
   conditional-1 **1** / identical-to-box 1 (+f10+g10 自身)。
   **263 形式中ちょうど 1 つだけが box_q0 と開窓内で交差**:
   - **+f6+f8** ∈ (4713122332701, 4713122332704)·10⁻¹²、
     **below ⟺ t > cross (高 t 側 below)** — 新規・既存 k-ladder
     (s=10/12 ep+) に平行なし (s=12 では +f10+f12 が K2704 縮退族に
     属し always-below、s=10 では +f8+f10 は条件付きでない)。
     交差は無理点。
2. **GEN-2GS 予想の ep+ 半分は s=8 で反証**: 予想では +2g8 が
   条件付き (低 t 側 below) のはずだが、**+2g8 は never-below**
   (開窓内で box_q0 と一度も交差しない。独立 float 検証でも
   +2g8 − box ≥ +4.8·10⁻² > 0 が全窓で成立)。+2·g_s 族の条件付き
   交差は s=10 (+2g10)・s=12 (+2g12) のみで、一般偶数 s の主張は偽。
   残存形は「s ≥ 10 で条件付き」への制限。
3. **K2704 予言 完全的中**: m16 整除 (at-t2 = cot(π/16)、RIGHT 端点)
   はちょうど **8 形式** = 9 形式縮退族 − ep+ box (+f10+g10) =
   {−f2+g2, −f2+g6, −f2+f10, +g2+f6, +g2+g10, +f6+g6, +f6+f10,
   +g6+g10} (missing 0、**extras 0**)。**at-t0 (cot(π/15)) 縮退は
   0 形式** (全形式 nT0 = 0)。すなわち s=8 両窓で、K2704 点
   cot(π/(2s)) = cot(π/16) にちょうど 8 形式が縮退し、他端
   (cot(π/15), cot(π/17)) には 1 つも縮退しない — 縮退の K2704 点
   集中が s=8 でも成立 (s=8/10/12 両窓 6/6)。
4. **有理一致排除 (全称)**: 全 263 形式とも開窓内有理根なし。
   below-somewhere 226 形式の C(226,2) = **25,425 ペア**の開窓内
   有理一致 0。
5. **有限突合 (exact)**: 264 × 150 = **39,600 個**の exact ゲーム
   整数差符号が分類予測と全一致。prescan always 11 (K2694、正規名
   +g6−g10・+f10−g10 を含む) ⊆ always-below 225、prescan 条件付き
   候補 0 本と整合 (+f6+f8 は K2694 の達成 below-set 11 値に現れない
   ⟹ 未達成、K2694 R12-UNIV の rank 12 一定と両立)。

### 派生 (K2693/K2694 との合わせ)

- ep−: +2f8 は K2693 の達成 below-set (always 15 + candA + crossF)
  に現れない ⟹ **未達成** (K2705 の +2g12 論法と同一)。
- ep+: +f6+f8 は K2694 の達成 below-set (exactly 11 値・spot 不変)
  に現れない ⟹ **未達成**。達成 below-set は always 11 + box で
  完結 (K2694 R12-UNIV の基礎付け)。

## 出力

- `outputs/formout8m.json`: ep− 全 264 形式の分類・根 bracket・probe
  符号・pairwise 有理一致・166 spot 突合・prescan 照合・K2704 予言
  照合・startup 検査 (87,085 bytes)。
- `outputs/formout8p.json`: ep+ 同上 (150 spot 突合・GEN-2GS 反証
  記録込み、85,333 bytes)。
- `formscan8m.js` / `formscan8p.js`: 検証スクリプト (BigInt exact)。

## 限界 (正確な主張の範囲)

- 264 形式宇宙 (support ≤ 2、係数 {±1,±2}) 内での全称。support ≥ 3
  や |係数| ≥ 3 は K2701 の原子線形構造制約の下で別途。
- 達成 (achieved) 概念への依存は prescan 照合のみ。formscan 自体は
  264 形式の代数的全称。
- cot(π/15)・cot(π/17) の最小多項式の既約性は主張せず、at-t0 (ep+)
  / at-t2 (ep−) には整除要件を課していない (nT0/nT2 = 0 は gcd
  共因子判定に基づく観測)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 次の接続

- GEN-2GS は本実験で ep+ 半分が反証された。残る問題: (a) ep− 半分
  (+2·f_s 高 t 側条件付き) の一般偶数 s 証明 (s=8/10/12 で 3/3
  支持)、(b) ep+ 半分の残存形「s ≥ 10 で +2·g_s が条件付き」の
  s=14 での反証可能テスト、(c) s=8 ep+ 固有の +f6+f8 交差の
  機構 (なぜ k-ladder 最下段だけ +f_{s−2}+f_s が交差するのか)。
- K2704 の s=14 予言 (m28div 8 形式、m28 = cot(π/28) の minpoly、
  次数 φ(28)/2 = 6) は s=14 formscan で反証可能テストになる。
