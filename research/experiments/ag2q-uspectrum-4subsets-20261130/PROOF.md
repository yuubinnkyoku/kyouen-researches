# K1444 — 正規形hyperovalチャートにおける4点部分集合の決定方向数スペクトル（PROOF）

日付: 2026-11-30 / ステータス: 定理 A, B, C は PROVEN（全称）。観察 D は EXHAUSTIVE（有限）+ CONJECTURE。
kit: `probe_k1444.js`（決定的 probe）、`verify_k1444.py`（独立検証器）、
`out/probe_k1444.json`、`out/verify_k1444.json`。
前提: K1442（external 分類）、K1443（tangent/secant 分類・方向公式 D1–D4・補題 T1）。

## 0. 設定と問題

K1442/K1443 と同一の設定: PG(2,q), q=2^h、H = {P(t)=(t²,t,1)} ∪ {INF, N}。
チャート ℓ∞（external / tangent / conic-secant、K1443 補題 O の 3 軌道）。
チャート点集合 C = H∖ℓ∞ の 4 点部分集合 S に対し、6 本の secant が ℓ∞ と
交わる点（方向）のうち相異なるものの個数を u(S) とする（決定方向数）。
ℓ∞ 上の方向は q+1 個なので、未決定方向数 ū(S) = q+1−u(S)、
**max_u(4) := max_S ū(S) = q+1 − min_S u(S)**（K1441 の bookkeeping 記法）。

**matching 方程式**: K4 の辺は 3 つの完全マッチング M1={ab,cd}, M2={ac,bd},
M3={ad,bc} に分解される。同一マッチングの 2 辺は頂点を共有しない
（共有すれば同一の直線 = 3 点共線で S は退化）。Mi の 2 辺の方向が等しいことを
「matching 方程式 Ei が成立する」と呼び、成立本数を #held(S) とする。
マッチング間で辺を共有するので折り畳みは独立に起こり、

  **u(S) = 6 − #held(S)**（#held=0,1,2,3 ⟹ u=6,5,4,3）。

よって **u(S)=4 ⟺ ちょうど 2 つの matching 方程式が成立**。
「どの 2 つも残りか矛盾を導く」ことが言えれば u=4 は不在になる。

## 1. 定理 A（tangent chart）: u ∈ {3,6} [PROVEN・全称]

tangent chart（ℓ∞ = P(t₀) 接線 = (1,0,t₀²)、または t₀=∞ で Z=0）。
u-座標 u(P(t)) = 1/(t+t₀)、u(INF) = 0（K1443 §1）。N は ℓ∞ 上なのでチャート外。
K1443 補題 T1: dir(x,y) は u_x+u_y のみに依存し単射（INF を含む全ペアで
dir = Φ(u_x+u_y)、Φ 単射）。

3 つの matching 方程式は
u_a+u_b = u_c+u_d、u_a+u_c = u_b+u_d、u_a+u_d = u_b+u_c
であり、char 2 では **いずれも u_a+u_b+u_c+u_d = 0 と同値**。
よって #held ∈ {0,3}、すなわち **u(S) ∈ {3,6}**。
u=3 は「u 値零和」で、その計数は K1443 定理 T の q(q−1)(q−2)/24 個
（q≥4 で ≥1）。∎

## 2. 定理 B（conic-secant chart）: u ∈ {3,5,6}、u=4 不在 [PROVEN・全称]

正規形 ℓ∞: X+Y=0、A-座標 A(P(t)) = (t+1)/t（t∉{0,1}）、A(INF)=1、
方向公式（K1443 補題 S0、全ペア機械照合済み）:
D1: dir(P(s),P(t)) = A_sA_t+1 / D2: dir(x,INF) = A_x+1 /
D3: dir(x,N) = (A_x+1)² / D4: dir(INF,N) = 0。
A はチャート点で単射（t = 1/(A−1)）。4 ケース（K1443 §2 の場合分類を踏襲）:

- **(i) 4 有限点**: 方程式 A_aA_b = A_cA_d、A_aA_c = A_bA_d、A_aA_d = A_bA_c。
  E1∧E2: 両辺の積から A_a²A_bA_c = A_bA_cA_d² → A_a² = A_d²、
  Frobenius（char 2 で x↦x² は単射）で A_a = A_d、distinct に矛盾。
  対称的にどの 2 つも矛盾。**#held ∈ {0,1}**。
- **(ii) INF+3 有限点 {P(a),P(b),P(e),INF}**: 方程式（D1,D2、+1 が落ちる）
  A_aA_b = A_e、A_aA_e = A_b、A_a = A_bA_e。
  E1∧E2: 積から A_a²A_bA_e = A_bA_e → A_a² = 1 → A_a = 1（char 2 で
  x²=1 ⟺ x=1）は INF を意味し有限点と矛盾。**#held ∈ {0,1}**。
