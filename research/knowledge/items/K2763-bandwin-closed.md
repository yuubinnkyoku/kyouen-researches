---
id: K2763
title: "命題 発火バンド窓定数 W_c・W_s の閉形式と band 定量法則 [PROVED級導出+60桁検証]: 発火 ⟺ ε·j ∈ (γ−w, γ) の窓定数が **W_c = 49π/(256S) = 0.66066124622979704503664995822387555618469560668009…**（c 側・偶 K_lo′）・**W_s = 9π/(256S) = (9/49)W_c = 0.12134594318506476337407856375540571440127062163512…**（s 側・奇）に確定（K2759 次課題4・K2761 次課題2を解決）。導出: C_step := lim j·s₁ = 2τS/α* = 8τ²S/π = 0.07439578859306267685…（T_lo の交点での傾き）と 1−cos(au/4) ≈ a²τ²/(32j²)（u = (τ/j)(1−β_u/j)・β_u = (c₀+1/4−frac)/α*）から W_a = a²π/(256S)（a² 倍数則・a=7 偶/a=3 奇）。band 端点 γ−W_c = 0.27923964114560484…・γ−W_s = 0.81855494419033712…。**対数則定数 (W_c+W_s)/2 = 29π/(256S) = 0.39100359470743090…**（K2759 の 0.39 の正体）。**h_hi margin 則**: margin_hi·j ≥ C_step·(c₀−chi0) = 0.12627740670271665067…（chi0 = α*+1 厳密・DD min margin 6.316e-9×2×10⁷ = 0.1263 ✓・h_hi 側は漸近的に常に発火）。**band 定量恒等式**: εj < γ 枝で m_lo = (C_step/j²)(εj−γ+ρ(j)+d₂/j)(1+O(1/j))（発火4件+near-miss全件で ratio → +1.000000）・εj > γ 枝は深部非発火則 m_lo·j/C_step → −1（27件で → −1.000000）。**Λ 閉形式**: ρ(j) = W(1+Λ(frac)/j+O(j⁻²))・Λ(frac) = −2(c₀+1/4−frac)/α*+H′(c₀+1/2−frac)/C_step（18イベント全件で pred=meas・frac依存まで一致・残差 +3.10/j² [COMPUTED]）。60桁 ground truth: 候補ルート 42 件（εj<2.5・j≤2×10⁷）で band 分類 42/42 一致・fires {375, 5013, 52404, 2781506} が DD スキャンと完全一致（独立再計算）・K2759 §4 corrigendum（ε·j(12404542) の float 0.370 → 60桁 0.291001・band 結論は不変）。"
kind: proposition
status: computed
aliases:
- bandwin-closed
- fire-band-window-constants
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2759
  note: 次課題4（発火バンドの厳密命題化・窓定数 w_c・w_s の閉形式化）を解決。対数則定数 0.39 = 29π/(256S)・band 端点 0.282/0.819 の正体確定。§4 float 値 ε·j(12404542)=0.370 の corrigendum（60桁 0.291001）
- type: extends
  target: K2761
  note: 次課題2（窓定数の閉形式化）を解決。γ（K2761）・d₂（K2762）と組み合わせて band 端点 edge_lo = γ−ρ−d₂/j・edge_hi = γ−d₂/j が閉形式で揃った
- type: related
  target: K2760
  note: badpin census の 18 イベントが per-event 検証（mode 1）の入力。h_lo margin は census 記録値と完全一致
- type: related
  target: K2756
  note: 追補2 の一次定数系（τ・α*・S・c₀・chi0）が C_step・W_c・W_s・h_hi 則の構成要素として全て閉形式に乗る
- type: related
  target: K2758
  note: 対数則の経験定数 0.21〜0.24（小 j）と 0.39（漸近）の関係が閉形式で確定し、スキャン 10⁸ の予測精密化が可能に
artifacts:
- path: research/experiments/bandwin-0630z-20261221/README.md
  role: writeup
  note: 主結果7件・ファイル一覧・再現手順・エピステミック表
