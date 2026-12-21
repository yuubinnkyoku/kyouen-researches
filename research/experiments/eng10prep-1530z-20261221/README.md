# eng10prep kit — 十次展開エンジン engine10.py（ORD=11・x⁰..x¹⁰）の回帰・sign guard・数値検証

K2786 次課題1（K₉ の明示定数化）の準備キット。K2786 corrigendum
（engine9 sin d⁹ 符号バグ修正・c ドリフト CLOSED）直後の 1530z
セッションで作成。十次展開の土台となる engine10.py とその検証器
eng10check.py を含む。交差方程式の j⁻¹⁰ 係数比較・R₉ 閉形式・L₉ 認証
（hhitenth.py・stiff9.py）は次のキットで扱う。

## 主結果（本 kit の段階）

- **engine10.py**: engine9.py の ORD=11 化。x¹⁰ 係数 V_hi(b)/V_lo(b)
  （10 次多項式・T の j⁻¹⁰ 項）が新係数。**十次で新規に必要な級数
  内容は cos の −d¹⁰/3628800（`sin_cos_of_small`）と cosw の
  −w¹⁰/3628800（両 builder）のみ**。sin は d⁹ まで不変
  （d¹¹ = O(x¹¹) は x¹⁰ に届かない・十一次で −1/39916800）。
- **回帰 (mode A)**: x⁰..x⁹ の全係数が engine9（修正版）と
  辞書単位完全一致・poly_deg_B は G..V = 1..10・G/H は K2778/K2761
  出版閉形式 GHI/HHI/GH_lo と 1e-72 台で一致。
- **sign guard (mode B)**: 純線形 delta t·x で sin x⁹ 係数 =
  +t⁹/362880（K2786 corrigendum の恒久ガードの十次版への継承）・
  cos x¹⁰ 係数 = −t¹⁰/3628800（新項）・sin の x¹⁰ 純 t チャネルは
  空（d¹¹ 不要の直接的機械確認）。
- **数値検証 (mode C・COMPUTED)**: V_hi/V_lo 多項式 vs census 数値
  Richardson（j=1e5,1e6 の 2 点外挿・両側 c±2 の 10 点）が全点で
  |d| ≤ 1.4e-8（打ち切り ~X/(j₁j₂) ≈ 1e-10 + census π チャネルと
  整合）。代表値:
  V_hi(χ0) = −0.7360156961112723252300670897637・
  V_lo(c₀) = −9.9915117967707354243384170570163。
  これで V_hi/V_lo の多項式構造が x¹⁰ まで機械検証された
  （e9 閉形式化・R₉ 組立の入力として使用可能）。

## エピステミック表

| 主張 | 状態 |
|---|---|
| engine10 の x⁰..x⁹ = engine9（修正版） | COMPUTED（辞書単位完全一致・決定的） |
| V_hi/V_lo 多項式の x¹⁰ 係数としての正しさ | COMPUTED（数値 Richardson 10 点・census 精度で |d| ≤ 1.4e-8） |
| sin d¹¹ は十次で不要 | COMPUTED（純線形チャネル空の機械確認・O(x¹¹) の次数論） |
| e9_hi/e9_lo 閉形式・R₉・L₉・K₉ | 未着手（次のキット） |

## ファイル一覧

| ファイル | 役割 |
|---|---|
| engine10.py | 純 Python 記号級数エンジン十次版（ORD=11・sin d⁹ まで不変 + cos −d¹⁰/3628800・cosw −w¹⁰/3628800） |
| eng10check.py | 検証器（mode A 回帰・mode B sign guard・mode C 数値 Richardson・決定的） |
| engine9.py | 依存（K2786 kit と byte 同一・修正版・sha256 は MANIFEST 参照） |
| hhisixth.py | 依存（K2782 kit と byte 同一・census/peval 機構） |
| engine6.py | 依存（hhisixth の依存・K2782 kit と byte 同一） |
| outputs/ | eng10check 出力 run1/run2（byte 一致・決定性） |

## 技術 lesson

1. **次数上げで「どの級数項が新規か」は O(x^k) の次数論で決まる**:
   delta = O(x) のもと d^k = O(x^k) なので、x¹⁰ に届く新項は
   cos の d¹⁰ のみ（sin の d¹¹ は O(x¹¹) で不要）。K2786 次課題の
   「sin d¹¹ に注意」という予備的メモは十次には過剰であった
   （十一次展開のためのもの）— 純線形チャネルが空であることを
   mode B で機械確認できるので、次数論を guard で検証するのが
   正しい作法。
2. **符号バグの恒久ガードは次数ごとに作る**: K2786 corrigendum の
   sin d⁹ ガードに加え、新規項 cos d¹⁰ のガード（−t¹⁰/3628800）を
   同一パターンで追加。系列コピーで符号を間違える類のバグは
   「係数直接テスト」で最も安価に捕捉できる。
3. **census 精度の十次フロア**: j ≤ 1e6 では census π 誤差
   ~6.4e-68·j¹⁰ ≈ 6.4e-58 で V 抽出には十分。十次の数値検証が
   j=1e7-1e8 で必要になる場面（R₉ 観測など）は K2786 の HP
   パイプライン（prec 140・真 π）を再利用する。

## 次の作業（hhitenth キット）

1. 交差方程式の j⁻¹⁰ 係数比較で e9_hi/e9_lo の閉形式
   （V_hi(χ0)/V_lo(c₀) と既知の e8 以下の定数から組み立て・
   k9 スロットを閉じる）。
2. R₉ = −W₉−S₁₀ の組立（W₉ は cos(w)−1 の x¹⁰ 係数・
   τ¹⁰ 純定数項の再登場に注意: cos は偶数次なので τ¹⁰ が
   W に現れるかは w¹⁰ 項の構造次第）。
3. stiff9.py で L₉ = sup|R₉| の Sturm 認証 → 組立 9 項評価で
   K₁₀ のみ残る状態へ。
