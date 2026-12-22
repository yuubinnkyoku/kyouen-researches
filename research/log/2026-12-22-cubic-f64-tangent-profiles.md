# 2026-12-22 F64 接平面プロファイル 19 値 → 19 ≤ N_F64 ≤ 21 (新ゴール round 14)

前ラウンド: `research/log/2026-12-22-cubic-f16-isomorphism-classes-22.md` (K2962)。
K2960 の 6 ≤ N_F64 ≤ 21 を改善するため、F64 の接平面プロファイルを計算した。

## やったこと

- **`f64_profile_engine.cpp`** + **`f64_tangent_profiles.py`** (新規):
  F64 は 266305 点・xpts 最大 4545・直線最大 27 本で純 Python は重いので C++ エンジン:
  - 266305 点の直接評価で X(F64)。
  - F64 直線 = packed 24-bit (6 bit/座標) の 4 点ペア法 (P,Q,P+Q,P+2Q); NORM 2^24。
  - グラディエント → 接平面 T_P の点マスク → 接平面プロファイル
    (a = T_P に含まれる F64 直線数, b = T_P に含まれる F64 点数)。
  - (3,193) = F64-Eckardt (star 1+3·64=193; triangle 3·65−3=192)。
- 修正: エンジン初版の 2 バグ (line 点列の t=1 上書き; グローバル bitset サイズ) を修正。
- 候補 G1・G2 について simple F64 family (perm / 単 transvection / diag) を検定。

## 結果

- **F64 接平面プロファイル 19 値** (サイズ分布 {1:12, 2:3, 3:1, 4:1, 5:1, 6:1})。
- 衝突群 7:
  [66880,66881,67144,67145,69968], [66882,66891,69969],
  [66912,66913,66920,66921,67194,67195], [68105,68109],
  **[68121,68125,68169,68173]**, [68185,68189], **[73248,73250]**。
- profile は F4/F8 closure 21 成分で定数; 21 → 19 なので 2 組を合流:
  - **G1** = {68121,68125,68169,68173} (4545 点・27 直線・1 Eckardt)
  - **G2** = {73248,73250} (4225 点・2 直線・0 Eckardt)
- → **19 ≤ #F64-同型類 ≤ 21** (下界 profile 19 値、上界 closure 21 成分)。残る未決は G1・G2 のみ。
- **F64-Eckardt 分布**: {0:10, 1:12, 3:3, 13:6, 45:5}。
- profile は F64-Frobenius 類 (6) 上では定数でない (必要条件に過ぎない; C1 15 軌道で 3 値)。
- simple family では G1・G2 の同型なし。
  **注意**: 固定 8 点サンプルで perm (2,3) が偽陽性 → 全 266305 点で bad 4401 の非同型。
  ランダム 20 点サンプルでは検出されず。サンプルはランダムに、当たりは全体で検証。

## つまずき・注意

- profile は Frobenius 類で定数とは限らない (F16 同様、Frobenius 類は同型類より粗い)。
  最初この不変量を「定数であるべき」と assert して False が出た → F4/F8 類 (closure) の
  定数性に置き換え (closure は F4/F8 同型で F64 同型 → 定数)。
- C++ エンジン: line 点列は {P+tQ : t∈F64} ∪ {Q}; 初版は t=1 の点を Q に上書きしていた。
  global bitset は (npts+63)/64 ワード必要。
- サンプル検証の偽陽性に注意 (上記)。

## 検証

- ゲート `F64PROF/*` 2 個 + `VERIFYF64PROF/*` 2 個、テスト `F64TangentProfileTests` 2 個。
- 36 行で profile 和 = #X(F64)、直線数 = K2960 値。
- profile closure 定数性・F4/F8 類定数性、bounds 19..21 を assert。
- subagent verifyf64prof: `verify_f64_profiles.py` → `output/verify_f64_profiles.json`:
  **50 チェック全通過**。別既約多項式 GF(64) の独自エンジンで 19 値・衝突群・Eckardt 分布を
  再現 (初回は有限差分 gradient を正規化点で評価するバグで不一致 → 修正後に一致)。
  engine audit・bounds・simple families も確認。

## 残る問い

- G1・G2 の F64-同型性 (N_F64 = 19, 20, 21 のどれか)。
- F64 2 点不変量、F128 以降、Aut、twist/descent。

## ファイル

- 新規: `f64_profile_engine.cpp`, `f64_tangent_profiles.py`
- 出力: `output/f64_tangent_profiles.json`, `output/f64_tangent_profiles.log`,
  `output/verify_f64_profiles.json`
- 更新: `run.py` (F64PROF/*), `test_sixer.py` (F64TangentProfileTests)
- 知識: `K2963`
