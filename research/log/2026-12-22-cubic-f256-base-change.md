# 2026-12-22 F2 → F256 底変換: 6 F256-Frobenius 類、6 ≤ N_F256 ≤ 22 (新ゴール round 17)

前ラウンド: `research/log/2026-12-22-cubic-f64-isomorphism-classes-21.md` (K2965)。
底変換の続きとして F256 = F_{2^8} を計算した。

## やったこと

- **`f256_point_engine.cpp`** + **`f256_base_change_geometry.py`** (新規):
  - F256-Frobenius = g⁸ = (g⁴)² → クラスは `power[2][power[4][c]]`。
  - t8 = trace(g⁸) = クラスの trace → `#X(F256) = 65537 + 256·t8`。
  - **PG(3,256) の 16843009 点すべてで F を直接評価** (C++ エンジン, 22.2 s;
    点生成 6.9 s + コンパイル 3.6 s) で全 36 行検証。
  - `#F256 直線 = c1+2c2+4c4+8c8` (公式)。
  - 上界: F16 ⊂ F256 なので F16-同型 closure (22 類) → N ≤ 22。
  - 下界: F256-Frobenius 類 6。
- subagent verifyf256 に独立検証を依頼。

## 結果

- **F256-Frobenius 類: 6** (C1:11, C6:9, C9:4, C11:6, C14:2, C15:4)。
- **#X(F256)**: 65025(6), 65793(6), 66049(4), 66561(9), **67329(11)**; t8∈{−2,1,2,4,7}。
- **#F256 直線**: 0(12), 2(4), 9(9), **27(11)**。
  27 直線の 11 軌道 = C1 の 11 軌道
  [66880,66881,66882,66891,66904,67920,67928,68105,68109,70192,78091]。
  (split 軌道: F32 2 → F64 15 → F128 0 → F256 11)
- → **6 ≤ N_F256 ≤ 22**。

## つまずき・注意

- F256 の点は 1684 万点・座標 67MB; モノミアル値テーブル 336MB (C++ 内) で 22 s。
- F256 は F4・F16 を含む (2|8, 4|8) が F8・F32・F64 は含まない。
- F16-同型 closure = 22 が上界 (F16 は 22 類と確定済み)。

## 検証

- ゲート `F256BASE/*` 2 個 + `VERIFYF256/*` 2 個、テスト `F256BaseChangeTests` 2 個。
- 直接点カウントと公式の一致、class の power 合成、直線ヒスト・27 直線軌道・
  bounds 6..22 を assert。
- subagent verifyf256: `verify_f256_geometry.py` → `output/verify_f256_geometry.json`:
  **92 チェック全通過**, failures []。別 GF(256) モデル + 独自 C++ で 16843009 点を
  直接再計算し全 36 行一致、分割・直線・bounds も再現。

## 残る問い

- F256 の同型類数 (6〜22)・profile、F512 以降、Aut、twist/descent。

## ファイル

- 新規: `f256_point_engine.cpp`, `f256_base_change_geometry.py`
- 出力: `output/f256_base_change_geometry.json`, `output/f256_base_change_geometry.log`,
  `output/verify_f256_geometry.json`
- 更新: `run.py` (F256BASE/*), `test_sixer.py` (F256BaseChangeTests)
- 知識: `K2966`
