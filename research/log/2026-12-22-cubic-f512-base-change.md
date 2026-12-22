# 2026-12-22 F2 → F512 底変換: 11 F512-Frobenius 類、11 ≤ N_F512 ≤ 30 (新ゴール round 18)

前ラウンド: `research/log/2026-12-22-cubic-f256-base-change.md` (K2966)。
底変換の続きとして F512 = F_{2^9} を計算した (公式ベース)。

## やったこと

- **`f512_base_change_geometry.py`** (新規):
  - F512-Frobenius = g⁹ = (g³)³ → cls9 = power[3][power[3][c]]。
  - t9 = trace(g⁹) = クラスの trace → **#X(F512) = 262145 + 512·t9** (公式のみ)。
  - **#F512 直線 = c1+3c3+9c9** (公式のみ)。
  - 上界: F8 ⊂ F512 (3|9) → F8-同型 closure = 30 類 → N ≤ 30。
  - 下界: F512-Frobenius 類 11。
  - 134,480,385 点の直接評価は本計算では未実施 (重い) → subagent verifyf512 が実施。
- subagent verifyf512 に独立検証 (W(E6) 群計算; 可能なら 1 代表の直接点カウント) を依頼。

## 結果

- **F512-Frobenius 類: 11** (C1:4, C2:2, C3:4, C4:4, C15:2, C16:4, C17:3,
  C18:2, C19:3, C20:6, C25:2)。
- **#X(F512)**: 261633(7), 262145(2), 262657(9), 263169(2), 263681(8),
  264705(4), 265729(4); t9∈{−1,0,1,2,3,5,7}。
- **#F512 直線**: 0(2), 1(9), 2(2), 3(11), 5(2), 7(2), 15(4), **27(4)**;
  27 直線 = C1 の 4 軌道 [66912,67195,70193,72226]。
- → **11 ≤ N_F512 ≤ 30** (F8 closure 上界 30; Frobenius 類下界 11)。

## つまずき・注意

- F512 は F8 を含む (3|9) が F4/F16/F32/F64/F128/F256 は含まない。
- 点カウントは公式のみ (t9 = class trace)。直接検証は subagent に依頼。

## 検証

- ゲート `F512BASE/*` 2 個 + `VERIFYF512/*` 2 個、テスト `F512BaseChangeTests` 2 個。
- class power 合成、t9、ヒスト、27 直線軌道、bounds を assert。
- subagent verifyf512: `verify_f512_geometry.py` → `output/verify_f512_geometry.json`:
  **118 チェック全通過**。W(E6) 51840 元の群計算で g⁹ のクラス・trace を確認、
  独自 GF(512) の C++ で全 36 行を 134,480,385 点の直接点カウント (26.1 s) し一致。

## 残る問い

- F512 同型類数 (11〜30)、F1024 以降、Aut、twist/descent。

## ファイル

- 新規: `f512_base_change_geometry.py`
- 出力: `output/f512_base_change_geometry.json`, `output/f512_base_change_geometry.log`,
  `output/verify_f512_geometry.json`
- 更新: `run.py` (F512BASE/*), `test_sixer.py` (F512BaseChangeTests)
- 知識: `K2967`
