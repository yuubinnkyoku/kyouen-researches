---
id: K2218
title: "3×m・q=6 hist[U] ギャップ相関 c'_h の定量閉形式（特異級数）: 𝔖(h) = c'_h/mean² = λ₂^{(8)}(h)·∏_{odd p} λ_p(h) — ①新規紙補題「U ≡ 4 (mod 8) → hist = 0」（o = (U²+8)/8 ≡ 3 (8) が p≡3(8) 奇指数を強制・適格類 U ≡ 0,1,3,5,7 (8)・K2216 篩の mod 8 精緻化）②λ₂^{(8)}(h) は mod 8 剰余類の閉形式 {奇: 16/25, 2,6(8): 32/25, 4(8): 32/25, 0(8): 8/5}で旧 mod 4 版との比が測定偏差 D = {0.717,1.436,0.957,1.198} と正確に一致（解決の決め手）③λ_p(h) は CRT・Hensel 枝機械で厳密（p^e‖h は自動相関・p∤h は 4 符号枝対の整合性・例外素数 p | h²+32 で λ>1・それ以外 λ_p(0) = 1−4/p²+O(p⁻³)）④共通素因数の完全特徴付け p | gcd(U²+8,(U+h)²+8) ⟺ p|h or p|h²+32 ⑤測定: hist を K2216 閉形式から U ≤ 10⁷ 構築し Spred/S は median 1.0006・rms 0.0033（10⁶→10⁷ で半減・全 h ≤ 64 で 1% 以内）・K2213 出版アンカー c'_6 = 0.10164・c'_12 = 0.10760 再現 ⑥副次: 条件付き平均 E[C·𝟙|適格] は naive Euler 積の正確に 2 倍（対角項・0.7934 vs 0.3968）⑦積の組み立ては Euler ヒューリスティック（q5 側 Estermann 1932 が定理化している部分に対応・定理化は次課題）⑧後続0110z解決: Ar活動相関の系統偏差（未解決観測）は2因子分解 Arpred/Ar = (λ2act/Φ(h))/(κ₃(h)·κ_rest) で機構解決（2進クラス0密度+3.5%サイズ効果集約Φ(h)・p=3サイズ効果κ₃(h)・rms 0.19% @10⁷・パリティ対交叉相Πは±0.24%で主因ではない・κ_rest実測r化(p=11,19)は予測感度ゼロの否定結果・残差~0.1%の起源はペアレベル(mod8クラス対×mod3ペア)交互作用と特定: 単一レベル交互作用なし(χ²/df=0.21)・ペアレベルχ²/df=1.87(~10σ)・√公式はr_p(w)を系統的過小評価(p=11 r(4) −2.4%)だがκ_pは部分打ち消しで鈍感）"
kind: proposition
status: verified-experiment
date: 2026-12-12
experiment: research/experiments/three-row-q6-gap-singular-series-1735z-20261212/
topics: [rectangles, number-theory, asymptotics, verification, q6, singular-series, correlations, integer-theory]
aliases: [q6 gap singular series, c'_h closed form, lambda2 mod 8, U ≡ 4 mod 8 lemma, common prime factor characterization, conditional mean diagonal factor 2, 供給相関の特異級数, Ar activity correlation systematic bias mechanism, 2-factor decomposition Phi(h) kappa3(h), size effect profile r_p(w), 活動相関の系統偏差]
relations:
- type: extends
  target: K2213
  note: "次課題③「c'_h 自身の定量閉形式（A(h) の mod 9 × mod 4 × 高次篩積）は残課題」に回答。正規化相関 𝔖(h) = c'_h/mean² が λ₂^{(8)}(h)·∏λ_p(h) で再現される（rms 0.0033 @ 10⁷・出版アンカー c'_6/c'_12 再現）。h ≡ 0 (mod 6) の高さの素因数は h の 2 部と 3 部の λ に分解される。"
- type: extends
  target: K2216
  note: "篩の mod 8 精緻化: v₂(m) ∈ {0,3} に加え U ≡ 4 (mod 8)（o ≡ 3 (8)）が p≡3(8) 奇指数を強制して不活性であることを補題として追加。適格類は U ≡ 0,1,3,5,7 (mod 8)（P = 5/8）。K2216 の hist 閉形式を素数側マーキングで U ≤ 10⁷ に拡張構築し、K2070 分布表・窓列挙・mod 9・パリティの全検証を再通過。"
- type: related
  target: K2217
  note: "q5 側の相関和 c_h = κ(v₂(h))σ₋₁^odd(h)（Estermann 1932 の再発見）に対する q6 側の対応物。λ₂^{(8)} が κ(v₂(h)) に、∏λ_p が σ₋₁^odd(h) に対応。q5 では Euler 積の組み立てが定理化済み（Estermann）なのに対し、q6 ではヒューリスティックのまま（次課題）。"
- type: related
  target: K2049
  note: "K2049/K2213 が測定のみだった q6 ギャップ相関 c'_h の定量理論。h ≡ 0 (mod 6) で 1.7 倍高い構造は λ₂^{(8)}(6) = 1.28・λ₃(6)（3 | h の自動相関）・λ₂^{(8)}(12) 等の積で説明。"
- type: related
  target: K2073
  note: "mean = c*/2 ≈ 0.24797（K2073 の密度定数 5·asinh(1)/(4√2π) と一致・10⁷ 実測 0.24795）。"
artifacts:
- path: research/experiments/three-row-q6-gap-singular-series-1735z-20261212/README.md
  role: proof
  note: 補題の証明・λ₂^{(8)} の導出と旧版との比の照合・λ_p 局所機械・主結果表・検証スタック V1-V7・エピステミック状態
- path: research/experiments/three-row-q6-gap-singular-series-1735z-20261212/scripts/q6_gap.js
  role: code
  note: hist を K2216 閉形式から構築（素数側マーキング O(X log log X)）し c'_h・𝔖(h)・λ_p・λ₂^{(8)}・予測比を全 h ≤ H で計算・V1-V7 検証内蔵
- path: research/experiments/three-row-q6-gap-singular-series-1735z-20261212/scripts/q6_diag.js
  role: code
  note: 条件付き診断（mod 4 クラス別 μ・ρ・c'_h 分解）・U ≡ 4 (8) 補題の発見経路
- path: research/experiments/three-row-q6-gap-singular-series-1735z-20261212/output/q6_gap_1e6.json
  role: data
  note: X=10⁶（h ≤ 64・median ratio 1.0009・rms 0.0075・K2213 アンカー再現）
- path: research/experiments/three-row-q6-gap-singular-series-1735z-20261212/output/q6_gap_1e7.json
  role: data
  note: X=10⁷ 主データ（h ≤ 64・median ratio 1.0006・rms 0.0033・V7 mod 8 プロファイル [246561,237992,0,238088,0,238123,0,238291]）
- path: research/experiments/three-row-q6-gap-singular-series-1735z-20261212/output/q6_gap_5e7.json
  role: data
  note: X=5×10⁷ 延長（median ratio 1.0005・rms 0.0017・R = 2.0000・V7 mod 8 プロファイル [1169233,1133106,0,1133749,0,1132930,0,1133667]）
- path: research/experiments/three-row-q6-gap-singular-series-1735z-20261212/output/q6_gap_1e4.json
  role: data
  note: X=10⁴（factor-2 トレンド最小端点・R = 1.9980）
- path: research/experiments/three-row-q6-gap-singular-series-1735z-20261212/output/q6_gap_1e5.json
  role: data
  note: X=10⁵（R = 1.9995）
- path: research/experiments/three-row-q6-gap-singular-series-1735z-20261212/output/q6_diag_1e6.json
  role: data
  note: 条件付き診断出力（μ_o = 0.39655・μ_e = 0.19842 = μ_o/2・ρ_e/ρ_o ≈ 0.52）
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/README.md
  role: proof
  note: Ar 系統偏差の2因子分解の導出・κ₃ の3体制（類構造は無条件の定理）・r プロファイル実測・主結果表（RMS 0.196% @10⁷・0.131% @5×10⁷）・S 不偏の補償機構
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/scripts/ar_v3.js
  role: code
  note: 主検証（r₃ 実測・κ₃ = p=3 厳密同時分布×r・κ_rest・2因子予測の全 h 照合・(v,v2) クラス表）
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/scripts/ar_parity.js
  role: code
  note: Π(h) 厳密計算と generic φ_p = (p−7)/(p+1) の総当たり検証（パリティ対交叉相は主因でないことを確定）
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/scripts/ar_diag.js
  role: code
  note: mod 8/16 クラス分解診断（Φ の発見・クラス対均一性の実証・クラス0密度超過のサイズ効果特定）
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/output/v3_1e7.json
  role: data
  note: X=10⁷ 主データ（h ≤ 32・予測誤差 RMS 0.196%・r₃ プロファイル・(v,v2) クラス表・muC 減少）
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/output/v3_1e6.json
  role: data
  note: X=10⁶ 再検証（RMS 0.512%・r プロファイルの 1/log X 減衰の追跡）
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/output/v3_1e7_h64.json
  role: data
  note: h ≤ 64 拡張検証（アウトオブサンプル・RMS 0.24%・j=3 と新規特殊素数を含む）
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/output/v3_5e7.json
  role: data
  note: X=5×10⁷ 大規模検証（RMS 0.131%・max 0.32%・r プロファイルの 1/log X 減衰を 3 点で追跡・10⁷ r(10)=1.3290 は統計ノイズと確定し 5×10⁷ では公式 1.2037 に復帰）
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/scripts/ar_v4.js
  role: code
  note: κ_rest 実測 r プロファイル化（v_p 配列を p=3,11,19 で構築・r ポリシー3変種 full/sf/v3 を同時記録）。結果: 予測感度ゼロ（RMS 不変）・√公式は r₁₁(4) を −2.4% 過小評価
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/scripts/ar_xcheck.js
  role: code
  note: クラス対 (mod 8) × v₃ペア交叉表診断（単一 (a,w) 表・ペア (a,b,w,w') 表・交互作用検定用生データ）
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/output/v4_1e7_h64.json
  role: data
  note: 実測 r 3変種の予測比較（h ≤ 64・RMS 不変の否定結果・r₁₁/r₁₉ プロファイル初測定・muC 減衰の p=11,19 での再現）
- path: research/experiments/q6-ar-bias-mechanism-0110z-20261213/output/xcheck_1e7.json
  role: data
  note: 交叉表（単一交互作用 χ²/df=0.21・ペア χ²/df=1.87 ≈ 10σ・浅いセルへの集中・符号対称）
scope: >-
  U ≡ 4 (mod 8) 補題は無条件の数学的定理（mod 8 算術のみ・機械検証は補強）。
  λ_p の局所因子は CRT/Hensel 枝機械として厳密（V5 総当たり検証）。
  λ₂^{(8)} は mod 8 総当たりで厳密。積への組み立て（無限素数の独立性）は
  Euler ヒューリスティックであり未証明（q5 側では Estermann 1932 が定理化・
  q6 版の定理化は次課題）。ratio → 1 の収束（rms 0.0075 → 0.0033 → 0.0017）と
  条件付き平均の 2 倍（mod 8 パリティ制約・パリティ補題は無条件の定理・
  2 倍への数値化は Euler 独立ヒューリスティック・比は X = 10⁴〜5×10⁷ で
  2.00 ± 0.1%）は
  基づく経験的主張。Ar 系統偏差の2因子分解（後続0110z）は有限 X の機構特定（p=3 評価対の類の不活性構造は無条件の定理・r_p プロファイルと2因子の積み立ては有限測定と Euler 型ヒューリスティック）。11×11 空盤の game-theoretic 値は UNKNOWN のまま。
  verdicts 不消費・check.py/build.py 未実行（repo checkout なし・慣例開示）。
---

## 何をやったか

K2213 次課題③の残課題「c'_h 自身の定量閉形式」に回答した。
hist[U] を K2216 の閉形式 (C(U)−δ_U)/2 から直接構築し（素数側マーキング・
O(X log log X)・U ≤ 10⁷）、ギャップ相関

  c'_h = (1/N) Σ_U hist[U]·hist[U+h],  𝔖(h) := c'_h/mean²

を測定、特異級数モデル 𝔖(h) = λ₂^{(8)}(h)·∏_{odd p} λ_p(h) と照合した。

## 主結果

1. **新規補題（紙証明可能）**: U ≡ 4 (mod 8) → hist[U] = 0。
   o = (U²+8)/8 = 2k²+1（k 奇）≡ 3 (mod 8) が p ≡ 3 (mod 8) の奇指数を
   強制（p ≡ 5,7 (8) は不出現・p ≡ 3 (8) の偶数乗 ≡ 1 (8)）。
   K2216 篩の mod 8 精緻化。適格類 U ≡ 0,1,3,5,7 (mod 8)（P = 5/8）。
   V7: 10⁷ 全数でアクティブ U のクラス 2,4,6 は正確に 0。
2. **λ₂^{(8)}(h)**（2 進局所因子・mod 8 閉形式）:
   h 奇 → 16/25・h ≡ 2,6 (8) → 32/25・h ≡ 4 (8) → 32/25・h ≡ 0 (8) → 8/5。
   旧 mod 4 版 λ₂ との比 {0.72, 1.44, 0.96, 1.20} が、mod 8 修正前に
   測定されていた全系統の偏差 D = {0.717, 1.436, 0.957, 1.198} と一致。
   条件付き診断 μ_e/μ_o = 0.5003（U ≡ 4 (8) が非活動で U ≡ 0 (4) クラスの
   条件付き平均が半減）がこの補題の発見経路。
3. **λ_p(h)**（奇素数・厳密局所因子・CRT/Hensel 枝機械）:
   p^e ‖ h なら v' = v（v < e）+ 枝上の剰余類交わり。p ∤ h なら 4 符号枝対の
   整合性判定。例外素数 p | h²+32 で λ_p > 1（両方程式の根の衝突）、
   それ以外 λ_p(0) = 1 − 4/p² + O(p⁻³)。V5 で小素数総当たり検証（全一致）。
4. **共通素因数の完全特徴付け**:
   p | gcd(U²+8, (U+h)²+8) ⟺ p | h（自動）または p | h²+32。
5. **測定**: Spred/S は median 1.0005・worst 0.9950・rms 0.0017（X = 5×10⁷・
   h ≤ 64・rms は 0.0075 (10⁶) → 0.0033 (10⁷) → 0.0017 (5×10⁷) と 1/√X 収束）。
   K2213 出版アンカー再現（c'_6 = 0.10164・c'_12 = 0.10760 @ 10⁶）。
   mean = 0.24795 ≈ c*/2。
6. **副次発見（機構特定・後半セッション）**: 条件付き平均 E[C·𝟙 | U 適格] は
   naive Euler 積の正確に 2 倍（0.7934 vs 0.3968・比は X = 10⁴ から
   5×10⁷ まで一貫して 2.00 ± 0.1%: 1.9980 → 1.9995 → 1.9990 → 1.9996 → 2.0000）。
   **機構 = mod 8 パリティ制約**: U 適格では p ≡ 3 (8) の奇指数の個数が
   常に偶数（m ≡ 3^{#奇} (8) ≡ 1・全 U で厳密な定理）。独立モデルでは
   E[(−1)^{#奇}] = ∏(1−2q_p)（q_p = 2/(p+1)）で、p = 3 の q₃ = 1/2 により
   積は厳密に 0 ⟹ P(偶数) = 1/2 ⟹ all-even（篩通過）の条件付き確率は
   正確に 2 倍。U ≡ 4 (8) 補題（奇数パリティ強制で不活性）の裏面。
   𝔖(h) では分子（2²）と分母（mean²）で打ち消される（ratio ≈ 1 で確認）。
7. **後続解決（2026-12-13 0110z・別キット q6-ar-bias-mechanism-0110z-20261213）**:
   Ar（活動相関・C 重みなし）の系統偏差 Arpred/Ar（h 奇 ≈ 0.96・h ≡ 0 (mod 6)
   ≈ 1.04・X = 10⁴〜5×10⁷ で非収束・1735z ログ末尾の未解決観測）を機構特定・
   定量検証した。**2因子分解: Arpred/Ar = (λ2act/Φ(h)) / (κ₃(h)·κ_rest(h))**
   （自由パラメータなし・r プロファイルは各 X で実測）。
   - Φ(h): 適格 mod 8 クラス密度の真の集約。U ≡ 0 (8) クラスは o = m/8 ≤ X²/8 の
     サイズ効果で +3.54% 活動密度超過（√(log X²/log(X²/8)) = 1.0339 と一致）。
     h mod 8 によりクラス0を含む適格クラス対の過不足が変わり ±2% の h 構造。
     クラス対ごとの rel は全適格対で均一（2進クラス対構造は clean）。
   - κ₃(h): p = 3 サイズ効果。(v₃(U²+8), v₃((U+h)²+8)) の h 依存同時構造 ×
     実測 r₃(w) ≈ √(log X²/log(X²/3^w))（r(2) = 1.0384・r(4) = 1.0784 @10⁷）。
     auto・v₃(h)=1: 活動質量が (0,0) のみ（(≥1,≥1) 類は (2⁺,1),(1,1),(1,2⁺)
     で全不活性・mod 9 展開で厳密）→ κ₃ ≈ 0.972。auto・v₃(h)≥2: (2,2) 型出現
     → 0.994。collision・v₃(h²+32)=1: 衝突類全不活性・活動は (0,w)/(w,0) →
     1.014。collision・j≥2: 衝突類上に (2,2) 型 → 1.026。
   - κ_rest ≈ 1.000±0.002（generic/special p > 3 のサイズ効果）。
     パリティ対交叉相 Π(h) は max 0.0024 で第3位（generic φ_p(1,1) = (p−7)/(p+1)
     を紙証明・p = 11..131 で総当たり検証・P(v≥1∧v2≥1)=0 ⟺ p ∤ h(h²+32)）。
   - 検証: h ≤ 32 全 h で予測誤差 RMS 0.196%（X = 10⁷）・0.512%（10⁶）・
     0.131%（5×10⁷・max 0.32%・3 点で単調改善）。r₃ プロファイルは 1/log X
     減衰を正確に追跡（r(2): 1.0442 → 1.0384 → 1.0336・r(4): 1.0943 →
     1.0784 → 1.0699・10⁷ の r(10) = 1.3290 はノイズで 5×10⁷ では公式に復帰）。
     ナイーブ系統偏差自体も 1/log X で減衰（h = 6: 1.0406 → 1.0358・10⁷→5×10⁷）。
     h ≤ 64 拡張（モデル不変・アウトオブサンプル）も RMS 0.24% で通過
     （j = 3 の h = 47, 61・新規特殊素数 83, 139, 467, 571, 811, 947, 1171）。
     ナイーブの系統偏差 RMS 2.86% から。h = 3 で (0,0) 以外の act = 0・h = 1 で
     (1,1),(2,1),(1,2) の act = 0 を 10⁷ 全数で機械検証。
   - S 不偏の説明: サイズ効果で増強された活動は C が小さい（muC(w) = E[C|act,v₃=w]
     は 2.0974 → 1.7936 と w=0→8 で単調減少）→ C 加重相関では活動率のクラス偏差
     ±6% が ±1.3% に圧縮・質量加重で打ち消し（正味 ~0.2%）。活動相関はこの
     補償を受けないため系統偏差が残る。サイズ効果は 1/log X でしか減衰しないため
     実用 X で安定な非収束偏差として観測されていた。
   - 追試（同日継続セッション）: κ_rest の実測 r 化（p = 11, 19）は予測感度ゼロ
     （ar_v4.js・RMS 不変の否定結果・√公式は r を過小評価するが κ_p は部分
     打ち消しで鈍感）。残差 ~0.1% の起源はペアレベル (mod 8 クラス対) ×
     (mod 3 ペア) 交互作用と特定（ar_xcheck.js・単一レベルは完全 χ²/df = 0.21・
     ペア χ²/df = 1.87 ≈ 10σ・浅いセルに集中・符号対称・Π は無相関）。

## エピステミック状態

補題・局所因子は厳密。積の組み立ては Euler ヒューリスティック（未証明・
q5 側の Estermann 1932 が定理化している部分に対応・定理化は次課題）。
収束の確認は X ≤ 5×10⁷ の有限測定。11×11 は UNKNOWN・verdicts 不消費。

## 次課題

1. 𝔖(h) の Euler 積の定理化（q6 版 Estermann/Hooley）。
2. ~~条件付き平均の対角 2 倍の厳密化（divisor-switch 対角）~~ **機構特定（後半セッション）**:
   mod 8 パリティ制約（#奇指数偶数・p = 3 の q₃ = 1/2 で独立モデルの補正因子は
   厳密に 2・10⁴〜5×10⁷ で比 2.00 ± 0.1%）。残るのは独立ヒューリスティックの
   定理化（次課題1と同一）。
3. 10⁸ 延長（hist 構築は線形に延長可能）。
4. K2212（q5 成分間打ち消し）と K2213（q6 d 間負相関）の機構比較。
5. **Ar 系統偏差（1735z ログ末尾の未解決観測）は解決済み**（上記7・キット
   q6-ar-bias-mechanism-0110z-20261213）。残る厳密化: サイズ効果プロファイル
   r_p(w) = √(log X²/log(X²/p^w)) の理論的誤差評価（all-even 密度の c/√log Z 則
   の二次項。実測では √ 公式は p = 11, 19 で系統的過小評価: r₁₁(2) −0.48%・
   r₁₁(4) −2.4%・r₁₉(2) −0.43% @10⁷ で誤差は p・w とともに増大）。
   ~~κ_rest の実測プロファイル化~~ **実施済み・否定結果**（ar_v4.js: 予測感度
   ゼロ・RMS 不変。κ_p は r の部分打ち消しで鈍感・公式 r で十分）。
   残差 ~0.1% の起源はペアレベル (mod 8 クラス対) × (mod 3 ペア) 交互作用と
   特定（ar_xcheck.js: 単一は完全 χ²/df = 0.21・ペア χ²/df = 1.87 ≈ 10σ・
   浅いセルに集中・符号対称）。次は Ω_h(w,w') の (a,b) 依存の第3因子の
   モデル化（候補機構: cofactor 剰余類構造の (v₂,v₃) 依存）。