- **(iii) N+3 有限点 {P(a),P(b),P(e),N}**: 方程式（D1,D3、+1 が落ちる）
  A_aA_b = A_e²、A_aA_e = A_b²、A_bA_e = A_a²。
  E1∧E2: 積から A_a²A_bA_e = A_e²A_b² → A_a² = A_bA_e = E3。
  対称的に **どの 2 つも残りを導く**。#held ∈ {0,1,3}
  （#held=3 が K1443 の型 B、{A} = λμ₃、h 偶数 (q−4)/3 個）。
- **(iv) INF+N+2 有限点 {P(s),P(t),INF,N}**: 方程式（D1–D4）
  E1: A_sA_t = 1、E2: A_s = A_t²、E3: A_s² = A_t。
  E2∧E3: A_s⁴ = A_s → A_s³ = 1（A_s≠0）→ A_s ∈ μ₃、すると
  E1: A_sA_t = A_s·A_s² = A_s³ = 1 が自動成立（E1 ⟸ E2∧E3）。
  E1∧E2: A_t³ = 1 → A_t ∈ μ₃、A_t ≠ 1（INF でない）なら E3 成立。
  **どの 2 つも残りか矛盾**（μ₃ が自明な h 奇数では 2 つ同時成立は矛盾）。
  #held ∈ {0,1,3}（#held=3 は K1443 の型 A {P(ω),P(ω²),INF,N}、h 偶数 1 個）。

いずれのケースも #held ≠ 2。よって **u(S) ∈ {3,5,6}、u=4 は構造的に不在**
（u=3 ⟺ chart-parallelogram ⟺ K1443 定理 S、h 偶数 (q−1)/3 個、
u=5 は (i)(ii)(iii)(iv) いずれでも起こりうる）。∎

## 3. 定理 C: max_u(4) の確定値 [PROVEN・全称]

max_u(4) = q+1 − minDet、minDet := min_S u(S)。

- **tangent（全 h, q≥4）**: 定理 A より minDet ∈ {3,6}、零和 4-集合は
  q(q−1)(q−2)/24 ≥ 1 個（K1443）なので minDet = 3 → **max_u(4) = q−2**。
- **secant h 偶数 (q≥4)**: 定理 B より u ∈ {3,5,6}、平行四辺形は
  (q−1)/3 ≥ 1 個（K1443 定理 S）なので minDet = 3 → **max_u(4) = q−2**。
- **secant h 奇数 (q≥8)**: 定理 B より u ∈ {3,5,6} かつ u=3 は不在
  （K1443 定理 S: h 奇数で平行四辺形 0 個）→ minDet ∈ {5,6}。
  **u=5 の存在（構成的）**: S = GF(q)*∖{1} として α≠β∈S、γ∈S∖{α,β}、
  δ := αβ/γ とし、4 点を A 値 {α,β,γ,δ} にとる。
  E1: αβ = γδ は構成通り成立。E2: αγ = βδ ⟺ γ²=β² ⟺ γ=β（排除済み）。
  E3: αδ = βγ ⟺ α²=γ² ⟺ α=γ（排除済み）。よって #held = 1、u = 5。
  δ の不良条件は γ = αβ（δ=1）と γ² = αβ（δ=γ）のみで、γ の不良値は
  高々 3 個。|S∖{α,β}| = q−4 ≥ 3+1 = 4（q≥8）なので適切な γ が存在。
  よって minDet = 5 → **max_u(4) = q−4（h 奇数 q≥8、全称）**。
  （機械 witness: 全ての奇数 h∈{3,5,7,9,11} で {P(2),P(3),P(4),P(5)}
  が u=5 を実現 — 象徴的には未説明のパターンとして記録。）

これで K1443 完了ログの「secant h 奇数 minDet=5（q=8,32 で有限実測）」は
**全称定理に昇格**した。

## 4. 観察 D（external chart）: u ∈ {3,5,6} [EXHAUSTIVE + CONJECTURE]

external chart ℓ∞: X+Y+cZ=0（Tr(c)=1）では機械全列挙で
**u=4 が一切現れない**: 全 external chart（全 c）q≤16、先頭 3 つの c で
q=32, 64（probe P1）。u-ヒストグラム例: q=8 c=1 {3:3, 5:81, 6:126}、
q=16 {5:612, 6:2448}、q=64 {5:34320, 6:686400}。
count3 = (q+1)/3（h 奇数）は K1442 と再照合（probe P6）。
external h 奇数の minDet = 3 は K1442 型 A/B で PROVEN なので
**max_u(4) = q−2（external h 奇数）は本項で全称確定**。
external h 偶数の minDet = 5（→ max_u(4) = q−4）は q≤64 で EXHAUSTIVE、
全称は CONJECTURE（u=4 不在の証明未提出）。K1441 の external q=64:60 = q−4
セルと整合（有限観測としての再確認）。

