---
id: K2204
title: "3×m・q=6 欠損率の Θ 定理: δ(m) = Θ(1/m⁴)（無条件）— K2051 供給線形定理 S(N)=Θ(N) の q=6 合成（N₆ = Θ(m²) は K2043 の 6 点円計数公式経由）+ 新規 Lemma P（δ₂ = O(m^{−7+o(1)})・c₆(P,Q) = O(m^{1+o(1)})・c₆(P) = O(m^{2+o(1)})・入力は r₂ ≤ 8τ = m^{o(1)}）で Bonferroni 両側確定。K1667 の観測「δ=Θ(m⁻⁴)・δ/δ₁→0.999992」を無条件定理化し 3×m レーンの q 列（q=4: Θ(m⁻¹)・q=5: Θ(m⁻³)・q=6: Θ(m⁻⁴)・q≥7: δ≡0）を Θ レベルで完成。機械検証: テンプレート計数が出版 N(m) を m=5..100 全 96 点で再現（m=46..100 はカタログ系との新規交叉）・Bonferroni 整数サンドイッチ 96/96・幾何 brute force との原子集合完全一致 m=5..12・incidence 恒等式 96/96"
kind: theorem
status: proved
date: 2026-12-12
experiment: research/experiments/three-row-q6-delta-theta-1600z-20261212/
topics: [rectangles, maximal-safe, variants, asymptotics, number-theory, verification]
aliases: [q6 delta theta m-4, 3xm q6 欠損率 Θ定理, six-point circle supply synthesis]
relations:
- type: depends_on
  target: K2051
  note: "供給線形定理 S(N)=Θ(N)（無条件・Ikehara–Wiener）を q=6 に適用: N₆ ≤ m·S(m−1) = O(m²)・N₆ ≥ ((m−1)/2)·S(⌊(m−1)/2⌋) = Ω(m²)。K2051 の帰結リストは q=5 までで q=6 には未適用 — 本項がその合成を実行。"
- type: depends_on
  target: K2043
  note: "円構造定理・6 点円計数公式 N₆c(m) = Σ_{全座標非零解, max ≤ m−1}(m−max) を N₆ の入力として使用。本キット Part A で m=5..100 全点を出版 N(m) と照合（K2043 自身のカタログ照合は m ≤ 45・m=46..100 の 55 点がコードタプル系との新規交叉検証）。"
- type: extends
  target: K1667
  note: "K1667 が F 表 m=5..100 から「観測」と記録した δ=Θ(m⁻⁴)（δ/δ₁ = 0.999992 @ m=100）を無条件定理として確定。K1658 の一般上界 O(m^{3−q}) = O(m⁻³) を一桁改善し下側も一致。出版 F 表（byte-exact コピー・sha256 18f2392a…）は本キット Bonferroni 整数検査の入力。"
- type: related
  target: K0070
  note: "m ≥ 9 で全極大 = 行フル 15 石（証明済）により F 漸近式が全極大安全配置総数の漸近式でもある。"
- type: related
  target: K2052
  note: "定数レベルは未解決: N₆/m² → C₆ 予想（S(x) ~ c*x から C₆ = c*/2 ≈ 0.248・δ·m⁴ → 4000c* ≈ 1984。実測 N/m² = 0.222・δ·m⁴ = 1830 @ m=100 で下から接近中）。q=5 の K2052（N₅/m² → 3c*+κ）と同型の未解決。"
artifacts:
- path: research/experiments/three-row-q6-delta-theta-1600z-20261212/README.md
  role: proof
  note: 定理・証明構造・Lemma P・検証スタック・次課題
- path: research/experiments/three-row-q6-delta-theta-1600z-20261212/scripts/q6_delta_theta.js
  role: code
  note: 検証スクリプト（A テンプレート vs 出版 N・B δ₁ 閉形式・C 厳密 IE-2 + Bonferroni 整数・D 幾何 brute force 集合一致・E incidence/t クラス・F 傾向）
- path: research/experiments/three-row-q6-delta-theta-1600z-20261212/input/f3xm_q6_m5_100_published.json
  role: data-input
  note: 出版 F 表（K1667）の byte-exact コピー（出版実体と sha256 照合済み）
- path: research/experiments/three-row-q6-delta-theta-1600z-20261212/output/output_q6_delta_theta.json
  role: data
  note: 全検証結果（partA 96/96・partB 96/96・partC 96/96 整数サンドイッチ・partD 8/8 集合一致・partE 96/96）
- path: research/experiments/three-row-q6-delta-theta-1600z-thirdparty-xcheck-1615z-20261212/README.md
  role: verification
  note: 第三者検証キット（X1..X5）— scripts 2本・transcript 2本（RERUN-OK / INDEP-OK）・MANIFEST-sha256 5ファイルpin・全ファイル fetch-back byte-exact
