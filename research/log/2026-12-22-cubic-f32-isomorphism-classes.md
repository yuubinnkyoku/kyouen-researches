# 2026-12-22 F32 同型類 35 ちょうど: 最後の候補 {66880,70162} を structured search で合流 (新ゴール round 12)

前ラウンド: `research/log/2026-12-22-cubic-f64-base-change.md` (K2960)。
K2959 の 35 ≤ N_F32 ≤ 36 を決着させた: 唯一の衝突 {66880,70162} が F32-同型 →
**#F32-同型類 = 35 ちょうど**、F32 接平面プロファイルはこの 36 類で完全不変量。

## やったこと

- **`f32_pair_isom_search.py`** (新規): F32 の structured frame search。
  - {66880,70162} の F32 幾何: 1185 点、15 F32 直線、15 Eckardt (3,97)。
    各直線に 3 Eckardt、各直線は 6 直線と交わる (45 交差対/105) → doily GQ(2,2)。
  - 基底: ℓ1 上の 2 Eckardt 点 + ℓ1 に skew な ℓ2 上の 2 Eckardt 点。
  - M は対角を除き一意: [c0Q0,c1Q1,c2Q2,c3Q3][P0..P3]^{-1}。
    c1/c0 は ℓ1 の第 3 Eckardt 点の座標 t→t' で確定 (c1/c0=t'/t); 同様に c3/c2。
    c0=1 とし残り c2 ∈ F32* の 31 通りを列挙。
  - 90 順序付き共線 Eckardt 対 × 48 (skew 線上) × 31 = 133,920 候補。
    **137 番目で発見 (2.0 s)**: λ=19, c2=13, r1=19, r2=30,
    M=[[31,16,12,17],[19,29,28,31],[29,15,30,16],[13,28,19,18]],
    Q=[4111,11381,29195,10119]。
  - 検証: F(T,Mp)=19·F(S,p) を全 33825 点で (bad 0); M 可逆; X(F32) 1185 点→1185 点全単射。
- **`f32_isom_summary.py`** (新規): 同型再検証 + union-find → 35 類 (1 合流対 + 34 単独)。
- subagent verifyf32iso に独立検証を依頼。

## 結果

- **#F32-同型類 = 35 ちょうど**: {66880,70162} が 1 類、他 34 は単独。
- **F32 接平面プロファイル (35 値) はこの 36 類で完全不変量**; F32 2 点不変量も同様。
- F32-Frobenius 類 (17) ごとの同型類数: C1:2, C6:1, C7:3, C8:2, C11:1, C12:1,
  C13:4, C14:2, **C16:2**, C17:1, C18:2, C19:1, C20:6, C21:1, C22:2, C23:2, C24:2。
  C16 [66880,73250,70162] は {66880,70162} と {73250} の 2 類に分かれる。
- F32 は F16 を含まないので独立: F32-同型の {66880,70162} は F16 では別類;
  F4-同型・F8-同型も F32 では分離する。

## つまずき・注意

- 最初の実行は coord_t の引数型バグ (点 index と座標 tuple の取り違え) → 修正。
- 検索の前提: 「第 3 Eckardt 点」座標 (t 座標) で比 c1/c0 が決まる (M が t→(c1/c0)t と
  作用するため)。エンドポイント 0, ∞ は Eckardt で固定。
- F32 幾何は 1185 点・15 直線 (verifyf32 / f32_tangent_profiles のデータと一致)。

## 検証

- ゲート `F32ISO/*` 2 個 + `VERIFYF32ISO/*` 2 個、テスト `F32IsomorphismClassesTests` 2 個。
- 同型: homogeneous 33825 点 (bad 0)・可逆・全単射。
- 35 類 = 35 プロファイル値 (profile 完全) を assert。
- subagent verifyf32iso: `verify_f32_iso.py` → `output/verify_f32_iso.json`:
  **57 チェック全通過**。det(M)=4, M^{-1} 両方向、係数恒等式、全単射、直線/Eckardt 保存、
  search logic、36 行 profile 再計算、35 類・profile 完全性を独立に再確認。

## 残る問い

- F16 の候補 A ({66880,66881}~{66882,66891}) は未決 (22≤N≤23)。
- F64 は 6≤N≤21 (F64 固有の同型探索)。
- F128 以降、Aut、twist/descent。

## ファイル

- 新規: `f32_pair_isom_search.py`, `f32_isom_summary.py`
- 出力: `output/f32_isom_search_66880_70162.json`, `output/f32_pair_isom_search.log`,
  `output/f32_isomorphism_classes.json`, `output/verify_f32_iso.json`
- 更新: `run.py` (F32ISO/*), `test_sixer.py` (F32IsomorphismClassesTests)
- 知識: `K2961` (新規), `K2959` (K2961 参照に更新)
