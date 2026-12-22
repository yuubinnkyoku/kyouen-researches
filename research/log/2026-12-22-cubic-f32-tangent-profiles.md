# 2026-12-22 F32 接平面プロファイル: 35 値・唯一の衝突 {66880,70162} (新ゴール round 10)

前ラウンド: `research/log/2026-12-22-cubic-f32-base-change.md` (K2958)。
K2958 の F32 点・直線 (verifyf32 が全 36 行の直線を列挙) を使って、F32 の接平面
プロファイルと 2 点不変量を計算した。

## やったこと

- **`f32_tangent_profiles.py`** (新規):
  - PG(3,32) 33825 点を直接評価して X(F32) (961〜1249 点)。
  - packed 20-bit の 4 点ペア法 (verifyf32 と同じ) で F32 直線を列挙 (528×lines 検査)。
  - 各 P∈X(F32) の接平面 T_P の点マスクを作り、
    a=#T_P に含まれる F32 直線、b=#T_P に含まれる F32 点 → F32 接平面プロファイル。
  - unordered pair {P,Q} ごとの |X(F32)∩T_P∩T_Q| の多重集合 (2 点不変量)。
  - F32-Eckardt = (3,97) エントリ (star は 1+3·32=97 点)。
- 唯一の衝突対 {66880,70162} について simple family を検定:
  perm, diag (31³=29791), 単 transvection (372), perm·diag (714,984) → 同型なし。

## 結果

- **F32 接平面プロファイル: 35 値** (34 単独 + 1 衝突 {66880, 70162})。
  profile = `{(0,33):720, (1,65):450, (3,97):15}` (両方)。
- **F32 2 点不変量: 35 値**、同じ衝突 {66880,70162} のまま (細分せず)。
- **F32-Eckardt 分布**: {0:27, 1:4, 2:1, 4:1, 5:1, **15:2**}。
- → **35 ≤ #F32-同型類 ≤ 36**。未決は {66880(C16), 70162(C25)} の 1 対のみ
  (共に F32-Frobenius 類 C16; C16 の 3 軌道 [66880,73250,70162] のうち 73250 は別 profile)。
- 分離力の系列: q=2:36 (完全), q=4:24, q=8:30, q=16:21, **q=32:35**。
- F32 は F4・F8・F16 を含まないので独立な関係。

## つまずき・注意

- F32 は点 ~1000、直線 ~27 本。全直線列挙は packed 4 点ペア法で 36 行 15 s
  (verifyf32)。T_P マスク計算 (O(n²)) は 36 行で ~48 s。
- 2 点不変量は unordered pair (和は C(n,2))。
- (3,97) = star 三接平面 (1+3·32=97); (3,96) は triangle (3·33−3=96)。

## 検証

- ゲート `F32PROF/*` 2 個 + `VERIFYF32PROF/*` 2 個、テスト `F32TangentProfileTests` 2 個。
- 36 行で profile 和 = #X(F32)、Eckardt = (3,97) 数、直線数 = K2958 値、
  passes=528×lines を assert。
- subagent verifyf32prof: `verify_f32_profiles.py` → `output/verify_f32_profiles.json`:
  **48 チェック全通過**。別既約多項式 GF(32)=F2[t]/(t^5+t^3+1) で再計算し、
  36 行一致・35 値・唯一衝突 {66880,70162}・2 点同一分割・Eckardt 分布を再現。

## 残る問い

- {66880,70162} の F32-同型性 (N=35 or 36)。
- F32 の Aut、F64 以降、twist/descent。
- F16 の候補 A ({66880,66881}~{66882,66891}) は未決のまま (22≤N≤23)。

## ファイル

- 新規: `f32_tangent_profiles.py`, `opencode`なし
- 出力: `output/f32_tangent_profiles.json`, `output/f32_tangent_profiles.log`,
  `output/verify_f32_profiles.json`
- 更新: `run.py` (F32PROF/*), `test_sixer.py` (F32TangentProfileTests)
- 知識: `K2959`
