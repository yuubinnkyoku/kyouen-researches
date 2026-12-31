---
id: K8267
title: "3×m・q=4 comp2 テンプレート分解の K 完全性反証と Diophantine 修正分解: **span 48 が m=49 で活性化（C(49) = 492 ≠ 490・K2068 の K9 外挿を反証）・テンプレート集合は無限（uv = a₂²+4 パラメータ化・u=1 列 3,9,19,33,51,73,99,…）・span 63/99 は 144 類（mult 補正 comp2 = 72·Σ mult(k)·(m−k)）・m=4..100 で 64/64 PASS・span 集合 ≤ 99 まで予測と完全一致**"
kind: proposition
status: computed
date: 2026-12-31
experiment: research/experiments/three-row-q4-comp2-diophantine-20261231/
topics: [rectangles, generalization, q4, closed-form, refutation, verification, number-theory, asymptotics]
aliases: [q4 comp2 diophantine family, K incompleteness refutation, mult-corrected template decomposition, uv=a2^2+4 parameterization]
relations:
- type: refutes
  target: K2068
  note: "K2068 主張 2 の外挿部分（K = {3,9,15,19,21,24,33,35,37} がテンプレート集合全体・各 k に常に 72 類・K 有限）を反例で否定: span 48 が m=49 で活性化し C(49) = 492 ≠ 490（K9 予測）、span 63・99 は 144 類、u=1 サブファミリー s = (a₂²+2a₂+3)/2（a₂ 奇数）は無限。K2068 の機械検証済み部分（m=4..30 の分解・k ≤ 29 の完全性・構造定理 D）と k=33/35/37 の活性化予測は否定されない（本 item で m=31..40 が確認済み）"
- type: extends
  target: K2068
  note: "K2068 次課題 1（テンプレート分解の全称化）への回答: 正則テンプレートの det4zero 条件が Diophantine 方程式 s(2a₁−a₂) = 2a₁²−a₂²−2 ⟺ uv = a₂²+4 と同値であることを紙証明し、解集合を mult 込みで機械検証（m=4..100）。72 類の組合せ論的導出と K_true の幾何的完全性の全称証明は残課題"
- type: depends_on
  target: K1671
  note: "モデル規約（3×m 行フル・原子=220 等列和/211 det4=0・comp2 = (2,2,2) の 220×2+211 三重項）を継承"
- type: depends_on
  target: K2068
  note: "構造定理 D（共通行・同一点対・等弦和）と直接カウンターの較正基準（m=4..30 出版値）を前提として使用"
artifacts:
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/direct_comp2.js, role: direct-counter}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/diophantine_candidates.js, role: candidate-enumerator}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/verify_diophantine_identity.js, role: identity-verifier}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/span_growth.js, role: density-measurement}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/output/verify_diophantine_identity.txt, role: verification-report}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/output/direct_comp2_41_60.jsonl, role: refutation-record}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/output/direct_comp2_100.jsonl, role: out-of-sample-record}
---

## 主結果

3×m・q=4 行フルモデル（K1671 規約）の comp2[(2,2,2)] テンプレート
分解について:

1. **K2068 K9 外挿の反証（有限反例）**: K2068 は
   comp2 = 72·Σ_{k∈K}(m−k)・K = {3,9,15,19,21,24,33,35,37} を
   m=4..30 で機械検証し K の完全性を k ≤ 29 で検証済みとして
   提示した。直接全列挙カウンター（第三系・下記）を m=31..100 に
   拡張すると、**m=49 で span 48 のテンプレート（72 類）が活性化し
   C(49) = 492 ≠ 490 で K9 外挿は反証**。以降 span 51, 53, 55, 57
   (m=52, 54, 56, 58)、**span 63 (m=64・144 類)**、73 (m=74)、
   80 (m=81)、81 (m=82)、87 (m=88)、89 (m=90)、96 (m=97)、
   **span 99 (m=100・144 類)** が順次活性化。K9 分解自体は
   m ≤ 48 で厳密に正しい（m=31..40 は K2068 予測 C(34)=228・
   C(36)=258・C(39)=310 どおり・k=33/35/37 の活性化を確認）。
2. **正則 Diophantine ファミリー（紙証明）**: 正則テンプレート
   （cr pair = {0,s}・rows (cr,r₁,r₂) = (0,1,2)・
   C = (0,0),(s,0),(a₁,1),(a₂,2)・A/B は 220）の 211 条件は
   **2(a₁² − s·a₁ + 1) = a₂² − s·a₂ + 4**、すなわち
   **s(2a₁ − a₂) = 2a₁² − a₂² − 2**。a₁ の二次方程式の判別式
   Δ = (s−a₂)² + a₂² + 4 が平方数 t² ⟺
   (t−(s−a₂))(t+(s−a₂)) = a₂² + 4 から、整数解は
   **uv = a₂² + 4・a₁ = (a₂−u)/2・s = a₂ + (v−u)/2**
   （1 ≤ u ≤ a₂・u ≡ a₂ (mod 2)・v ≡ u (mod 2)・a₁, a₂ < s/2・
   a₁ = 0 は許容）で完全パラメータ化される。u=1 列
   s = (a₂²+2a₂+3)/2（a₂ 奇数）は 3, 9, 19, 33, 51, 73, 99, 129,
   163, … の無限列を与え、**テンプレート span 集合は無限**。
   K の 9 元素は a₂ ≤ 14 の解に一致: (a₁,a₂) = (0,1)→3・(1,3)→9・
   (2,6)→15・(2,5)→19・(3,10)→21・(3,8)→24・(3,7)→33・(4,10)→35・
   (5,14)→37。K2068 の K はこの Diophantine 解集合の最初の
   9 個（機械検証窓 m ≤ 40 では 48 > 39 のため矛盾しない）。
