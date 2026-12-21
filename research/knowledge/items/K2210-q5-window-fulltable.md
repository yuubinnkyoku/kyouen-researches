---
id: K2210
title: "3×m・q=5 N₅ 全点表の O(X·polylog) 生成と 10⁷ 延長 — K2052 の unified clip_count の鏡像対称性による厳密分解（小領域 U≤m−1: clip_count = 2⌊(U−V)/2⌋ は m 非依存・大領域 m≤U: clip_count = 2(m−(U+V+δ)/2)・δ=(U−V) mod 2・有効条件 U+V+δ≤2m−2・誤差項なしの恒等式で Lemma C の無誤差版）+ イベント駆動スイープ（大領域和は cnt·m−Σ(U+V+δ)/2 の2集計のみ）で per-m O(#templates) 機械を全テーブル化: 全 N₅(m) を m≤10⁷ で 5.9 秒生成（10⁶ は 1.1 秒・K2052 per-m 機械の全点化は O(X²) で実用不可 → ~10⁶ 倍）: N₅/m²(10⁷)=1.5434698（予想 3c*+κ*=1.5434828 との差 −1.29e-5・10⁶ から3.2分の1）・m∈{2.5×10⁵,4×10⁶,8×10⁶} で予想極限を上回り減衰振動（gap_N₅=6·gap_N₆+gap_clip+tang/m² は恒等式で m=10⁷ ではクリップ項が支配的）・δ₁·m³(8×10⁶)=889.0473（予想 889.046079 と4桁一致・差+0.0012）・tangent/m²=1.55e-6→0・N₅/m² の[10⁵,10⁷]極値は不変 [1.5430955@111891, 1.5435455@223965]（極値は[10⁵,3×10⁵]に集中）・検証: K2052 出版11点厳密一致（交叉言語・clip(512000)=14,592,191,812 含む）+直接ループ参照4点厳密一致+K2208 N₆出版14点+κ*再計算一致（0.0556421121860）+2実行byte再現"
kind: proposition
status: verified-experiment
date: 2026-12-12
experiment: research/experiments/three-row-q5-window-fulltable-1655z-20261212/
topics: [rectangles, asymptotics, number-theory, verification, algorithms, maximal-safe, variants]
aliases: [q5 full table machine, clip exact decomposition, N5 window method, クリップ厳密分解]
relations:
- type: extends
  target: K2052
  note: "次課題（N₅ 全点表・κ* 予想の大規模検証）を実行。unified clip_count の2区間が鏡像 z↔M2−z で互いに写ることから clip_count は常に偶数で小領域は m 非依存（2⌊(U−V)/2⌋）・大領域は cL = m−(U+V+δ)/2 の直線式 — Lemma C（|ε|≤2）の誤差項なし恒等式版。K2052 出版11点（n6c/tangent/clip/n5）を交叉言語で厳密再現・κ* 積分も再計算一致。"
- type: extends
  target: K2208
  note: "次課題4（N₅ 全点表）を実行。N₆ 全点表機械（hist→S→N₆）をそのまま組み込み・K2208 出版値14点（N₆(1000001) 含む）を再現。gap_N₅ = 6·gap_N₆ + gap_clip + tang/m² の恒等式で K2209 の N₆ 振動解析と接続: m=10⁷ ではクリップ項（−1.91e-5）が 6·gap_N₆（+4.66e-6）を支配。"
- type: depends_on
  target: K2043
  note: "完全パラメータ化 (Y,d)（d·e=Y²+4・U=X+Y・V=(e+d)/2・U−V=Y−d）と円構造定理（N₅ = N₅c + 6N₆c・N₅c = 接線+クリップ）をそのまま使用。クリップ窓は U+V ≤ 2X−2（Y 上端 A2）と U ≤ X（上端 A）の和集合。"
- type: related
  target: K2051
  note: "等分布予想の定数プログラム（N₅/m² → 3c*+κ* ≈ 1.5434828・δ₁·m³ → 889.046）を 10⁷ で検証: gap −1.29e-5・889.0473@8×10⁶（4桁一致）。N₅/m² は予想極限の周りを減衰振動（m=250000・4×10⁶・8×10⁶ で正）— 予想は未解決のまま経験的支持を強化。"
- type: related
  target: K2209
  note: "N₅/m² の減衰振動は N₆/m² のそれ（K2209 で符号反転を観測）と恒等式 gap_N₅ = 6·gap_N₆ + gap_clip + tang/m² で接続。両者の揺れ減衰則（γ ≈ 1/2 か）の比較は次課題。"
artifacts:
- path: research/experiments/three-row-q5-window-fulltable-1655z-20261212/README.md
  role: proof
  note: 厳密分解の導出・検証スタック・主結果表・エピステミック状態
- path: research/experiments/three-row-q5-window-fulltable-1655z-20261212/scripts/q5_window_supply.js
  role: code
  note: 主計算（クリップ分解スイープ・全点 N₅・K2052 stats() 直接ループ参照内蔵・検証・積分・解析）
- path: research/experiments/three-row-q5-window-fulltable-1655z-20261212/output/q5_window_1e6.json
  role: data
  note: X=10⁶ 全点表（K2052 11点検証・系列16点・解析）
- path: research/experiments/three-row-q5-window-fulltable-1655z-20261212/output/q5_window_1e7.json
  role: data
  note: X=10⁷ 全点表（10⁷ 延長点を含む系列20点・解析）
