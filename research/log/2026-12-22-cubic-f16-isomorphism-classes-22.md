# 2026-12-22 F16 同型類 22 ちょうど: 最後の候補対を structured search で合流 (新ゴール round 13)

前ラウンド: `research/log/2026-12-22-cubic-f32-isomorphism-classes.md` (K2961)。
K2957 の 23 類・残る候補 1 対 (F4 類 {66880,66881} ~ {66882,66891}) を決着させた:
66880 → 66882 の F16-同型を structured search で発見 → **#F16-同型類 = 22 ちょうど**。

## やったこと

- **`f16_pair_isom_search.py`** (新規): F16 の structured frame search。
  - F16 幾何: 369 点、27 F16 直線、45 F16-Eckardt。各直線に 5 Eckardt、各点 3 直線、
    各直線 10 交差 (135 交差対/351) → **GQ(4,2)**。
  - 基底: ℓ1 上の 2 Eckardt 点 + ℓ1 に skew な ℓ2 上の 2 Eckardt 点。
  - **c1/c0** は ℓ1 の 5 Eckardt の残り 3 点の座標集合 A (|A|=3) を A' に写す比
    (r·A=A'); **c3/c2** も同様。
  - **c2** は T_{P0} 内の Eckardt 点 R (ℓ1 上にない) の像が T_{Q0} に入る線形条件で
    決定 (M(T_{P0})=T_{Q0})。
  - **候補 9 で発見** (1.2 s): λ=10, c2=9, r1=3, r2=3, Q=[30,417,2721,273],
    M=[[12,4,10,3],[0,0,3,14],[13,13,5,8],[0,0,8,8]]。
  - 検証: F(T,Mp)=10·F(S,p) 全 4369 点 (bad 0)・可逆・X(F16) 369 点全単射・
    27 直線 → 直線・45 Eckardt → Eckardt (正規化して確認)。
- **`f16_isom_resolution.py`** (新規): 同型再検証 + K2957 の 23 類から 22 類へ合流。
  2 点完全性・profile 衝突を確認 → `output/f16_isomorphism_classes_final.json`。
- subagent verifyf16final に独立検証を依頼。

## 結果

- **#F16-同型類 = 22 ちょうど** (9 合流群 + 13 単独)。
  合流群: [66880,66881,66882,66891], [66912,66913,66920,66921], [67144,67145],
  [67176,67194,67195], [68105,68109], [68121,68125], [68169,68173],
  [68185,68189], [69968,69969]。
- **F16 2 点接平面不変量 (22 値) はこの 36 類で完全不変量**。
- **F16 接平面プロファイル (21 値) は不完全**: 唯一の衝突は単独類 {73248} と {73250}
  (2 点不変量が分離)。
- F4 25 類 → F16 22 類 (F4⊂F16; F16 での追加合流は候補 A の F4 2 類の合流のみ)。
  F8 30 類、F32 35 類 (F16 を含まない)。

## つまずき・注意

- geom の eck 計算で点を tuple で持っていたのに index で引いて 0 になった → index 統一。
- 最初の実行で λ=0, c2=0 の退化候補 (M が零行列) を「発見」→ c2≠0・λ≠0 を要求して修正。
- R は T_{P0} 内の Eckardt 点 (|T_{P0}|=49); c2 の線形条件は char 2 で ga+c2·gb=0。

## 検証

- ゲート `F16FINAL/*` 3 個、テスト `F16FinalIsomorphismTests` 2 個。
- 同型: homogeneous 4369 点 (bad 0)・可逆・全単射・直線 27/27・Eckardt 45/45。
- 22 類・9 合流群 + 13 単独・2 点完全・profile 衝突 [73248],[73250] を assert。
- subagent verifyf16final: `verify_f16_final.py` → `output/verify_f16_final.json`:
  62 チェック中 **61 合格**。同型 (homogeneous 4369・逆方向・可逆・全単射・直線・Eckardt),
  search logic, GQ(4,2) 幾何, 22 類, 21/22 partition を再現。1 件の不合格は
  **c2 一意性の記述**への指摘 (発見タプルは ga=gb=0 で線形条件が恒等) → K2962 の
  記述を修正 (数学的結論は不変)。時間制限のため他 34 代表の profile は未再計算。

## 残る問い

- F64 は 6〜21 (F64 固有の同型探索)。
- F128 以降、Aut、twist/descent。

## ファイル

- 新規: `f16_pair_isom_search.py`, `f16_isom_resolution.py`
- 出力: `output/f16_isom_search_66880_66882.json`, `output/f16_pair_isom_search.log`,
  `output/f16_isomorphism_classes_final.json`, `output/verify_f16_final.json`
- 更新: `run.py` (F16FINAL/*), `test_sixer.py` (F16FinalIsomorphismTests)
- 知識: `K2962` (新規), `K2957`・`K2956` を参照更新