scope: >-
  3×m・q=6（3行×m列・共円6点禁止）の行フル15石配置の欠損率
  δ(m) = 1 − F/C(m,5)³ の m→∞ 漸近。主定理は無条件の全称命題
  （紙証明・入力は出版済み証明と古典的 divisor bound のみ）。
  機械検証は有限確認（m ≤ 100・決定的・単回実行）。
  11×11 空盤の game-theoretic 値とは無関係。
---

## 主定理

**δ(m) = Θ(1/m⁴)**（無条件）。より強く δ₂ = O(m^{−7+o(1)}) なので
**δ/δ₁ → 1**。したがって **F(m) = C(m,5)³·(1 − Θ(m⁻⁴))** であり、
m ≥ 9（K0070・証明済）では 3×m・q=6 の全極大安全配置総数の漸近形。

3×m レーンの q 列は本項で Θ レベルが完成:

| q | δ の真のオーダー | 根拠 |
|---|---|---|
| 4 | Θ(m⁻¹) | K1671（13.5/m ≤ δ ≤ 486/m）・定数 18 は K2057 T1/T4 |
| 5 | Θ(m⁻³) | K2048（δ₂/δ₁ → 0）+ K2051（N₅ = Θ(m²)） |
| 6 | Θ(m⁻⁴) | 本項 |
| ≥ 7 | δ ≡ 0（行フルモデルで恒等） | 3 行盤の円は ≤6 点 ⟹ q 点円不存在 |

## 証明の構造（出版済み定理の合成・新規は Lemma P のみ）

1. **原子 ⟷ 6 点円（全単射）**: 円と水平線は ≤2 点 ⟹ 盤上の円は
   ≤6 点・6 点なら行形状 (2,2,2)。行 5 石 < 6 なので直線 6 点は
   行フル配置に含まれ得ない。6 点共円部分集合はその円の盤上点全体と
   一致。各原子の包含確率 P = [C(m−2,3)/C(m,5)]³ = [20/(m(m−1))]³。
2. **N₆ = Θ(m²)**: K2043 計数公式
   N₆c(m) = Σ_{2V²=U²+W²+8, U,V,W≥1, max ≤ m−1}(m − max) と
   K2051 S(N) = Θ(N) から上界 N₆ ≤ m·S(m−1)・下界
   N₆ ≥ ((m−1)/2)·S(⌊(m−1)/2⌋)。
3. **δ₁ = N₆·[20/(m(m−1))]³ = Θ(m⁻⁴)**。
4. **Lemma P（新規・紙証明）: δ₂ = O(m^{−7+o(1)})**。
   - 異なる 2 円は ≤2 点共有 ⟹ ペアは t ∈ {0,1,2} クラス。
   - 任意の円の格子点数 ≤ r₂(R²) ≤ 8τ(R²) = m^{o(1)}
     （外接半径 R = abc/4K ≤ 4m³・最小格子三角形面積 1/2）。
   - c₆(P,Q) ≤ Σ_{c∋P,Q} C(n_c−2,4) ≤ (max n_c)³(3m−2)/24 = O(m^{1+o(1)})
     （P,Q を通る円束: 他の盤点はちょうど 1 つの束円に乗る）。
   - c₆(P) ≤ Σ_{c∋P} C(n_c−1,5) ≤ (max n_c)⁴·O(m²)/120 = O(m^{2+o(1)})
     （Σ_{c∋P} C(n_c−1,2) ≤ C(3m−1,2)・k ≤ 2C(k,2)+1）。
   - t=2 ペア = Σ_{P<Q} C(c₆(P,Q),2) ≤ (max/2)·15N₆ = O(m^{3+o(1)})、
     t=1 ≤ (max/2)·6N₆ = O(m^{4+o(1)})、t=0 ≤ C(N₆,2) = O(m⁴)。
   - P[A∩B] = Π_r C(m−u_r,5−u_r)/C(m,5) ≤ c·m^{−(12−t)}
     （Σu_r = 12−t・u_r ≤ 4 < 5 は常に成立）。
   - δ₂ ≤ O(m^{−7+o(1)}) + O(m^{−7+o(1)}) + O(m⁻⁸) = O(m^{−7+o(1)})。
5. **Bonferroni**（常に成立）: δ₁−δ₂ ≤ δ ≤ δ₁ ⟹ δ = Θ(m⁻⁴)・
   δ₂/δ₁ = O(m^{−3+o(1)}) → 0 ⟹ δ/δ₁ → 1。∎

## 独立検証（キット three-row-q6-delta-theta-1600z-20261212・~5 秒・全 PASS）

1. **Part A 96/96**: テンプレート計数公式（解列挙 + 平行移動・
   パリティは U,V,W 同値類で自動）が出版 N(m) を m=5..100 全点で再現。
   m=46..100 の 55 点はコードタプル・カタログ系（K1664/K1665 経由の
   K1667）と Diophantine テンプレート系（K2043）の新規交叉検証。