scope: >-
  本項の数表・検証は決定的有限計算（10⁶・10⁷ の2実行・全検証 PASS・
  elapsed_ms を除き byte 再現）。クリップ厳密分解は恒等式（鏡像対称性による
  短い紙証明 + 直接ループ参照実装との4点厳密一致 + K2052 出版11点厳密一致
  で機械検証）。κ*・3c*+κ*・δ₁·m³ → 889.046 は未解決の予想のまま
  （K2051 等分布予想と同一の仮定・Hooley 型）・本項は経験的支持のみ提供。
  N₅ の全点保証範囲は m ≤ X。11×11 空盤の game-theoretic 値とは無関係。
  verdicts 不消費。
---

## 手法（K2208 次課題4 の実行・クリップ計数の厳密分解）

K2052 の unified clip_count は2区間 I₁ = [max(U, M2−U+1), M2−V]・
I₂ = [V, min(M2−U, U−1)] の同一パリティ（z ≡ U mod 2）計数の和。
鏡像 z ↔ M2−z（M2 = 2(m−1) 偶数・全 z パリティ保存）が I₁ ↔ I₂ を互いに
写すので:

- **対称性補題**: clip_count は常に偶数。
- **小領域 U ≤ m−1**: I₁ は鏡像で [V, U−1] に落ち
  **clip_count = 2⌊(U−V)/2⌋（m 非依存・全区間 m ≥ U+1 で定数）**。
- **大領域 m ≤ U**: 両区間とも同一計数
  **clip_count = 2(m − (U+V+δ)/2)・δ = (U−V) mod 2・有効条件 U+V+δ ≤ 2m−2**。

K2052 Lemma C の model（(U−V) と 2m−2−U−V）との差は δ ∈ {0,1} と
2−δ ∈ {1,2} — いずれも |ε| ≤ 2 の内側だが本分解は誤差項なし。

全点化: 小領域項 = c₀ = ⌊(U−V)/2⌋ の U バケット prefix（O(1)/m）・
大領域項 = イベント駆動スイープ（enter m_e = ceil((U+V+2+δ)/2)・
leave m = U+1・集計は cnt·m − Σ(U+V+δ)/2 の2変数のみ）。
N₆ は K2208 窓計数・接線は Pell 族増分更新。

**全 N₅(m)（m ≤ X）を O(X·polylog) で生成**: X = 10⁶ で 1.1 秒・
X = 10⁷ で 5.9 秒・クリップ窓テンプレート 275,795（10⁶）/ 2,757,745（10⁷）。
K2052 per-m 機械の全点化は O(X²) で実用不可 → ~10⁶ 倍の高速化。

## 検証スタック（全 PASS・README に詳細）

1. K2052 出版値 11 点厳密一致（交叉言語・clip(512000) = 14,592,191,812・
   N₅(512000) = 404,588,103,716 含む）。
2. 直接ループ参照（K2052 stats() 忠実移植・per-template unified
   clip_count）が m = 500, 2000, 8000, 50000 でスイープと厳密一致。
3. K2208 N₆ 出版値 14 点。
4. δ₁ 2公式（N₅·C₁²·C₂·m³/C₄³ ≡ 576·N₅/(m−1)²）。
5. κ* 再計算一致（0.0556421121860・積分はスクリプト内で再実装）。
6. 決定性（10⁶・10⁷ とも2実行 byte 再現・elapsed_ms 除く）。

開発中バグ: leave イベントの w を enter 用配列から誤整列で読む
（clip(500) が 14,024 → 213,654,836 に爆発）→ K2052 ピンが即座に検出・
enter/leave 独立 w 配列で修正。

## 主結果

- **N₅/m²(10⁷) = 1.5434698・予想 3c*+κ* = 1.5434828 との差 −1.29e-5**
  （10⁶ の −4.08e-5 から 3.2 分の1）。
- **減衰振動**: N₅/m² は m = 250000（+7.4e-6）・4×10⁶（+9.7e-6）・
  8×10⁶（+1.69e-6）で予想極限を上回る — K2209 の N₆/m² と同型。
  恒等式 gap_N₅ = 6·gap_N₆ + gap_clip + tang/m²（m=10⁷:
  4.66e-6 − 1.91e-5 + 1.55e-6 = −1.29e-5 ✓）で K2209 解析と接続。
- **δ₁·m³(8×10⁶) = 889.0473（予想 889.046079・差 +0.0012・4桁一致）**。
  系列 872.3 (m=500) → 889.05・889.02〜889.06 の振動。
- tangent/m² = 1.55e-6 (m=10⁷) → 0 ✓。
- N₅/m² の [10⁵, 10⁷] 極値は不変: [1.5430955@111891, 1.5435455@223965]
  （極値は [10⁵, 3×10⁵] に集中・[3×10⁵, 10⁷] に新極値なし）。
- clip/m² dev(κ*): ±1e-4 (2.5×10⁵) → ±2e-5 (10⁷) と減衰。

## エピステミック状態

決定的有限計算・全検証 PASS。κ*・3c*+κ*・889.046 は未解決予想のまま。
本項は K2051/K2052 定数プログラムへの経験的支持（gap −1.29e-5・
889.046 4桁一致・減衰振動の可視化）を強化するのみ。
N₅ 全点保証範囲は m ≤ X。11×11 空盤は UNKNOWN のまま。verdicts 不消費。
