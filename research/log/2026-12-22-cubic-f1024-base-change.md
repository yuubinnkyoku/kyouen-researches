# 2026-12-22 F2 → F1024 底変換: 9 F1024-Frobenius 類、9 ≤ N_F1024 ≤ 24 (新ゴール round 21)

前ラウンド: `research/log/2026-12-22-cubic-f32-aut-720.md` (K2969)。
底変換の続きとして F1024 = F_{2^10} を計算した (公式ベース)。

## やったこと

- **`f1024_base_change_geometry.py`** (新規):
  - F1024-Frobenius = g¹⁰ = (g⁵)² → cls10 = power[2][power[5][c]]。
  - t10 = trace(g¹⁰) = クラスの trace → #X(F1024)=1048577+1024·t10 (公式)。
  - #F1024 直線 = c1+2c2+5c5+10c10 (公式)。
  - 上界: F4 ⊂ F1024, F32 ⊂ F1024 → F4∪F32 同型の closure 24 成分 → N ≤ 24。
  - 下界: F1024-Frobenius 類 9。
- subagent verifyf1024 に独立検証を依頼。

## 結果

- **F1024-Frobenius 類: 9** (C1:6, C2:3, C4:6, C6:7, C8:2, C9:4, C11:2, C12:4, C14:2)。
- **#X(F1024)**: 1046529(2), 1048577(2), 1049601(6), 1050625(4), 1051649(9),
  1052673(7), 1055745(6); t10∈{−2,0,1,2,3,4,7}。
- **#F1024 直線**: 0(12), 1(2), 3(6), 7(3), 9(7), **27(6)**;
  27 直線 = [66880,66881,69936,70162,73248,73250]。
- **closure (F4∪F32 同型) = 24 成分** → **9 ≤ N_F1024 ≤ 24**。

## 検証

- ゲート `F1024BASE/*` 2 個 + `VERIFYF1024/*` 2 個、テスト `F1024BaseChangeTests` 2 個。
- class power 合成、t10、ヒスト、27 直線軌道、closure 内包、bounds を assert。
- subagent verifyf1024: `verify_f1024_geometry.py` → `output/verify_f1024_geometry.json`:
  **60 チェック全通過** (agreement true)。W(E6) 51840 元の群計算で g¹⁰ のクラス・trace、
  closure 24、bounds、small-q 整合を確認。

## 残る問い

- F1024 同型類数 (9〜24)、F2048 以降、Aut、twist/descent。

## ファイル

- 新規: `f1024_base_change_geometry.py`
- 出力: `output/f1024_base_change_geometry.json`, `output/f1024_base_change_geometry.log`,
  `output/verify_f1024_geometry.json`
- 更新: `run.py` (F1024BASE/*), `test_sixer.py` (F1024BaseChangeTests)
- 知識: `K2970`
