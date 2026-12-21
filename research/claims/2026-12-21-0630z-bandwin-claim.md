# Claim 0630z 2026-12-21: 発火バンド窓定数 w_c・w_s の閉形式化と第三次数定数 δ の閉形式

- status: CLOSED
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

## 結果（2026-12-21 0630z セッション完了時点）

両スコープとも完了。追加で 5 つの独立成果を得た。

1. **δ 閉形式（K2762）**: δ = (K(c₀)−H′(c₀)γ)/G′(c₀)
   = −1.2862120714677410069545066397167123518198587146139121…
   （K2761 観測 −1.286 の確定値）。交叉検証 4 件 ALL PASS
   （2 経路一致・残差・Newton 6 点 1/j 収束・決定性 md5 104bfe1f）。
   副産物: 四次定数 e4 ≈ +1.9358 [COMPUTED]。
2. **W_c・W_s 閉形式（K2763）**: W_c = 49π/(256S) = 0.660661246229797045…・
   W_s = 9π/(256S) = (9/49)W_c = 0.121345943185064763…（a² 倍数則）。
   対数則定数 (W_c+W_s)/2 = 29π/(256S) = 0.39100359470743090…。
3. **h_hi margin 則**: margin_hi·j ≥ C_step·(c₀−chi0) = 0.12627740670271665…
   （DD min margin 6.316e-9×2×10⁷ = 0.1263 ✓・42/42 候補で h_hi 発火）。
4. **band 定量恒等式 + Λ(frac) 閉形式**: 近傍枝 m_lo = (C_step/j²)(εj−edge)(1+O(1/j))
   （発火4件+near-miss全件 ratio → +1.000000）・遠方枝 m_lo·j/C_step → −1。
   Λ(frac) = −2(c₀+1/4−frac)/α*+H′(c₀+1/2−frac)/C_step（18/18 一着一致・
   frac 依存まで一致）。
5. **60 桁 ground truth 検証 + K2759 corrigendum**: 候補 42 件で band 分類
   42/42 一致・fires {375, 5013, 52404, 2781506} が DD スキャンと完全一致
   （独立再計算）・ε·j(12404542) の float 0.370 → 60 桁 0.291001
   （band 結論は不変）。決定性 md5 9c62b90e。

## 反映ファイル

- research/experiments/delta3-0630z-20261221/（README・PROOF・delta3.py・outputs×2・MANIFEST）
- research/experiments/bandwin-0630z-20261221/（README・PROOF・bandwin.py・outputs×2・MANIFEST）
- research/knowledge/items/K2762-delta3-closed.md・K2763-bandwin-closed.md
- research/knowledge/items/K2759-badscan-dd.md（追補: 次課題4主要部+corrigendum）
- research/knowledge/items/K2761-gamma-closed.md（追補: 次課題1・2クローズ）
- research/log/2026-12-21-bandwin-0630z.md
