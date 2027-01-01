---
id: K8390
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-4-M5 (RAW-STEP-4 family の最初のスライス全称証明 s₄ > 10s₃・全 v ≥ 2・全 c ∈ [0,v]・a = 6v−c+6・一般 M 閉形式から構築した Ψ₃/Ψ₄ 象限 Newton 証明書 e₀=1 (停滞継続) + ストリップ c=v + Δ₄ の offset-0 単枚象限証明書 + D₄-exact deg-33 全 34 係数非負の 1D 証明書・一様鋭意達成定数 margin ≥ 10795325/10054023 ≈ 1.0737 (K8389 センサスの接戦 margin をそのまま確定・等号は (2,2) (a=16) のみ)・スライス全域清浄・真の行0位数4エントリ恒等式 d₁₀(0) = s₄−10s₃+45s₂−120s₁+210s₀ の独立割差検証 (節点 6..10・×10!)・d₁₀(0) > 0 が RAW-STEP-4-M5 + RAW-STEP-2-M5 (K8374) から無条件・**D(p,4) 第 4 beyond 列の全行正値が M=5 で無条件確定 (初の D(p,4) 結果)** — 予想 RAW-STEP-4-M≥5 の基底ケース確立"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep4, rawstep4-family, fourth-beyond-column, d-p-4, closed-forms, general-m-closed-form, r-monotonicity, v-monotonicity, quadrant-coordinates, strip-certificates, 2d-newton-certificates, 1d-newton-certificates, sharp-attained-constant, row0-newton-entries, m5-slice, conjecture-rawstep4-m5-base-case]
relations:
  - extends K8389
  - extends K8388
  - extends K8387
  - extends K8384
  - extends K8380
  - extends K8374
  - extends K8365
artifacts:
  - research/experiments/caps-m4row-rawstep4-m5-20270101/README.md
  - research/experiments/caps-m4row-rawstep4-m5-20270101/scripts/verify_rawstep4_m5.py
  - research/experiments/caps-m4row-rawstep4-m5-20270101/output/rawstep4_m5_verification.json
  - research/experiments/caps-m4row-rawstep4-m5-20270101/MANIFEST.sha256
scope: |
  同セッションの K8389 (RAW-STEP-4 ランドスケープ・センサス) で提示した
  **新予想 RAW-STEP-4-M≥5 の基底ケース M=5 を全称証明**した。記号は
  K8365/K8384/K8387 と同一 (s_u = NumL_a(a, M+1+u, v)・M=5 では
  a = 6v−c+6・t = 6+u)。**K8389 の警告「M=5 は margin 1.0737 と
  RAW-STEP-3 (≥1.90) より遥かに接戦で証明書の非負性余裕が小さい」は
  当たらなかった**: K8387/K8388 機械の構造は u=3→4 にそのまま拡張され、
  停滞・単枚被覆・全係数非負はすべて継続した。

  **定理 RAW-STEP-4-M5 (全称・M = 5・全 v ≥ 2・全 c ∈ [0,v]・
  a = 6v−c+6 ∈ [6v+6, 7v+6])**: s₄ > 10s₃。さらに**一様鋭意達成
  定数**つき: margin := s₄/(10s₃) ≥ **10795325/10054023** (≈ 1.07373)、
  すなわち s₄/s₃ ≥ 107953250/10054023、**等号成立は (v,c) = (2,2)
  (盤面 a=16) のみ**。スライスは全域清浄 (反例ゼロ・a 閾値なし・
  最小 a = 16 はアンカー盤面そのもの)。K8389 センサスの S3_clean_M5
  最悪 margin と厳密に一致。

  証明チェーン (全ステップ機械検証・厳密 Fraction・閉形式は K8384
  scope 記録の一般 M 閉形式から u=4 (t = 10) で構築):
  (P1) 閉形式: s₃ = (9v)!/(3v+c+3)!·Ψ₃・s₄ = (10v)!/(4v+c+4)!·Ψ₄。
  v ∈ [2,40] 全 c + スポット v ∈ {60,80,100} で生エンジンと恒等的に
  一致 (0 不一致)。
  (P2) margin 恒等式: margin(v,c) = (10v)!·(3v+c+3)!·Ψ₄ /
  (10·(9v)!·(4v+c+4)!·Ψ₃)。
  (P3) Ψ₃, Ψ₄ > 0: **象限座標 v = c+1+e** の 2D Newton 証明書
  (Ψ₃: 次数 9・全 55 非零 b ≥ 0・b₀₀ = 29163214080。Ψ₄: 次数 10・
  全 66 非零 b ≥ 0・b₀₀ = 863480217600) が c ≤ v−1 を、ストリップ
  c = v (v₀ = 2・次数 9/10・全 b ≥ 0・b₀ = 5733206075520/
  353803754304000) が c = v を閉じる (被覆網羅・機械検査)。
  **オフセットは e₀ = 1 に停滞継続** (RAW-STEP-3 M=3〜M=6 と同じ)。
  **Ψ₃ の証明書は公開済み K8387 ピンと恒等** (G1 で横断検証)。
  (P4) R-MONO (Δ₄ は RAW-STEP-3 の Δ と同じ u-シフト構造):
  Δ₄ = (4v+c+5)·Ψ₄(v,c)·Ψ₃(v,c+1) − (3v+c+4)·Ψ₄(v,c+1)·Ψ₃(v,c)
  について margin(v,c+1) < margin(v,c) ⟺ Δ₄ > 0。**offset-0
  (v = c+e) 象限で全非負** (次数 20・全 231 非零 b ≥ 0・b₀₀ =
  26336378880000) で c ≤ v の全ステップを 1 枚で被覆・ストリップ
  不要 (K8387/K8388 と同じ強い形)。b₀₀ > 0 により象限上いたる所
  狭義正。
  (P5) V-MONO: margin(v+1,v+1) > margin(v,v) ⟺ D₄-exact(v) > 0。
  コーナー比恒等式は NUM = Π_{k=1..10}(10v+k)·Π_{k=4..7}(4v+k)·
  Ψ₄(v+1,v+1)·Ψ₃(v,v)、DEN = Π_{k=1..9}(9v+k)·Π_{k=5..9}(5v+k)·
  Ψ₄(v,v)·Ψ₃(v+1,v+1) (v ∈ [2,25] で 0 不一致)。v₀ = 2 の 1D
  Newton 証明書は**全 34 係数非負** (次数 33・b₀ =
  151666961655790878975538768315172121477120000000)。
  (P6) FINAL: margin(v,c) ≥ margin(v,v) ≥ margin(2,2)、等号は
  (2,2) のみ。直接センサス (v ∈ [2,60] 全 c + スポット
  v ∈ {100,150,200}): 10054023·s₄ ≥ 107953250·s₃ と s₄ > 10s₃ が
  全点で成立・センサス最悪点はアンカー (2,2)。

  **行0系と D(p,4) (G7)**: K8365 TAIL-BINOMIAL D(M+1,4) による真の
  行0位数4エントリ d₁₀(0) = s₄−10s₃+45s₂−120s₁+210s₀ を独立割差
  ルート (g(t) = NumL/t^{(M+1)} の節点 6..10 における 4 階割差 × 10!)
  と恒等検証 (v ∈ [2,20] 全 c・0 不一致)。**d₁₀(0) > 0 は無条件**:
  d₁₀(0) = (s₄−10s₃) + 15(3s₂−8s₁+14s₀) で、第1項は本定理から、
  第2項は RAW-STEP-2-M5 (K8374: s₂ > 8s₁) から 3s₂−8s₁+14s₀ >
  16s₁+14s₀ > 0。位数 0..3 も BFP-ALL + G-STEP (s₁ > 7s₀) +
  RAW-STEP-2-M5 + RAW-STEP-3-M5 (K8387) で無条件に正。よって
  **M=5 の全盤面で行0は Newton 位数 4 まで無条件に正 → K8365
  ROW-0-DOMINANCE(i) により第 4 beyond 列 D(p,4) の全行正値性が
  M=5 で無条件確定。これが D(p,4) に関する初の無条件結果**。

  **予想 RAW-STEP-4-M≥5 の状況**: 基底ケース M=5 完成。残り
  M ≥ 6 (K8389 センサス: M=6〜8 清浄・margin 1.3217/1.5934/1.8894
  で M=5 より余裕大・機械の直接拡張で解決見込み)。

  いつもの通り: check.py/build.py 未実行 (本セッションは PC 到達不可)・
  11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending
  scratch・WIN/LOSS adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep4-m5-20270101/
  (README.md・scripts/verify_rawstep4_m5.py・output/
  rawstep4_m5_verification.json・MANIFEST.sha256): 7 ゲート
  26,607 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致・elapsed のみ変動)・stdlib のみ・厳密整数/Fraction・
  fail-closed (~2.9 秒)。G1 は TAIL-5TERM 一般 u (u ∈ {0..4}) 恒等式・
  K8389 センサス接続 (M=0 反証盤面の厳密値 s₃ = 31774080・s₄ =
  124347000・M=5 最悪 margin 分数・M ∈ {1..4} の全 18 枚の境界盤面
  がすべて自スライスで違反することの再検証)・K8387 Ψ₃ ピンとの
  横断整合 (象限 b₀₀・ストリップ b₀)・クロス M 閉形式回帰
  (M ∈ {0..4}・u ∈ {..4})。G2 は閉形式の生エンジン恒等検証
  (v ∈ [2,40] 全 c + スポット)。G3 は Ψ₃・Ψ₄ の象限 2D 証明書
  (b テーブル包除再導出・全非零係数 pinned・55/66 個・e₀ = 1)・
  ストリップ c=v 各 1 本 (b リスト全 pinned・v₀ = 2)・被覆の網羅性
  を全点で機械検査。G4 は margin 恒等式・R-MONO 等価性 iff・Δ₄ の
  offset-0 象限 (全 231 非零係数 pinned・全非負・b₀₀ =
  26336378880000) 証明書・ステップ被覆機械検査・狭義 c 単調性
  グリッド。G5 はコーナー比恒等式・D₄-exact の 1D Newton 証明書
  (次数 33・全 34 係数 pinned・全非負)・狭義 v 単調性グリッド・
  コーナーチェーン。G6 はアンカー 10795325/10054023 の厳密
  Fraction・アセンブリ (v ∈ [2,80] 全 c)・strict-uniform・一様整数形
  10054023·s₄ ≥ 107953250·s₃ と直接 s₄ > 10s₃ の全域センサス
  (v ∈ [2,60] 全 c + スポット v ∈ {100,150,200})・センサス最悪点の
  アンカー一致。G7 はスライス清浄性・真の行0位数4恒等式 d₁₀(0) の
  独立割差検証 (v ∈ [2,20] 全 c)・行0正値性 (位数 0..4) と
  RAW-STEP-2-M5 bracket・G-STEP bracket のセンサス
  (v ∈ [2,40] 全 c)。
