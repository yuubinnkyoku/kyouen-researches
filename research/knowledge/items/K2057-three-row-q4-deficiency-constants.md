---
id: K2057
title: "3×m・q=4 欠損率定数プログラム: **lim δ₁·m = 18（無条件・K1671 の未解決問題『≈24-25?』を解決）**・220×220 原子対の完全分類（Case I/II/IIb・t≥3 不可能の定理）・順序付き対数は厳密準多項式（OrdI 周期6 次数4 首項 3/2・OrdII 周期4 次数5 首項 27/40・OrdIIb 周期2 次数4 首項 3/8・m=4..300 全点厳密一致）・**c₂[220×220] = 702/5 = 140.4（厳密有理数）** ⟹ δ₂[220×220] = (702/5)/m² + O(m⁻³)・交差項 O(m⁻³) 無条件 ⟹ δ₂ = (702/5)/m² + O(m⁻³)・δ₃ ≤ (124/3)δ₂ ⟹ **δ = 18/m + O(m⁻²)（両側・無条件）**・厳密表 m=4..32（K1671 の m≤23 を拡張）・δ₃ 厳密値 m=4..18（初）+ 深さ3 Bonferroni 全点検証（κ₄ ~ 5×10⁴ 経験値）・K1671 との独立幾何交叉検証完全一致"
kind: proposition
date: 2026-12-10
experiment: research/experiments/three-row-q4-deficiency-constants-20261210/
topics: [rectangles, generalization, q4, asymptotics, inclusion-exclusion, verification]
aliases: [q4 deficiency constants, lim delta1 m = 18, c2 = 702/5, 220x220 pair classification, IE second order q4]
relations:
- type: extends
  target: K1671
  note: "K1671 の未解決問題を解決: 『lim δ₁·m（≈24-25?）』→ 18（無条件）、『N211 の漸近定数（≈0.11m³?）』→ N211 = T₂₁₁ = Θ(m²)（K2054）なので δ₁·m の 211 寄与は → 0。厳密表を m=23 → m=32 に拡張。独立幾何（弦整列+det4=0 vs 円カタログ）で m=7..23 を二重計算し atoms 全一致・δ₂ maxdiff=0"
- type: depends_on
  target: K2054
  note: "T₂₂ = m³/2 − 3m²/4 + m − ¾[m奇数]（δ₁[220] = 36T₂₂/(m²(m−1)²) の厳密評価）と T₂₁₁ = Θ(m²) 無条件（δ₁[211] = O(m⁻²)・交差項 O(m⁻³) のクラス別計数）の両方を使用"
- type: related
  target: K2051
  note: "T₂₁₁ = O(m²) は K2051 の供給上界経由（K2054 が無条件化）"
- type: related
  target: K2066
  note: "次課題 1（κ₃・δ₃ の m>18 拡張）を K2066 が実行: κ₃ = +∞・δ₃ = Θ(m⁻²) で O 側予想は反証・δ₃ は m=30 まで拡張。(2,2,2) comp 分割の閉形式化は K2068"
artifacts:
- {path: research/experiments/three-row-q4-deficiency-constants-20261210/scripts/verify_q4_deficiency.js, role: verification-script}
- {path: research/experiments/three-row-q4-deficiency-constants-20261210/output/q4_deficiency_constants.json, role: primary-output}
- {path: research/experiments/three-row-q4-deficiency-constants-20261210/output/q4_deficiency_brute.json, role: exact-table}
- {path: research/experiments/three-row-q4-deficiency-constants-20261210/scripts/verify_q4_delta3.js, role: verification-script-d3}
- {path: research/experiments/three-row-q4-deficiency-constants-20261210/output/q4_delta3_exact.json, role: d3-exact-table}
- {path: research/experiments/three-row-q4-deficiency-constants-20261210/scripts/verify_delta3_family.js, role: family-lower-bound-script}
- {path: research/experiments/three-row-q4-deficiency-constants-20261210/output/delta3_family.json, role: family-lower-bound-output}
---

## 主結果

3×m・q=4 行フルモデル（D = C(m,3)³・原子 = 共円 4 点部分集合・
K1671 と同一規約）の包含排除（IE）定数プログラム:

1. **定理 T1（無条件）: lim δ₁·m = 18。**
   厳密恒等式 δ₁[220] = T₂₂·(m−2)²/C(m,3)² = 36T₂₂/(m²(m−1)²) と
   K2054 の T₂₂ 準多項式から δ₁[220] = 18/m + 9/m² + O(m⁻³)
   （Laurent: 偶数 m は c_t = 27t−45 (t≥3)・奇数 m は c_t = 36）。
   δ₁[211] = T₂₁₁·(m−2)·C(m−1,2)²/C(m,3)³ = O(m⁻²)（K2054 無条件）。
   **K1671 の予想 ≈24-25 は誤り**（N211 ≈ 0.11m³ の古い外挿に基づく。
   実際は N211 = Θ(m²) なので 211 寄与は消える）。
2. **定理 T2（分類）**: 異なる 220 原子対で P(A∪B) > 0 ⟺
   Case I（同行対・各行 1 点共有・union (3,3,0)・P = C(m,3)）・
   Case II（1 行共有・1 点共有・(3,2,2)・P = (m−2)²）・
   Case IIb（1 行共有・2 点共有・(2,2,2)・P = (m−2)³）。
   t=0 は行 4 点で構造的 P=0・t≥3 は同一円強制で不可能。
   順序付き対数は厳密準多項式: **OrdI = 周期 6・次数 4・首項 (3/2)m⁴**・
   **OrdII = 周期 4・次数 5・首項 (27/40)m⁵**・
   **OrdIIb = 周期 2・次数 4・首項 (3/8)m⁴**
   （m=4..300 全点で BigInt 厳密一致・m=4..32 でブルートフォース完全一致）。
