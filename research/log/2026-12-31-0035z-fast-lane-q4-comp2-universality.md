# 2026-12-31 0035z fast lane: q4 comp2 universal closed form (K8267 update)

同セッション続き（前段: K2068 K9 外挿の反証と Diophantine
ファミリー同定・別 log）。K2068 次課題 1（テンプレート分解の全称化）を
証明チェーンまで完了し、K8267 を computed → proved に更新した。

## やったこと

1. **54 役割ファミリー分解**: 構造定理 D（K2068 紙証明済み）から、
   comp2 三重項は (行割当 6) × (C の 2 点行 ρ 3) × (min 点対の役割 3)
   = 54 ファミリーに分類。C の det4zero 条件が点の x 選択に不変で
   q = x(s−x) のみに依存することを発見し、y₀ 消去で条件が
   行値 {0,1,2} のみで決まる 2 类型に帰着することを紙証明:
   - タイプ M（ρ = 中間行）: q_u + q_v = 2·q_ρ + 2
   - タイプ Y（ρ = 端行）: q_far + q_ρ = 2·q_adj + 2
2. **退化ケースの決定**: 退化 min-case（M で min=ρ・Y で min=adj）は
   q_u + q_v = 2 系 → q ∈ {0} ∪ [s−1, ∞) から s = 3 のみ
   （紙証明）。非退化 min-case は変数の名替えで canonical 方程式
   a₂(s−a₂) − 2a₁(s−a₁) = 2 と同一（紙証明）。
   → **テンプレート span 集合 = canonical Diophantine 解集合
   （万能）**。
3. **機械検証**: (a) 54 ファミリー完全列挙 s ≤ 1000 で span 集合が
   canonical と完全一致（188 個・extra 0・missing 0）。36 ファミリーが
   canonical 全集合・18 が {3} のみ（2 类型分類と一致）。
   (b) クラス構成検証: canonical span ≤ 200 全 42 個で
   72·mult 類に厳密一致（42/42 PASS・span 63/99 は 144）。
4. **72 類の導出**: canonical 解 1 個あたり非退化ファミリー实例
   18 個（順序なし）× C の x 選択 4 = 72（紙証明・a₁ > 0 では
   3 点対 pairwise 異なり一意決定・s=3 は有限機械検証）。
   直接カウンターの 72·mult（m ≤ 100）と独立に一致。
5. **万能閉形式の確定**: comp2(m) = 72·Σ mult(k)·(m−k)（∀m ≥ 4）。
   証明チェーン: 構造定理 D → 正規化 → 2 类型帰着 → canonical
   Diophantine → 72·mult 計数 → 平行移動計数。
   K8267 を status: proved に更新（依存: K1671 規約・K2068 構造定理 D）。

## デバッグの教訓

- ファミリー列挙の初回実装は 2 つのバグで「ほぼ全 span が解を持つ」
  という誤結果を出した: (a) 係数の符号取りミス（A・B・C が正しい
  条件の符号反転で K だけ正しい・方程式が K = −K になっていた）、
  (b) Map の key/value 取り違え（key は q・value は x を x0/q0 と
  逆にデストラクト）。**代数的導出と機械列挙の交叉検証が両方とも
  必要だった**（導出だけでも列挙だけでも気づけない）。
- 直接 det4zero での個別検証（debug_s5.js）がバグ発見の決め手。
  「条件式を満たすはずの config が実際には det4zero でない」ことで
  係数バグが特定できた。

## 反証・証明・未解決の区別

- 証明済み（紙）: 2 类型帰着・退化ケース s=3 のみ・非退化 =
  canonical 方程式・72 = 18×4（a₁ > 0）・(m−s) 平行移動計数。
- 有限機械検証（= 完全な証明）: s=3 のクラス数 72・s ≤ 200 の
  72·mult（42/42）。
- 機械検証（範囲付き）: 直接カウンター m=4..100・ファミリー列挙
  s ≤ 1000（これらは証明の確認で、証明自体は紙）。
- open: mult(k) 分布則・密度の極限・C = Θ(m²) 与否・
  comp0/comp1 への波及・4×m q=8 一般化。

## 次回への引き継ぎ

- mult ≥ 3 の最小 span 探索（d(a₂²+4) ベースの予測）。
- comp2 の m⁻⁴ 係数の確定値（Σmult を込めた定数）で δ₃ 転反
  位置（K2068 推定 m ≈ 45-55）を再評価。
- f′ = 58m−858 の m > 30 延長での新 span の痕跡確認。
- 4×m・q=8 への一般化（q-線形化の適用可能性）。

No verdicts consumed; 11x11 UNKNOWN unchanged; all rows
adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's prerogative.