- path: research/experiments/bandwin-0630z-20261221/PROOF.md
  role: proof
  note: §0設定・§1 C_step・§2 W_c/W_s（a²倍数則）・§3 band端点と対数則・§4 h_hi margin則・§5 定量恒等式と深部非発火則・§6 Λ閉形式・§7検証・§8エピステミック状態・§9次課題
- path: research/experiments/bandwin-0630z-20261221/bandwin.py
  role: verification-script
  note: 60 桁 Decimal による導出・検証スクリプト（mode 1: 18イベント per-event・mode 2: 42候補全件・決定的）
- path: research/experiments/bandwin-0630z-20261221/outputs/bandwin-run1.txt
  role: verification-output
  note: 全出力 run1（md5 9c62b90eae1c5574769de2488da1e27f）
- path: research/experiments/bandwin-0630z-20261221/outputs/bandwin-run2.txt
  role: verification-output
  note: run2（run1 と byte 一致・決定性）
---

## 概要

K2759 §4 の発火バンド理論「発火 ⟺ ε·j ∈ (γ−w, γ)」の経験定数
（γ ≈ 0.9399・w_c·j ≈ 0.658・w_s·j ≈ 0.121・対数則 0.39）のうち、
γ は K2761 で閉形式化済みだった残りの窓定数をすべて閉形式で確定し、
60 桁 ground truth で 42/42 候補の band 分類を検証した。
あわせて h_hi 側 margin の漸近下界、m_lo の定量恒等式（発火と
near-miss を同一の式に乗せる）、ρ(j) の 1 次補正 Λ(frac) の閉形式を導出した。

## 主結果

    C_step = 2τS/α* = 8τ²S/π = 0.07439578859306267685337481759287334063615686874698…
    W_c = 49π/(256S) = 0.66066124622979704503664995822387555618469560668009…
    W_s =  9π/(256S) = (9/49)W_c = 0.12134594318506476337407856375540571440127062163512…
    対数則定数 (W_c+W_s)/2 = 29π/(256S) = 0.39100359470743090420536426098964063529298311415760…
    band 端点: (γ−W_c, γ) = (0.27923964114560484129…, 0.93990088737540188…)   [偶]
               (γ−W_s, γ) = (0.81855494419033712295…, 0.93990088737540188…)   [奇]
    h_hi margin 則: margin_hi·j ≥ C_step·(c₀−chi0) = 0.12627740670271665067423002503312981354461638503200…
    定量恒等式（εj < γ）: m_lo = (C_step/j²)·(εj−γ+ρ(j)+d₂/j)·(1+O(1/j))
    深部非発火則（εj > γ）: m_lo·j/C_step → −1
    Λ(frac) = −2(c₀+1/4−frac)/α* + H′(c₀+1/2−frac)/C_step,  ρ(j) = W(1+Λ/j+O(j⁻²))

一般則: a 次モードの窓定数は W_a = a²π/(256S)（a² 倍数則）。

## エピステミック状態

- C_step・W_c・W_s・対数則定数・band 端点・h_hi margin 則・定量恒等式・
  Λ 閉形式: PROVED級導出（明示的 j⁻¹ 展開・手証明可能）+ 60 桁 COMPUTED 検証
  （18 イベント per-event・42 候補全件・決定性 2 回 byte 一致）。
- band 分類 42/42・fires の DD スキャン一致・corrigendum: COMPUTED。
- 発火バンドの全称命題化（明示定数付き剛性不等式）: 残件（O(1/j) 剰余の
  明示化が必要）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. 剛性不等式の明示定数化（全称命題「εj ∈ (γ−W_c+ε₀/j, γ−d₂/j) ⟹ 発火」）。
