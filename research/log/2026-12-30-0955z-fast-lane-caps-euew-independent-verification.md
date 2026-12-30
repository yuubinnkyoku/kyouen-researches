# 2026-12-30 0955z fast lane — EU/EW 独立検証 + K8128 Φ_lo 形式監査 (derive/verify 不整合の厳密確定)

0739z (定理EU, K8134)・0840z (定理EW, K8135) の両キットの完全独立検証と、
検証過程で見つかった K8128 (定理BETA) キット内部の Φ_lo 形式不整合の確定。
並走の 6変数独立ボックスレーン (K8130 §3 route (ii)) は EU で superseded 済みだが、
その反例 (G3/G4 の box 失敗) を最終記録する。

## 1. 独立検証 (すべて成功、本セッション実行)

**EU kit (research/experiments/caps-boxuniform-20261230/)**:
- MANIFEST.sha256 7/7 一致。
- derive 34/34 ゲート PASS (10 秒、厳密分数)、constants_box.json 再生成が出版とバイト一致。
- verify 8/8 PASS (62 秒)、verify_results.json バイト一致。
- asymp_check 再現: lim d·R⁺ = 1.8307、lim −d·R⁻ = 3.6556。

**EW kit (research/experiments/caps-unitwin-20261230/)**:
- MANIFEST.sha256 7/7 一致。
- derive 9/9 ゲート PASS、unitwin_constants.json バイト一致。
- verify 5/5 PASS (X0 は EU derive を in-process 再実行、34/34・定数一致)。
- 例外 4 個 (d = 278, 1547, 5819, 10091、すべて E < 0 型) と frac 値が出版と完全一致
  (JSON 差は実行時間文字列のみ)。

**交叉確認 (第三コードベース)**: 6変数レーン (K8128 README §4 の仕様から独立実装、
K8128 のコードを一切参照しない) で:
- pinned sups @d=28 が K8128 出版値 (beta_verification.json scan block) と**全桁一致**
  (厳密分数、diff = 0): d·delta = 0.6949280848423155、d·R⁺ = 1.8422520729736673、
  −d·R⁻ = 3.906532027764883。
- d·delta @ d=10⁶ = 0.645495458966 が EU asymp_check (0.645495459) と 9 桁一致。
  G1c 恒等式 lim d·delta = (2v+1)/(4v) = 0.645494176717 (v = H−1) への O(1/d) 収束を
  第三コードベースで独立確認。

## 2. 新発見: K8128 キット内部の Φ_lo 形式不整合 (derive vs verify/README)

Φ(m) = (m+c)log(1+c/m) − c (c = d−1)。交代級数論法 (m > c、項の単調減少;
domain では m = a₀ ~ Θ(d²) ≫ c) により、5次テイラーの打ち切り
S₆ = (30,−10,5,−3,2)/60m⁵ が Φ の上界、S₅ = (30,−10,5,−3)/60m⁵ が下界。
Φ_hi/Φ_lo はこれを膨らませた符号確定版。

- **README §4 + beta_verify.py (docstring も実装も)**:
  Φ_lo = (30c²m⁴−10c³m³+5c⁴m²−**15**c⁵m)/(60m⁵)。
- **beta_derive.py**: コード内コメントは −15 形式を記載するが、**実装は
  −(15/2)c⁵m 形式** (Phi_rf の −60c⁵W³MI 項。MI = 2Wm スケーリング
  (A0I = 2W·a₀) で −120/960 = −1/8 = −(15/2)/60 と確定)。
- **出版 scan sups は −15 形式 (verify 側) に対応**: 6変数レーン (−15 実装) が
  d=28 で出版値と全桁一致。−(15/2) 変異では 0.6949266055978565
  (出版値と −1.479e-6)。
- **ギャップの全量は単一ピース伝播で厳密に説明できる** (machine-verified):
  d·Δdelta = d·c⁵/(8a₀⁴)、a₀ = (d−2)x⁺−1/2。d=28, KF=100 で実測差分
  (厳密分数) と予測 28·27⁵/(8a₀⁴) が**完全分数として恒等的に一致**。