3. **c₂[220×220] = 702/5 = 140.4（厳密有理数）**:
   組立恒等式 δ₂[220×220] = [OrdI·C + OrdII·(m−2)² + OrdIIb·(m−2)³]/(2C³)
   から c₂ = 18·(3/2) + 108·(27/40) + 108·(3/8) = 702/5。
   収束実証: 161.6(m=10) → 141.8(100) → 140.86(300) ↓ 140.4。
4. **定理 T3（無条件）: 交差項（220×211・211×211）= O(m⁻³)**
   （5 クラス別計数・入力は T₂₁₁ = O(m²) と円∩行 ≤ 2 と P(σ) ≤ ⌈m/2⌉）。
   よって **δ₂ = (702/5)/m² + O(m⁻³)**。経験値 cross·m³ ≈ 4800-5040
   （K_cross の厳密値は未解決・c₂₁₁ 依存）。
5. **定理 T4（無条件・両側）: δ = 18/m + O(m⁻²)。**
   config レベルで δ₃ ≤ (124/3)δ₂（n ≤ C(9,4) = 126）+ Bonferroni。
   K1671 の 13.5/m ≤ δ ≤ 486/m を大幅精密化。
   予想: δ = 18/m + β/m² + O(m⁻³)、β = 9 + 54c₂₁₁ − 702/5 + κ₃
   ≈ 49 + κ₃（c₂₁₁ ≈ 3.34・κ₃ = lim δ₃·m³ > 0 は予想）。
   （ラウンド3: κ₃ = +∞ が K2066 で確定したため β のこの定式化は
   無効化。β は union-level Euler characteristic 和として再定式化が
   必要 → K2066 主結果 3・K2068。）
6. **厳密表 m=4..32**（K1671 の m ≤ 23 を拡張・BigInt 全点）:
   m=32: atoms 18698（220=15648・211=3050）・δ₁ = 0.734588・
   δ₂ = 0.288654。T₂₁₁/m² = 2.94..2.99（m=24..32）は K2054 の
   c₂₁₁ ≈ 3.34 予想と整合的軌道。
7. **δ₃ の厳密値 m=4..18（初の第3次 IE 項・verify_q4_delta3.js）・δ₃ = Ω(m⁻³) 無条件（明示的 (3,3,3) 族・verify_delta3_family.js）**:
   δ₃·m³ = 32956(m=4) → 6413(m=18) 単調減少（m ≤ 8 は素朴全 triple
   列挙と完全一致）。**深さ3 Bonferroni を K1671 の厳密 δ に対して
   m=7..18 全点検証**（S₃ = δ₁−δ₂+δ₃ ≥ δ・resid = δ₄−δ₅+⋯ > 0）。
   resid·m⁴ = 79.8k → 57.9k（δ₄ ≈ κ₄/m⁴・κ₄ ~ 5×10⁴ 経験値）。
   κ₃ は未確定（O(10³-10⁴)・1次 Richardson ~1400-1800 だが不安定）
   （→ K2066 で解決: κ₃ = +∞・極限は非存在）。
   **δ₃ = Ω(m⁻³) は無条件定理**（明示的 (3,3,3) 族: A=rows(0,1)・B=rows(0,2)
   1点共有・C=rows(1,2) 両隣接行で1点共有・族サイズ Θ(m⁶) を
   verify_delta3_family.js が m=4..18 で機械検証・族/m⁶ = 0.198 @m=18
   単調増加。O 側（δ₃ = O(m⁻³)）は予想）。
   組成分割（m=18）: 220×211² 40.1%・220²×211 25.3%・211³ 20.9%・
   220³ 13.6%。IE 級数は m=18 でも項の減衰が遅く（隣接比 ~1.15）、
   κ_k の階差（18, 140.4, ~10³, ~5×10⁴）と整合。

## K1671 との交叉検証

独立幾何（K1671: 円カタログ / 本レーン: 弦整列 + det4=0 直接列挙）で
m=7..23 を二重計算: **atoms 全点一致・δ₂ maxdiff = 0・
δ₁ maxdiff = 1e-10・t 分割 maxdiff = 4.3e-10・Bonferroni 全点 OK**。

## エピステミック状態

- 無条件定理: T1・T2 分類・組立恒等式・T3・δ₃ ≤ (124/3)δ₂・T4
  （紙証明可能・有限部分全機械検証・解析的入力は K2054 のみ）。
- 機械検証済み（全 m 成立は構造的予想）: OrdI/II/IIb 準多項式
  （m=4..300）。c₂ = 702/5 はその首項から従う厳密値。
- 予想: c₂₁₁ ≈ 3.34・K_cross ≈ 4800-4900。β ≈ 49 + κ₃ と
  δ₃ = Θ(m⁻³) は K2066 で反証（δ₃ = Θ(m⁻²)・κ₃ = +∞）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は
  chain owner 専限・check.py/build.py 未実行（repo checkout なし・
  慣例開示）・パソコン到達不可（scheduled task 実行）。
- K2057 は仮番号（main 反映時に空きを確認して付番）。

## 次の課題

1. （完了・K2066/K2068）κ₃ = lim δ₃·m³ = +∞・δ₃ = Θ(m⁻²)（O 側予想は反証）・δ₃ は m=30 まで拡張・(2,2,2) comp 分割は K2068 で閉形式化。
2. K_cross と c₂₁₁ の厳密関係（等分布仮定の積分還元）。
3. OrdI（周期 6）・OrdII（周期 4）準多項式の紙証明・a_I = 3/2 の
   直接漸近評価。
4. δ の第 2 項 β の数値的推定（κ₃・κ₄ の確定が先行要件）。
