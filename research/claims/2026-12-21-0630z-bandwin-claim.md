# Claim 0630z 2026-12-21: 発火バンド窓定数 w_c・w_s の閉形式化と第三次数定数 δ の閉形式

- status: OPEN
- session: fast lane, 0630z 2026-12-21（単独セッション・famladder 系）
- scope: **K2759 次課題4 / K2761 次課題2** — 発火バンド
  「発火 ⟺ ε·j ∈ (γ−w, γ)」の窓定数 w_c・w_s の閉形式化
  （w_c·j = (1−cos(7u/4))/s₁·j → 49π/(256S)・w_s = (9/49)w_c の導出と
  per-j 検証・band 端点の再解釈）+ **K2761 次課題1** — 第三次数定数
  δ ≈ −1.286 の閉形式（三次展開 K(c)・δ = [K(c₀)−H′(c₀)γ]/G′(c₀)）。
  併せて h_hi 側 margin の漸近則（margin·j → (c₀−chi0)·2τS/α*）の導出と
  既知イベント（発火4件+near-miss+badpin census 18 j）での検証。
- 手法: K2761 gamma-closed kit の 60 桁 Decimal 機構の拡張
  （三次展開・s₁ の展開・u の展開・Newton 交点・決定性 2 回 byte 一致）。
- 開始時 HEAD: 0918142b74c0a656890901a20921b6dd13dff63e
- K番号: K2762（δ 閉形式）・K2763（窓定数）を仮採番（main で空き確認済み・
  push 直前に再確認）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
