---
id: K8267
title: "3×m・q=4 comp2 テンプレート分解の万能閉形式（構造定理 D から導出）: **comp2 = 72·Σ mult(k)·(m−k)（∀m ≥ 4・mult は Diophantine 解の個数）・テンプレート span 集合 = {s : a₂(s−a₂) − 2a₁(s−a₁) = 2} = uv = a₂²+4 パラメータ化（無限・K2068 の K9 完全性外挿を反証: span 48 が m=49 で活性化・C(49) = 492 ≠ 490・span 63/99 は 144 類）・54 役割ファミリーの 2 类型帰着（紙証明）・72 類 = 18 ファミリー实例 × 4 x-選択（紙証明+s=3 有限検証）**"
kind: proposition
status: proved
date: 2026-12-31
experiment: research/experiments/three-row-q4-comp2-diophantine-20261231/
topics: [rectangles, generalization, q4, closed-form, refutation, verification, number-theory, asymptotics]
aliases: [q4 comp2 universal closed form, K incompleteness refutation, mult-corrected template decomposition, uv=a2^2+4 parameterization, 54 role families, 72=18x4 class count]
relations:
- type: refutes
  target: K2068
  note: "K2068 主張 2 の外挿部分（K = {3,9,15,19,21,24,33,35,37} がテンプレート集合全体・各 k に常に 72 類・K 有限）を反例で否定: span 48 が m=49 で活性化し C(49) = 492 ≠ 490（K9 予測）、span 63・99 は 144 類、u=1 サブファミリー s = (a₂²+2a₂+3)/2（a₂ 奇数）は無限。K2068 の機械検証済み部分（m=4..30 の分解・k ≤ 29 の完全性・構造定理 D）と k=33/35/37 の活性化予測は否定されない（m=31..40 で確認済み）"
- type: extends
  target: K2068
  note: "K2068 次課題 1（テンプレート分解の全称化）を完了: 構造定理 D → 54 役割ファミリー → 2 类型方程式 → canonical Diophantine → 72·mult クラス計数の証明チェーンにより comp2 = 72Σmult(k)(m−k) を全称確定（∀m ≥ 4）"
- type: depends_on
  target: K1671
  note: "モデル規約（3×m 行フル・原子=220 等列和/211 det4=0・comp2 = (2,2,2) の 220×2+211 三重項）を継承"
- type: depends_on
  target: K2068
  note: "構造定理 D（共通行・同一点対・等弦和・C ⊇ cr 点・紙証明済み）を証明チェーンの前提として使用。直接カウンターの較正基準（m=4..30 出版値）も使用"
artifacts:
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/direct_comp2.js, role: direct-counter}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/family_universality.js, role: family-enumerator}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/count_classes_all.js, role: class-count-verifier}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/verify_diophantine_identity.js, role: identity-verifier}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/diophantine_candidates.js, role: candidate-enumerator}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/span_growth.js, role: density-measurement}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/scripts/mult_distribution.js, role: mult-distribution}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/output/verify_diophantine_identity.txt, role: verification-report}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/output/family_universality.txt, role: family-universality-report}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/output/count_classes_all.txt, role: class-count-report}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/output/direct_comp2_41_60.jsonl, role: refutation-record}
- {path: research/experiments/three-row-q4-comp2-diophantine-20261231/output/direct_comp2_100.jsonl, role: out-of-sample-record}
---

## 主結果

3×m・q=4 行フルモデル（K1671 規約）の comp2[(2,2,2)]:

1. **万能閉形式（∀m ≥ 4・証明は下記チェーン）**:
   **comp2(m) = 72·Σ_{k∈K_true, k≤m−1} mult(k)·(m−k)**
   （C(m) := comp2/36 = 2Σmult(k)(m−k)）。K_true =
   {s ≥ 3 : ∃ 0 ≤ a₁, a₂ < s/2, **a₂(s−a₂) − 2a₁(s−a₁) = 2**}、
   mult(k) = 解 (a₁,a₂) の個数。K_true は無限（u=1 列
   s = (a₂²+2a₂+3)/2: 3, 9, 19, 33, 51, 73, 99, 129, 163, …）。
   機械検証: m=4..100 で 64/64 PASS（verify_diophantine_identity.js・
   m=4..30 は K2068 出版値と全点一致・m=100 out-of-sample で
   span 87/89/96/99 と mult(99)=2 を予測どおり確認・C(100)=2220）。