**補題 L（λ-ラベル簡約）[PROVEN・全称]**: ℓ∞: X+Y+cZ=0 上の方向を
λ = y/z ∈ GF(q)∪{∞} でラベルすると、全ペア型で
  λ(P(s),P(t)) = (st+c)/(s+t+1)、λ(P(s),N) = s²+c、λ(P(s),INF) = s、
λ(INF,N) = ∞。導出: secant P(s)P(t) = (1,s+t,st) と ℓ∞ の交点は
(st+c(s+t), st+c, s+t+1)（s+t=1 のとき z=0、st+c = s²+s+c ≠ 0 は
Tr(c)=1 から、ラベル ∞ は正しく (1,1,0) に対応）。secant P(s)N は接線
(1,0,s²)、交点 (y,s²+c,1)。secant P(s)INF は Y+sZ=0、交点 (s+c,s,1)。
Z=0 ∩ ℓ∞ = (1,1,0)。機械照合 q≤256・全 chart（probe P5、verifier V6）。
external の matching 方程式はこれでスカラー方程式になる（全称証明への
道具として記録）。

**u=5 witness（external h 偶数）**: 先頭 chart c で 4 点 {P(0),P(1),P(2),P(3)}
が u=5 を実現することが h∈{2,4,6,8,10,11}（q≤2048）で機械確認
（h≤8 は verifier で独立幾何再検証）。パターンの全称説明は未提出。

**証明失敗の開示**: external u=4 不在の全称証明を退化 polar
B((x,y,z),(x',y',z')) = xz'+zx'（radical = ⟨N⟩、全 polar は N を通る）で
試みた: 「内部接 quadrangle の対角点 2 つが ℓ∞ に載れば ℓ∞ は対角三角形の
一辺で N を通る、N∉ℓ∞ で矛盾」という筋。しかし char 2 では対角三角形の
self-polar 性が一般には成り立たないことを具体計算で確認した
（例: GF(8), X+Y+1=0 系で quadrangle {2,6,4,5} の辺 D1D2=(1,0,3) は
polar(D3)=(1,0,2) と一致しない。一方 {0,1,3,5} では一致する — 一致は
quadrangle 依存）。また N を含む 4 点集合への「退化 quadrangle 極限」論法も、
型 B平行四辺形（D1,D2,D3 ∈ ℓ∞ だが D1D2=ℓ∞ ∌ N）の実在により破綻する。
よって観察 D は CONJECTURE として明示的に留める。

## 5. 機械検証（kit）

- probe P1: 正規形 spectrum 全列挙: tangent/secant q=2..64、external
  全 c q≤16・先頭 3 c q=32,64。12 checks ALL true（spectrum・count3 閉形式・
  #held 構造・uniformity・witness・λ-簡約・minDet 期待値）。
- P2: 軌道内均一性（全 tangent chart q≤16、全 secant q≤8、全 external q≤8）。
- P3: #held 構造: tangent {0,3}、secant 全ケース {0,1,3}（q≤64）。
- P4: witness 探索（secant h 奇数 q≤2048、external h 偶数 q≤2048）。
- P5/V6: λ-ラベル簡約の全ペア PG 幾何照合（q≤256 / verifier q≤256・3 chart）。
- 独立 verifier V1..V11: 桁ごと多項式環 GF、行簡約による交点計算、
  別実装 brute（q≤32 正規形、q≤16 全 external chart）、witness 独立再検証、
  probe 出力との cell-by-cell 突合。ALL_OK、2 走 byte 同一
  （probe sha256 86aaada3…、verify sha256 4eb2bd53…）。

## 6. 限界・スコープ

- 観察 D（external u=4 不在）は q≤64 の完全列挙と q≤2048 の witness に
  とどまり、全称主張ではない。λ-ラベル簡約は次回の証明尝试に使える。
- max_u(4) はチャート 1 本あたりの bookkeeping 量であり、共円ゲームの
  勝敗判定とは直接独立（標準 11×11 空盤・19 roots の verdict は全時点
  UNKNOWN・不消費）。
- u-ヒストグラムの閉形式（u=5,6 の計数の q 多項式）は今後の課題:
  tangent は零和計数で閉じているが、secant/external の {5,6} 内訳は
  データとして記録するに留める。

## 7. 関係

- K1443 を精密化（平行四辺形分類 → 全 4 点集合のスペクトル）。
- K1443 残務「secant h 奇数 minDet=5 の全称化」を閉鎖（定理 C）。
- K1441 bookkeeping セル（external q=64:60）のパターン文脈を提供
  （external h 偶数 q−4 は CONJECTURE、h 奇数 q−2 は PROVEN に昇格）。
- K1442 の external 分類・計数と整合（count3 再照合）。
