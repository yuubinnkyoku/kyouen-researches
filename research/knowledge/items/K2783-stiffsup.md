---
id: K2783
title: "命題 剛性不等式 5 項評価の認証付き定数 L₁..L₅ = sup|R_k(D, parity)| [COMPUTED-certified]: K2763 次課題1（剛性不等式の明示定数化）の前半・K2782 次課題1の L = sup|R₅| を確定。m_hi·j = C_step·D+R/j+R₂/j²+R₃/j³+R₄/j⁴+R₅/j⁵+O(j⁻⁶)（K2778〜K2782・PROVED級）の係数 R..R₅ がすべて **D の多項式**（2〜6 次）であることを利用し、L_k = sup{|R_k(D,parity)|: D ∈ (c₀−chi0, c₀−chi0+1]} を厳密有理数（Fraction）Sturm 孤立化 + 端点厳密評価で認証付き確定。**全 L_k は D* = D_max = c₀−chi0+1（frac=0）・偶パリティで達成**（臨界点は支配しない・認証 bracket 幅 0）: **L₁ = 0.377549821690191960815904556851・L₂ = 0.727272172920942670682110324447・L₃ = 1.427398014898880803631286972446・L₄ = 2.842316625415119788606003863344・L₅ = 5.723522413023649186431258173545**（奇: 0.329402…/0.571727…/1.030516…/1.906472…/3.592644…）。K2778〜K2782 の引用値（0.3775・0.7272・1.43・2.85）がすべて認証付きで確定。**corrigendum**: K2782 次課題1の「L = sup|R₅| ≈ 11.7 at D=3.697 偶」は定義域外プローブ値（D ∈ (1.697, 2.697]）・定義域内の認証付き sup は L₅ = 5.7235…。**組立 5 項評価**: m_hi·j ≥ C_step·D−L₁/j−L₂/j²−L₃/j³−L₄/j⁴−L₅/j⁵−K₆/j⁶（全 frac・両パリティ・j ≥ j₀・K₆ = O(j⁻⁶) 剰余の一様定数・明示値は残件）。**margin 解析**: j ≥ 375 で C_step·D_min−Σ L_k/j^k = 0.125265408 ⟹ K₆ ≤ 3.484e14 まで許容・j ≥ 5013 で 2.003e21・経験的 |R₆| ≤ 10.43（census 18+random-j 12・R₆ 推定 [2.804, 10.430] で有界）⟹ 12 桁以上の余裕で「m_hi > 0 for all j ≥ 375・全 frac・両パリティ」は K₆ の明示定数化だけで確定する見通し。L_k の倍々構造（比率 1.93→2.01）から sup|R₆| ≈ 11-12 が外挿され経験値と整合。検証: mode A D-多項式組立 vs R_k_closed 10 ケース |diff| ≤ 6e-71 + 公表サンプル 10 件・mode B R₆ 推定 30 イベント有界・mode C Sturm 認証 sup + grid 20001 点交差検証 10 ケース・mode D 組立不等式・決定性 2 回 byte 一致（md5 4095e0fce0ee837ff31c9262538a01bc）。技術 lesson: S₆ 係数の手集計で lp·D2 の D² 係数（Lc3·D2/2）と lpp の D² 係数（Lc4·γ²/4）を誤った v1 を helper 多項式積演算で解消 — 係数の手集計は機械的な多項式演算に置き換える（K2782 §4 の符号バグ教訓と同型）"
kind: proposition
status: computed
aliases:
- stiffsup
- stiffness-inequality-5term
- certified-sup-constants
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2782
  note: 次課題1（剛性不等式の 5 項評価）の前半を解決: L = sup|R₅| = 5.7235… を認証付きで確定（K2782 記載の「≈11.7」は D=3.697 の定義域外プローブ値という corrigendum）。K₆ の明示定数は残件
- type: extends
  target: K2763
  note: 次課題1（剛性不等式の明示定数化）の前半: L₁..L₅ 認証付き確定・組立 5 項評価・j ≥ 375 で m_hi > 0 に必要な K₆ 上限 3.484e14 を確定。全称命題化には K₆ の明示導出が残る
- type: related
  target: K2778
  note: 「worst: D = 2.697・偶で R = −0.3775」が認証付きで確定（L₁ = 0.37755…・D_max・偶）。全 L_k が D_max・偶で達成される構造は K2778 の worst 観測の一般化
artifacts:
- path: research/experiments/stiffsup-1225z-20261221/README.md
  role: writeup
  note: 主結果・corrigendum・ファイル一覧・検証モード・エピステミック表
- path: research/experiments/stiffsup-1225z-20261221/PROOF.md
  role: proof
  note: §0 設定（D 定義域）・§1 D-多項式組立（v1 係数集計バグの技術 lesson）・§2 認証付き sup（Sturm 孤立化）・§3 R₆ 推定と組立不等式（margin 解析）・§4 エピステミック状態・§5 次課題
- path: research/experiments/stiffsup-1225z-20261221/stiff.py
  role: verification-script
  note: D-多項式組立 + 厳密有理数 Sturm 孤立化による認証付き sup 計算（mode A-D・決定的）