2. **K2068 K9 外挿の反証（有限反例）**: span 48 が m=49 で活性化
   （C(49) = 492 ≠ 490）。以降 span 51, 53, 55, 57 (m=52, 54, 56, 58)、
   **span 63 (m=64・144 類)**、73 (m=74)、80 (m=81)、81 (m=82)、
   87, 89, 96, **99 (144 類)** が順次活性化。K9 分解自体は m ≤ 48 で
   厳密に正しい（k=33/35/37 の活性化予測 C(34)=228 等は m=31..40 で
   確認）。「各 k に常に 72 類」「K 有限」も反証。
3. **Diophantine パラメータ化（紙証明）**: canonical 方程式は
   uv = a₂² + 4（u = t−(s−a₂)・v = t+(s−a₂)・t² = (s−a₂)²+a₂²+4）
   と同値で、**a₁ = (a₂−u)/2・s = a₂ + (v−u)/2**
   （1 ≤ u ≤ a₂・u ≡ a₂ (mod 2)・v ≡ u (mod 2)・a₁, a₂ < s/2）。
   K2068 の K の 9 元素は a₂ ≤ 14 の解（機械検証窓 m ≤ 40 では
   次の解 48 > 39 が見えない）。
4. **漸近の修正**: K2068 主張 7 の前提「K 有限なので C = Θ(m)」は
   反証。C(m)/m は単調増加（m=40: 8.2・m=100: 22.2）。
   u=1 列のみで C = Ω(m^{3/2})（紙証明可能）・C = O(m²) は自明。
   **mult 分布（s ≤ 10⁴）**: mult=1: 962 個・2: 552・3: 19・4: 88・
   5: 1。mult ≥ 3 の最小 span は **309（mult=4）**（構成検証で
   288 = 72×4 類を確認・513 も mult=4）。mult は非有界
   （s ≤ 5×10⁴ で最大 mult=12 @ s=32031）。
   **解密度 μρ := (解の総数)/S は安定**: 0.2460 (S=2×10³)・
   0.2480 (10⁴)・0.2478 (5×10⁴) → 収束傾向。
   C(m) = 2Σmult(k)(m−k) ≈ μρ·m² ≈ **0.248·m² ≈ m²/4**
   （comp2 ≈ 8.9m²）。δ₃ への comp2 寄与
   216·comp2/(m³(m−1)³) ≈ **1930/m⁴**（(1,2,2) 型の 27000/m⁴ の
   約 7%・K2068 主張 7 の O(1/m⁴) は結論不変・前提のみ修正）。
   lim μρ の存在と値（1/4 かどうか）は open。

## 証明チェーン（万能閉形式・構造定理 D 依存）

- **段階 1（K2068・紙証明済み）**: 構造定理 D。comp2 三重項は
  (i) 2 つの 220 原子 A,B は行をちょうど 1 つ共有（cr）、(ii) cr 内で
  同一点対、(iii) 弦和が等しい、(iv) 211 原子 C は cr 点対の少なくとも
  1 点を含む。
- **段階 2（正規化・自明）**: 平行移動で全列の min = 0。等弦和 k と
  span s は k = s + 2·min（補題 T0）なので、正規形では 3 点対は
  すべて {x, s−x}（0 ≤ x < s/2・弦和 = s）。
- **段階 3（ファミリー分解・紙証明）**: C の 2 点行 ρ ∈ {cr, r1, r2}
  と min 点対の役割 min-case ∈ {cr, r1, r2}、行割当 6 通りで
  6×3×3 = 54 ファミリー。C の 4 点は (ρ 点対) + (他 2 行から各 1 点)。
  円の中心は x = s/2（ρ 点対 {x, s−x} の垂直二等分線）なので、
  det4zero 条件は y₀ の消去で
  [−q_u + q_ρ + y_u²−y_ρ²](y_v−y_ρ) = [−q_v + q_ρ + y_v²−y_ρ²](y_u−y_ρ)
  （q := x(s−x)・点の x 選択に不変）。行値 {0,1,2} で場合分けすると
  2 类型に帰着:
  - タイプ M（ρ = 中間行 y=1）: **q_u + q_v = 2·q_ρ + 2**
  - タイプ Y（ρ = 端行）: **q_far + q_ρ = 2·q_adj + 2**
    （adj = ρ から距離 1 の行・far = 距離 2 の行）
  退化 min-case（M で min=ρ、Y で min=adj）は q_u + q_v = 2 または
  q_far + q_ρ = 2。q ∈ {0} ∪ [s−1, ∞)（x ≥ 1 なら q ≥ s−1 ≥ 2）なので
  一方の q = 0・他方 = 2 → x(s−x) = 2 → **s = 3 のみ**（s=3, x=1）。
  s=3 は canonical 解 (0,1) で既に K_true に含まれる。
  非退化 min-case は変数の名替えで canonical 方程式
  a₂(s−a₂) = 2a₁(s−a₁) + 2 と同一（例: Y・min=ρ なら
  (a₁,a₂) = (x_adj, x_far)）。よって **すべてのテンプレート span は
  canonical 解を持つ（万能・紙証明）**。逆に canonical 解は補題 1-2
  （等列和 → 220・y₀ 一致 → 211）でテンプレートを構成する。