3. **修正分解（mult 補正・機械検証 m=4..100）**:
   **comp2 = 72·Σ_{k∈K_true, k≤m−1} mult(k)·(m−k)**
   （mult(k) = span k の Diophantine 解の個数・C(m) = comp2/36）。
   span ≤ 99 の観測集合が Diophantine 予測と完全一致
   （missing 0・extra 0）・classes = 72·mult・inst = classes·(m−span)
   が全点で成立・m=4..30 は K2068 出版値と全点一致・
   m=100 out-of-sample で span 87/89/96/99 と mult(99)=2
   （144 類）を予測どおり確認（C(100) = 2220 = 2Σmult(100−k)）。
   検証: 64/64 PASS（verify_diophantine_identity.js）。
4. **漸近の修正**: K2068 主張 7 の前提「K 有限（|K| = 9）なので
   C = Θ(m)」は反証。C(m)/m は単調増加（m=40: 8.2・m=60: 12.7・
   m=85: 18.7・m=100: 22.2）。u=1 列のみで C = Ω(m^{3/2})。
   span 密度は S=200..3200 で 0.210, 0.205, 0.188, 0.180, 0.172
   （count ≈ S^0.93）と緩やかに減少。C = O(m²) なので
   δ₃ への comp2 寄与 216·comp2/(m³(m−1)³) = O(1/m⁴) は
   結論として不変（前提のみ修正）。密度の極限挙動と
   C = Θ(m²) かどうかは open。

## 証明骨子（補題 1-3・「解 → テンプレート」方向の全称証明）

- 補題 1: 異なる 2 行の等列和 k の点対 2 組は 220 原子
  （中心 x = k/2・y₀ は行座標から常に可解）。
- 補題 2: (0,0),(s,0) を含む円の中心は (s/2, y₀)。(a₁,1) が
  円上 ⟺ a₁² − s·a₁ + 1 = 2y₀、(a₂,2) が円上 ⟺
  a₂² − s·a₂ + 4 = 4y₀。両者の y₀ 一致がテンプレート方程式。
  3 行に点が分布するので非共線は自明。
- 補題 3: テンプレート方程式を a₁ の二次式とすると
  a₁² − s·a₁ + (s·a₂ − a₂² − 2)/2 = 0・判別式
  Δ = (s−a₂)² + a₂² + 4。Δ = t² とおくと
  t² − (s−a₂)² = a₂² + 4 ⟺ (t−(s−a₂))(t+(s−a₂)) = a₂²+4。
  u := t−(s−a₂)・v := t+(s−a₂) から v−u = 2(s−a₂)・u+v = 2t・
  a₁ = (s−t)/2 = (a₂−u)/2（他根 a₁' = s−a₁ は同一点対の鏡映）。
  逆は代入で従う。a₁ = 0（u = a₂）は P₁ = P₀ を許す（span 3）。
  aᵢ = s/2 は点対の退化で除外。
- 方向性: 「Diophantine 解 → テンプレート」は全称証明済み。
  「テンプレート → Diophantine 解」（K_true の幾何的完全性・
  72 類の役割割当計数の導出）は m ≤ 100 で機械検証のみ。

## エピステミック状態

- 反証 (1): 有限全列挙による厳密反例（span 48・m=49）。
- 修正分解 (3): m=4..100 の機械検証（computed）。全称は open。
- 補題 1-3: 紙証明（proved・「解 → テンプレート」方向）。
- 漸近 (4): Ω(m^{3/2}) は u=1 列から証明可能・O(m²) は自明。
  密度の極限・Θ(m²) 与否は open。
- 直接カウンターは m=4..30 で K2068 出版値（round2_identity_check.txt
  の C 系列 2,4,6,8,10,12,16,…,178）と全点較正一致。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending
  scratch・WIN/LOSS 判定は chain owner 専権・check.py/build.py 未実行
  （repo checkout なし・慣例開示）・パソコン到達不可
  （scheduled task 実行）。

## 次の課題

1. K_true の幾何的完全性の紙証明（K2068 構造定理 D の役割割当
   3·2·3·2 と ρ・x 選択の場合分け全列挙 → すべてのテンプレートが
   正則 Diophantine 解に帰着）と 72 類の組合せ論的導出。
2. mult(k) の分布則（divisor 関数 d(a₂²+4) との関係・mult ≥ 3 の
   最小 span の特定。予測: s=165 は mult 2・mult 3 の候補探索）。
3. span 密度の極限挙動（lim inf > 0 なら C = Θ(m²)）と
   δ₃ 転反位置（K2068 推定 m ≈ 45-55）への影響の再評価。
4. comp0/comp1 への影響（f′ = 58m−858 の m > 30 延長で
   新 span 活性化の痕跡があるか）。
5. 4×m・q=8 への一般化（行 4・行ペアの cr 候補増加に伴う
   Diophantine 条件の変化）。
