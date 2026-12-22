# 2026-12-22 F2 → F2048 底変換: 18 F2048-Frobenius 類 (F128 と同じ分割) (新ゴール round 23)

前ラウンド: `research/log/2026-12-22-cubic-f64-aut-25920.md` (K2971)。
底変換の続きとして F2048 = F_{2^11} を計算した。

## やったこと

- **`f2048_base_change_geometry.py`** (新規):
  - F2048-Frobenius = g¹¹ (11 は class_power_map の範囲外) → W(E6) 51840 元の
    群計算で直接同定: 元を (order, cycle type, trace) で 25 類にラベルし、
    p¹¹=p⁸·p²·p を全元で合成してクラスを読む (全数で整合性確認)。
  - 11 はどの元の位数も割らない → cycle type 保存・11-サイクルなし →
    #F2048 直線 = c1。
  - #X(F2048)=4194305+2048·t11 (t11 = trace(g¹¹))。
- subagent verifyf2048 に独立検証を依頼。

## 結果

- **F2048-Frobenius 類: 18** — **F128 の 18 類と同じ分割** (同じラベル・メンバー;
  g¹¹ のクラス = g⁷ のクラス)。
- **#X(F2048)** hist: {4190209:1, 4192257:3, 4194305:8, 4196353:11, 4198401:9,
  4200449:2, 4202497:1, 4204545:1}; t11∈{−2..5} (= t7 の値)。
- **#F2048 直線** = c1: {0:14,1:11,2:2,3:5,5:2,9:1,15:1}; 27 直線の軌道なし。
- **18 ≤ N_F2048 ≤ 36** (上界は自明; 部分体 closure なし)。

## 検証

- ゲート `F2048BASE/*` 2 個 + `VERIFYF2048/*` 2 個、テスト `F2048BaseChangeTests` 2 個。
- W(E6) 全数整合性・F128 分割一致・ヒスト・bounds を assert。
- subagent verifyf2048: `verify_f2048_geometry.py` → `output/verify_f2048_geometry.json`:
  **AGREE**。W(E6) 全 51840 元で g¹¹ を検証 → **g⁷≡g¹¹≡g (全 25 類)** と判明、
  F128 分割一致・ヒスト・bounds 再現。

## 残る問い

- F2048 同型類数 (18〜36)、F4096 以降、Aut、twist/descent。

## ファイル

- 新規: `f2048_base_change_geometry.py`
- 出力: `output/f2048_base_change_geometry.json`, `output/f2048_base_change_geometry.log`,
  `output/verify_f2048_geometry.json`
- 更新: `run.py` (F2048BASE/*), `test_sixer.py` (F2048BaseChangeTests)
- 知識: `K2972`