- **段階 4（クラス計数・紙証明 + s=3 有限検証）**: canonical 解
  1 個あたり、非退化ファミリー实例は順序付き 36 個（6 行割当 ×
  [端 ρ 2 × min 2 + 中間 ρ 1 × min 2]）= A↔B 入れ替え（r1↔r2）で
  順序なし 18 個。各实例で C の x 選択 4 通りすべてが det4zero
  （x 選択不変）→ 18 × 4 = **72 類/解**。a₁ > 0 では 3 点対が
  pairwise 相異なり、三重項から (cr 行, {r1,r2}, ρ, min 役割, x 選択)
  が一意決定するので 72 類は相異なる（紙証明）。s=3（a₁=0・点対重複）
  は有限ケースとして機械検証（72 類 ✓・退化ファミリーの解は既存
  クラスに合流）。機械検証: 構成ベースの数え上げが s ≤ 200 の全
  42 canonical span で 72·mult に厳密一致（42/42 PASS）。
- **段階 5（平行移動計数・自明）**: 正規化類は列 [0, s] を占有 →
  3×m 盤では m−s 個の平行移動配置。
- **結論**: comp2(m) = Σ_{k∈K_true} 72·mult(k)·(m−k)。∎

## 機械検証（独立 3 系）

- 直接カウンター（第三系・全列挙）: m=4..100・64/64 PASS。
  span ≤ 99 の観測集合 = Diophantine 予測（missing 0・extra 0）・
  classes = 72·mult・inst = classes·(m−span) 全点。
- ファミリー完全列挙: 54 ファミリー × s ≤ 1000 で
  span 集合 = canonical 集合（188 個・extra 0・missing 0）。
  36 ファミリーが canonical 全集合を、18 ファミリー（退化）が
  {3} を実現（2 类型分類と一致）。
- クラス構成検証: s ≤ 200 全 42 canonical span で 72·mult
  （42/42 PASS・span 9: 72・span 63: 144・span 3: 72・span 99: 144）。

## エピステミック状態

- 万能閉形式: 証明チェーン完備（構造定理 D は K2068 で紙証明済み・
  段階 2-5 は本 item に記載・s=3 有限ケースは機械検証済み）。
  依存: K1671 規約・K2068 構造定理 D。
- 反証 (2): 有限全列挙による厳密反例。
- 漸近 (4): Ω(m^{3/2}) は u=1 列から証明可能・O(m²) は自明。
  密度の極限・Θ(m²) 与否・mult(k) の分布則（d(a₂²+4) との関係）は
  open。
- 直接カウンターは m=4..30 で K2068 出版値と全点較正一致。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending
  scratch・WIN/LOSS 判定は chain owner 専権・check.py/build.py 未実行
  （repo checkout なし・慣例開示）・パソコン到達不可
  （scheduled task 実行）。

## 次の課題

1. mult(k) の分布則の理論化（divisor 関数 d(a₂²+4) との関係・
   mult ≥ 3 の最小 span は 309 (mult=4) に確定済み・
   lim μρ = 1/4 かどうか）。
2. δ₃ 転反位置（K2068 推定 m ≈ 45-55）への影響の再評価
   （comp2 の m⁻⁴ 係数 ≈ 1930 が mult 込みで確定したので
   comp0/comp1 の全称化と合わせて再計算可能）。
3. comp0/comp1 への波及（f′ = 58m−858 の m > 30 延長で
   新 span 活性化の痕跡があるか）。
4. 4×m・q=8 への一般化（行 4・cr 候補の増加に伴うファミリー
   分解の変化・同様の q-線形化が効くか）。
5. δ₃ m=31..40 の全 run（K2068 次課題 3・長時間・別セッション）。
