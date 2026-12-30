# 2026-12-30 0710z fast lane — caps-beta addendum: 完全 stdlib 第2検証レーン + §7 eps チェーン確定

## セッション成果

定理BETA (K8128、前回コミット c5f49307) への addendum。重複確認済み
(最新 main の README/K8128 を取得して差分ベースに使用。main の K8128 は
ローカル版と異なる版だったため main 版に追記)。

1. **beta_stdlane.py (完全 stdlib 第2検証レーン、32/32 PASS、4 秒)**:
   sympy・mpmath 不使用。純 Python 整数多項式算術 (インデックス=次数の
   int リスト: add/sub/mul/pow/eval/taylor shift) + Fraction のみで
   beta_derive.py の全構成 (RF、Φ_hi/Φ_lo、L̄/L̲、R⁺/R⁻、全ゲート多項式)
   をスクラッチ再実装。
   - S1: β'(e) = −3 − 1/(2(e−1)²) を商微分法則の厳密多項式恒等式として確認
     (2(e−1)²(N'D−ND') + 6(e−1)²D² + D² ≡ 0)。
   - S2: 全 29 ゲート多項式を y-expansion base=28 で再検証 (29/29)。
     factor>0 は 20 候補から重複 2 個 (M2Um≡A0I、S0I≡U1I) を除き 18 個
     (主レーンのゲート数 29 = 2+18+9 と整合)。
   - S3: 12 定数を定義から再計算し constants_beta.json と厳密一致。
   - S4: KE = 120(2+A_HI)(567/566)⁶(28/81)⁵ = …(28/27)⁵/3⁵ (Fraction 恒等)。
   - S5: 主レーンと同一 975 整数点の厳密 Fraction スキャンが全桁一致:
     sup d·δ = 0.6949266056、sup d·R⁺ = 1.8420424548、
     sup(−d·R⁻) = 3.9063383500 (すべて @ d=28)。
   - S6: d₀(ε) 表 7 点再計算一致。
2. **レーン開発中に2つのバグを検出・修正 (README §11 の 12, 13 に記録)**:
   - taylor シフトの内側ループが 1 つズレ: 誤シフトでも G3/G4/G8d の
     y 係数がたまたま非負になり**偽 PASS** していた (deg-1 strict ゲート
     d−1 の失敗で発覚)。既知例 3 assert のセルフテストを追加。
   - log1p_hi の符号 (6M1U²−3M1U·W+2W² を +3M1U·W−2W² と実装):
     誤版は真上界より大きいので緩い上界のまま全ゲート PASS したが、
     S5 の主レーンとの全桁比較 (1.84630245 vs 1.84204245) で検出。
     教訓: y ゲート単独より「独立実装との数値全桁一致」が強い。
3. **README §7 の eps チェーンを暫定記述 (「…」付き) から正確な5段階に確定**:
   t−1 ≥ 3d (G8a/b) → C(n,t−1) ≥ C(n,5) (二項係数は k ≤ n/2 で広義単調増加、
   n ≥ 2(t−1)) → C(n,5) ≥ (n−4)⁵/120 → n−4 ≥ (566/567)(81/28)d² (G8c、
   d−1 ≥ (27/28)d) → 分子 2d+t−3 ≤ (2+A_HI)(567/566)d (G8d; 下側は
   B_LO < 0 で自明) ⟹ eps ≤ 120(2+A_HI)(567/566)⁶(28/81)⁵/d⁹ = KE/d⁹
   (KE 定義式と同一)。v1 の暫定記述にあった「(n−4)/(n−4−k) ≤ 567/566」
   など未使用の補題は削除。

## 反映ファイル (単一コミット)

- research/experiments/caps-beta-20261230/scripts/beta_stdlane.py (新規)
- research/experiments/caps-beta-20261230/output/beta_stdlane.json (新規)
- research/experiments/caps-beta-20261230/README.md (§7 確定、§10.2・§11 12-13・§12 追記、§13 開示更新)
- research/experiments/caps-beta-20261230/MANIFEST.sha256 (再生成)
- research/knowledge/items/K8128-caps-beta.md (evidence/artifacts/scope に第2レーン追記)
- research/log/2026-12-30-0710z-fast-lane-beta-stdlane.md (本ファイル)

## 次課題 (K8128/README §9 から変更なし)

1. 対角 K-エスカレーションで切片極限 lim(t_d−2(e−1)d) = β を証明
   (パラメータ化ゲートの大型リファクタが必要。C(n) の n 一様有界性が鍵)。
2. ceil 型閉形式 t_d = ⌈2(e−1)d+β⌉ の全称証明 (Diophantine 的困難)。
3. 3×m・q=5/q=4、r人対戦版への一般化。

## 標準開示

- 11×11 空盤は UNKNOWN 不変。check.py / build.py 未実行 (PC 到達不可)。
- K8128 は仮番号 (AGENTS.md 再採番規則)。
- beta_stdlane.py は Sturm フォールバックを持たない (base>28 PASS は
  「区間未補完」と明示的に報告する設計。本実行は全ゲート base=28 直行)。