2. Λ の 2 次残差 +3.10/j² の閉形式。
3. ~~h_hi 側 O(1/j) 補定数（−1.754 偶/−1.381 奇）の閉形式~~ → **クローズ**: K2778（hhiclosed 1115z）。Λ_hi = (γ_hi−γ)/D−1−κ·D−Φ/(C_step·D)（γ_hi = π/(4√(√2−1))・κ = (S+τ(√2−1))/(α*·S)・Φ = 2τ² 偶/τ²/2 奇・定数項 −1 は精確）。「−1.754 偶」は j=375 の j 有限値で、真の偶極限は −1.7619（corrigendum）。
4. 対数則の有限 j 積分予測の精密化（Λ・d₂ 込み・スキャン 10⁸ の事前予測）。
5. 発火 j の three-gap / inhomogeneous 近似構造（K2759 次課題5 と共有）。

## 追補（2026-12-21 1115z・hhiclosed）

次課題3（h_hi 側 O(1/j) 補定数の閉形式）は **K2778 でクローズ**。
rel_hi·j → Λ_hi(frac, parity) = (γ_hi−γ)/D − 1 − κ·D − Φ/(C_step·D)
（D = c₀−chi0+1−frac・κ = (S+τ(√2−1))/(α*·S)・Φ = 2τ² 偶/τ²/2 奇・定数項 −1 は精確）。
T_hi 側二次交差定数は **γ_hi = π/(2√2S) = π/(4√(√2−1))**、parity gap は
精確に −(3τ²/2)/(C_step·D)（frac→1 で −0.38128 = 観測 −0.381）。
**corrigendum**: 本項目が記録した「−1.754 偶」は j=375 の j 有限値
（frac 0.9984・O(1/j) 係数 ~+3.2/j）で、偶の真の極限は −1.7619
（j ≥ 5013 の偶イベントはすべて −1.761/−1.762 で矛盾しない）。
絶対形式 m_hi·j = C_step·D+R/j+O(j⁻²)
（R = C_step(γ_hi−γ−D)−H_hi_bb·D²/(2α*²)−Φ）は次課題1（剛性不等式の
明示定数化）の二項評価の素材になる。副産物: d2_hi = +γ_hi 候補 [COMPUTED]。

## 追補2（2026-12-21 1345z・stiffsup）

次課題1（剛性不等式の明示定数化）の前半が **K2783 で前進**。
m_hi·j 展開（K2778〜K2782）の係数 R..R₅ はすべて D の多項式なので、
L_k = sup|R_k(D, parity)| が定義域 D ∈ (c₀−chi0, c₀−chi0+1] で
厳密有理数 Sturm 孤立化により認証付きで確定した:
L₁ = 0.37755…・L₂ = 0.72727…・L₃ = 1.42740…・L₄ = 2.84232…・
L₅ = 5.72352…（すべて D_max = frac 0・偶で達成）。
組立 5 項評価 m_hi·j ≥ C_step·D−Σ L_k/j^k−K₆/j⁶ において
K₆（O(j⁻⁶) 剰余の明示定数）が残件で、j ≥ 375 では K₆ ≤ 3.484e14
まで許容（経験的 |R₆| ≤ 10.43）。K₆ の明示導出により
「m_hi > 0 for all j ≥ 375・全 frac・両パリティ」が帰結する。

## 追補3（2026-12-21 1400z・hhiseventh）

次課題1（剛性不等式の明示定数化）の sup 台帳が **K2784 で R₆ まで閉じた**。
R₆(D,parity) 閉形式（R₆ = −W−S₇・七次展開・30 イベント検証 +
独立機械的反転の二重導出）から
L₆ = sup|R₆| = 11.62721969085399654180…（D_max = frac 0・偶で達成・
L₁..L₅ と同じ達成点・認証 bracket 幅 0）が認証付きで確定。
組立 6 項評価 m_hi·j ≥ C_step·D−Σ_{k≤6} L_k/j^k−K₇/j⁷ において
残る未定は K₇（O(j⁻⁷) 剰余の明示定数）のみで、j ≥ 5013 では
K₇ ≤ 4.052e24 まで許容（経験的 |R₇| ≤ 21.21・30 イベント全負）。
j ≥ 375 では 6 項 margin は −0.8857 とまだ負（L₁/j 支配・
非自明化は j₀ ≈ 3000-5000）。