- path: research/experiments/stiffsup-1225z-20261221/engine6.py
  role: derivation-script
  note: K2782 kit と同一（依存・sha256 3b0ee808…）
- path: research/experiments/stiffsup-1225z-20261221/hhisixth.py
  role: verification-script
  note: K2782 kit と同一（依存・R_k_closed・census 機構・sha256 ca3f9d30…）
- path: research/experiments/stiffsup-1225z-20261221/outputs/stiff-run1.txt
  role: verification-output
  note: 全出力 run1（ALL MODES: ALL OK・md5 4095e0fce0ee837ff31c9262538a01bc）
- path: research/experiments/stiffsup-1225z-20261221/outputs/stiff-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
---

## 概要

K2763 次課題1（剛性不等式の明示定数化）の前半として、m_hi·j の
漸近展開係数 R..R₅（K2778〜K2782）がすべて D の多項式であることを
利用し、5 項評価の定数 L_k = sup|R_k(D, parity)| を定義域
D ∈ (c₀−chi0, c₀−chi0+1] で厳密有理数 Sturm 孤立化により認証付きで
確定した。組立 5 項評価と margin 解析により、残る本丸（O(j⁻⁶) 剰余
の明示定数 K₆）の許容上限を確定した。

## 主結果

    L_k = sup{|R_k(D, parity)|: D ∈ (c₀−chi0, c₀−chi0+1], parity}
    L₁ = 0.377549821690191960815904556851   (D_max, even)
    L₂ = 0.727272172920942670682110324447   (D_max, even)
    L₃ = 1.427398014898880803631286972446   (D_max, even)
    L₄ = 2.842316625415119788606003863344   (D_max, even)
    L₅ = 5.723522413023649186431258173545   (D_max, even)
    （奇: 0.329402…/0.571727…/1.030516…/1.906472…/3.592644…）

- 全 L_k は D* = D_max = c₀−chi0+1（frac=0）・偶パリティで達成。
  臨界点は支配しない（Sturm 孤立化で全臨界点を列挙・端点が最大）。
- 組立 5 項評価（全 frac・両パリティ・j ≥ j₀）:
  m_hi·j ≥ C_step·D − L₁/j − L₂/j² − L₃/j³ − L₄/j⁴ − L₅/j⁵ − K₆/j⁶
  （K₆ = O(j⁻⁶) 剰余の一様定数・存在は PROVED級枠組みで保証・
  明示値は残件）。
- margin 解析: j ≥ 375 で C_step·D_min − Σ L_k/j^k = 0.125265408
  ⟹ K₆ ≤ 3.484e14 まで許容（j ≥ 5013 で 2.003e21）。
  経験的 R₆ 推定は [2.804, 10.430] で有界（census 18 + random-j 12）
  ⟹ 12 桁以上の余裕。
- corrigendum: K2782 次課題1の「L = sup|R₅| ≈ 11.7 at D=3.697 偶」は
  定義域外プローブ値。定義域内の認証付き sup は L₅ = 5.7235…。
- 構造観察: L_k 列の比率 1.93, 1.96, 1.99, 2.01（ほぼ倍々）から
  sup|R₆| ≈ 11-12 が外挿され、経験的上限 10.43 と整合。

## エピステミック状態

- L₁..L₅: **COMPUTED-certified**（K2778〜K2782 出版定数を所与とした
  上で、D-多項式組立は R_k_closed と 1e-71 一致・sup は厳密有理数
  Sturm 孤立化 + 端点厳密評価・認証 bracket 幅 0（端点達成）。
  真の超越定数との差は係数の 72 桁内部精度由来 ~1e-70）。
- 組立不等式の R_k ≥ −L_k（点別）: PROVED級（多項式の認証付き sup）。
  K₆ の明示値: 残件（全称命題化の本丸）。
- R₆ 推定値: COMPUTED。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。

## 次課題

1. **K₆ の明示定数化**（O(j⁻⁶) 剰余・K2763 次課題1の本丸）:
   T_hi 展開の Taylor 剰余・交点 x_hi の陰関数剰余・積分組立の
   剰余を明示定数で評価。「m_hi > 0 for all j ≥ 375・全 frac・
   両パリティ」が帰結する（許容上限 3.484e14・予想 K₆ = O(10²)）。
2. **R₆ の閉形式**（七次展開・K2782 次課題2）: L_k の倍々構造の
   sup|R₆| ≈ 11-12 外挿の確認も兼ねる。
   **進捗 (K2784・hhiseventh)**: クローズ。R₆ 閉形式
   （R₆ = −W−S₇・30 イベント検証 + mech7 二重導出）・
   L₆ = 11.62721969085399654180（D_max・偶・認証 bracket 幅 0）で
   倍々外挿が確定（L₅/L₆ 比 2.03）。6 項評価まで組立完了
   （j ≥ 5013 で margin +0.0509 → K₇ ≤ 4.05e24・残る未定は K₇ のみ）。
3. **h_lo 側の剛性評価**（K2763 次課題2・cos 側のみ残り）。
