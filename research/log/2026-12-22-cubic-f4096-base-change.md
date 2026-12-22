# 2026-12-22 F2 → F4096 底変換: 4 F4096-Frobenius 類、4 ≤ N_F4096 ≤ 19 (新ゴール round 24)

前ラウンド: `research/log/2026-12-22-cubic-f2048-base-change.md` (K2972)。
底変換の続きとして F4096 = F_{2^12} を計算した (公式ベース)。

## やったこと

- **`f4096_base_change_geometry.py`** (新規):
  - F4096-Frobenius = g¹² = (g⁶)² → cls12 = power[2][power[6][c]]。
  - t12 = trace(g¹²) → #X(F4096)=16777217+4096·t12 (公式)。
  - #F4096 直線 = c1+2c2+3c3+4c4+6c6+12c12 (公式)。
  - 上界: F16⊂F4096, F64⊂F4096 → F16 同型 (22 類) と F64 同型 (21 成分) の
    推移閉包 19 成分 → N ≤ 19。
  - 下界: F4096-Frobenius 類 4。
- subagent verifyf4096 に独立検証を依頼。

## 結果

- **F4096-Frobenius 類: 4** (C1:24, C3:6, C11:2, C15:4)。
- **#X(F4096)**: 16769025(2), 16773121(6), 16785409(4), 16805889(24); t12∈{−2,−1,2,7}。
- **#F4096 直線**: 0(2), 2(4), 3(6), 27(24) → 27 直線 24 軌道。
- closure (F16∪F64) 19 成分 → **4 ≤ N_F4096 ≤ 19**。

## 検証

- ゲート `F4096BASE/*` 2 個 + `VERIFYF4096/*` 2 個、テスト `F4096BaseChangeTests` 2 個。
- class power 合成、t12、ヒスト、27 直線軌道、closure、bounds を assert。
- subagent verifyf4096: `verify_f4096_geometry.py` → `output/verify_f4096_geometry.json`:
  **agreement** 51 チェック全通過 (W(E6) 51840 元で g¹² 直接検証・closure 19 再計算・small-q 整合)。

## 残る問い

- F4096 同型類数 (4〜19)、F8192 以降、Aut、twist/descent。

## ファイル

- 新規: `f4096_base_change_geometry.py`
- 出力: `output/f4096_base_change_geometry.json`, `output/f4096_base_change_geometry.log`,
  `output/verify_f4096_geometry.json`
- 更新: `run.py` (F4096BASE/*), `test_sixer.py` (F4096BaseChangeTests)
- 知識: `K2973`