- **EU kit は derive 形式 (−15/2) を使用**。コードコメント "[verified K8128 form]"
  は beta_derive.py の実装に対しては正確 (README に対してではない)。
  EU の asymp_check delta@28 = 0.694926606 は −(15/2) 形式の値
  0.6949266056 と表示精度で一致 → **BETA 出版 sup (0.6949280848) との
  1.5e-6 ギャップは構成差ではなく Φ_lo 形式差そのもの**。
  すなわち pinned rung では EU の L̄ 構成は BETA-derive の L̄ 構成と一致
  (d=28 で 10 桁)。

**健全性への影響: なし**。−15 ≤ −(15/2) ≤ −3 なので両形式とも S₅ 以下の
正当な下界 (Φ_lo は上側チェーンでは減算されるので、tight な −(15/2) は
L̄ を小さくする = G1 (delta ≥ 0) をより強い形で証明する)。
出版 sups (looser 形式) は真のマージンの有効な上界のまま、G1b の定数 18/25 は
両形式で成立 (0.69493 < 0.72)。分類: ドキュメント/コード整合性レベル。
修正方針 (未着手・低優先): README §4 を −(15/2) に揃えるか derive を −15 に
戻すか。derive の実装を変えると出版 derive 出力と再現性が切れるので、
README への注記が最小干渉。

## 3. 6変数独立ボックスレーンの最終記録 (superseded、反例は有効)

- top(NL)−top(DL) = 0 は pin100・simple pin の両方で厳密に 0
  → G1 の top 係数は 6変数ボックス上で恒等的にゼロ
  (boxuniform_topcoef.py の記号証明と整合)。**deflation は G1/G1b に正当**。
- 一方 **Np[36]・Nm[32] は 6変数多項式として恒等的にゼロではない**:
  simple pin (ehi,elo,ah,al,bh,bl) = (4,3,7,5,−2,−4) で
  Np[36] = −859389273480466287820800 ≠ 0、Nm[32] = −54000000000000000 ≠ 0
  (本セッションで再確認、厳密値)。
- 符号規則 (3 pin で実証): sign(Np[36]) = sign(2ehi−2−ah)、
  sign(Nm[32]) = sign(2elo−2−al)。機構 (手計算漸近、機械証明ではない):
  R⁺ ~ (2(ehi−1)−ah)·d + O(1) で、ラダー相関 ah = 2ehi−2 が線形項を消す。
  緩和ボックスでは 2ehi−2−ah ∈ [−2T100, +2T100] で両符号が出る
  → **G3/G4 は 6変数独立ボックス上で d ~ 10^80 オーダーで真に失敗**。
  区間ノイズ ±1e-144 は実は正しい包囲だった。
- 結論: K8130 §3 route (ii) (box-uniform) は G3/G4 に対して閉じた。
  ラダー相関が G3/G4 の top キャンセルに本質的であり、EU (K8134) の
  (d,v) inner-v-exact 設計が正しい一般化。6変数レーンの再試行は不要。

## 4. 引き継ぎ (次の fast lane)

- 0840z (EW) の次課題 2「Exc⁺ = ∅ の証明」は 0950z セッションが
  定理EXC+ (K8139) として完了済み (main 09:50:50Z コミット)。
  残る次課題: (1) C_l を真の θ* (経験的に (0.364, 0.831) に挟まる) に縮める
  第3次解析 ((y,u,v) 3変数一括ゲート)、(3) C_u の d 依存縮小
  (shifted-base ゲート、機械的)。
- K8128 Φ_lo 不整合の README 注記 (§2) は未着手・低優先。

## 5. ステータス

- 11×11 空盤 UNKNOWN 不変、verdicts 不消費。
- check.py / build.py 未実行 (scheduled task 環境、PC 到達不可)。
- 本セッションの計算はすべて sandbox 内の厳密分数計算 (sympy/Fraction)。
  「完全分数として恒等的に一致」は machine-verified、漸近機構
  (R⁺ の線形項) は手計算、符号規則は 3 pin での実証、と区別して記録。