2. **Part B 96/96**: δ₁ = N·[20/(m(m−1))]³ が出版 first_order_frac と
   全点一致（最大相対差 6.2e-11 = 出版値 float 経路の桁落ち）。
3. **Part C 96/96（BigInt 整数比較）**: IE 第 2 次項 δ₂·D =
   Σ_{ペア} Π_r C(m−u_r,5−u_r) を厳密計算し、Bonferroni サンドイッチ
   δ₁−δ₂ ≤ δ ≤ δ₁ を D 倍整数比較で全点検証
   （δ₁·D = N·C(m−2,3)³・bad = D − F）。寄与ペア数 = C(N,2) は
   出版 ie_levels[2] と全点一致。δ₂/δ₁ = 0.052(10) → 3.2e-3(20) →
   8.5e-6(100) と O(m^{−3+o(1)}) 的に減少。
4. **Part D 8/8（幾何独立実装）**: m=5..12 で C(3m,6) 全部分集合を
   4×4 整数行列式（非共線 3 点基底の共円判定）で列挙した原子集合が
   テンプレート円集合と**集合完全一致**（missing=0・extra=0・
   行形状違反 0・m=12 で 1,947,792 組合せ）。
5. **Part E 96/96**: incidence 恒等式 Σ_P c₆(P) = 6N・
   Σ_{P<Q} c₆(P,Q) = 15N 全点成立・ペア重複 t ≤ 2 全点成立。
   max c₆(P,Q) = 8・max c₆(P) = 56 (m=100)（理論上界 O(m^{1+o(1)})・
   O(m^{2+o(1)}) に対し十分余裕）。t=2/m³ = 0.0274 (m=100)。
6. **Part F（sanity）**: 供給 S(N)/N = 0.48/0.464/0.494/0.4912
   (N=100..5000) は K2051 の等分布予想定数 c* ≈ 0.4959 と整合。
   N₆(100) = 2220 は Θ 換算ステップ [980, 4800] の間。

## 第三者検証（2026-12-12・2レーン独立・欠陥ゼロ）

- **1615zレーン包括xcheck**（`three-row-q6-delta-theta-1600z-thirdparty-xcheck-1615z-20261212`）:
  X1 輸送pin 4/4・X2 出版script全part再実行・X3 Part D 幾何総当たり m≤12・
  X4 独立 Diophantine 列挙（全96点）・X5 テンプレート式再導出+Lemma P 検査。
  **XCHECK_Q6 OK=5 BAD=0**。transcript 出版済み（1615zレーン・2026-12-12）:
  output/xcheck_rerun.json = RERUN-OK（nDiffs 0）・output/xcheck_indep.json =
  INDEP-OK（I1 setDiffs 0・nDiffs 0・supply 一致・I2 m=5..12 で 4x4 行列式と
  BigInt 有理数の両述語が全 4,157,574 組合せで不一致 0・I3 恒等式違反 0）。
  MANIFEST-sha256 がキット 5 ファイルを pin（fetch-back byte-exact 検証済み）。
  所見2件（影響なし）: ①出版 script partC の u_r>5 枝刈り continue は死にコード
  ②q 列表見出し「依据」（中国語）は「根拠」に修正済み
  （2026-12-12 1605z amend・数学的内容への影響なし）。
- **1605zレーン補遺xcheck**（`three-row-q6-delta-theta-1600z-xcheck-addendum-1605z-20261212`）:
  新規軸 A1 反射法幾何原子列挙（N(m) を m=5..100 全96点で幾何系として初めて
  全範囲確認・テンプレート集合と m=5..12 で完全一致・計数公式全点一致）・
  A2 F(10) bitmask 直接総当たり 13,336,920 完全一致（K1667 brute 範囲 m=5..9
  を1点延長）・A3 Python Fraction 外接円で m=5..10 全56原子を直接検証。
  **INDEP_Q6_GEOM OK=407 BAD=0（2回実行同一）**。

## 定数レベル（未解決・予想のみ）

計数公式と S(x) ~ c*x（K2051 等分布予想）から
**N₆/m² → c*/2 ≈ 0.248・δ·m⁴ → 4000c* ≈ 1984** が予想される。
実測: N/m² = 0.17(20) → 0.222(100)・δ·m⁴ = 1581(20) → 1830(100)
（1/m 補正が大きく下から接近中）。C₆ の存在・値の確定は
q=5 の K2052 と同型の未解決（Hooley 型等分布）。

## エピステミック状態

- 主定理は無条件の数学的定理（紙証明・入力は K2043/K2051/K0070 の
  出版済み証明と古典的 divisor bound（r₂(n) ≤ 8τ(n)・τ(n) = n^{o(1)}）のみ）。
- 機械検証は有限確認（決定的・単回実行）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。
- K2204 は仮番号（main 反映時に空きを確認して付番）。
