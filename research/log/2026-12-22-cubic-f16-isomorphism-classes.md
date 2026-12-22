# 2026-12-22 F16 同型類: 3 候補対のうち 2 対を合流 → 23 類、残る 1 対 (新ゴール round 8)

前ラウンド: `research/log/2026-12-22-cubic-f16-base-change.md` (K2956)。
K2956 の 3 候補合流対 A/B/C のうち **B・C を明示 F16-同型で合流**させ、
22 ≤ N ≤ 25 を **22 ≤ N ≤ 23** に狭めた。

## やったこと

- **`f16_isom_search.py`** (新規): F16 の structured frame search。
  **点ごとの local two-point profile** (Q≠P にわたる |X(F16)∩T_P∩T_Q| の多重集合) を
  不変量として点を型分けし、基底と候補をその型で制限:
  - `local8` (B): 型サイズ 1,8,24,96,96 → 唯一の 1 点型 + 8 点型から基底、
    像も 8 点型から (336 Q)。
  - `local6` (C): 型サイズ 6,135,180 → 6 点型 (6 Eckardt 点) から基底 4 点、
    像も 6 点型から (360 Q)。
  frame search: M=[c_iQ_i][P_i]^{-1} (c0=1, c1..c3∈F16*: 15³=3375)、
  3 点フィルタ → 係数比例 → homogeneous 4369 点チェック。
- **`f16_isom_summary.py`** (新規): 2 同型の再検証 + F4 合流辺と合わせた union-find
  → `f16_isomorphism_classes.json`: **23 F16-同型類**。
- subagent `verifyf16iso` に独立検証を依頼。

## 結果

- `local8`: **67176 → 67194** を発見 (Q 6 個目, 0.6 s, λ=1,
  M=[[1,7,0,2],[0,1,0,6],[0,0,1,6],[0,0,0,1]])。
- `local6`: **69968 → 69969** を発見 (Q 1 個目, 0.3 s, λ=1,
  M=[[5,2,1,0],[3,6,0,1],[0,1,0,0],[1,0,0,0]])。
- どちらも homogeneous 4369 点で検証 (bad 0)。
- F4-同型 25 類 (F4⊂F16 で F16 でも同型) にこの 2 辺を加えた union-find:
  **23 F16-同型類** (10 合流群 + 13 単独):
  3 重 {67176,67194,67195}; 2 重 {69968,69969}; 残りは F4 からの合流群
  {66880,66881}, {66882,66891}, {66912,66913,66920,66921}, {67144,67145},
  {68105,68109}, {68121,68125}, {68169,68173}, {68185,68189}。
- **残る候補は 1 対**: A = F4 類 {66880,66881} ~ {66882,66891}。
  2 点不変量の衝突はこの 4 軌道のみ (73248/73250 は分離済み) → 2 点値 22。
  プロファイル値 21 (衝突は A と {73248,73250})。
- **22 ≤ N ≤ 23**: N=22 ⟺ A が同型 ⟺ 2 点不変量が完全; N=23 ⟺ A 非同型。
- A の 4 軌道は 3 点交差ヒストグラム・local プロファイル・型別 local プロファイル・
  直線配置 (27 直線, 45 Eckardt, 各直線 5 Eckardt, 交差 135/skew 216,
  各直線 17 接平面) まで一致し、未分離。単純行列 family でも F16-同型なし。

## つまずき・注意

- local 型は「点の局所不変量」なので、同型は型を保つ → 候補制限が正当。
  B は 1 点型が一意、C は 6 点型=Eckardt 6 点。
- F4-同型は F16-同型に含まれる (F4⊂F16) ので union-find には F4 の合流辺も入れる。
  そうしないと 36 軌道から 2 辺だけ引いて 34 類などになる (誤り)。
- `f16_isom_summary.py` の検証は FS.mat_apply (f16_isom_search) の行列作用を使う。
  正規化はしない (F16 でも s³≠1 の s がある)。

## 検証

- ゲート `F16ISO/*` 4 個、テスト `F16IsomorphismTests` 2 個。
- 2 同型: 係数比例 + homogeneous 4369 点 (bad 0)。
- union-find 23 類 (10 合流群 + 13 単独); 残る open 対 A; 2 点値 22; profile 21。
- subagent verifyf16iso: `verify_f16_iso.py` → `output/verify_f16_iso.json`。
- opencode は free usage limit のため実行できず。

## 残る問い

- A = {66880,66881} ~ {66882,66891} の F16-同型性 (N=22 or 23)。
  45 Eckardt・27 直線・全 tritangent star の configuration が同じ。
  構造化 search (線/ Eckardt ベース) や 4 点不変量などが必要。
- F16 の正確な N、F32 以降、F16 Aut、twist/descent。
- F16 の split 5 軌道と Betten 表 (q=16: 5 split classes; Eckardt 3,5,9,13,45) の対応。

## ファイル

- 新規: `f16_isom_search.py`, `f16_isom_summary.py`
- 出力: `output/f16_isom_local8_67176_67194.json`,
  `output/f16_isom_local6_69968_69969.json`,
  `output/f16_isomorphism_classes.json`, `output/verify_f16_iso.json`
- 更新: `run.py` (F16ISO/*), `test_sixer.py` (F16IsomorphismTests), K2956 (K2957 参照)
- 知識: `K2957` (新規), `K2956` (更新)
