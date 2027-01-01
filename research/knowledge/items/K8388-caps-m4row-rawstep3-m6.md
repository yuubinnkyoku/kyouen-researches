---
id: K8388
title: "CAPS クロス除数問題 m=6 行: Theorem RAW-STEP-3-M6 (予想 RAW-STEP-3 の M=6 スライス全称証明 s₃ > 10s₂・全 v ≥ 2・全 c ∈ [0,v]・a = 7v−c+7・一般 M 閉形式から構築した Ψ₂/Ψ₃ 象限 Newton 証明書 e₀=1 + ストリップ c=v + M 非依存 Δ の象限証明書 e₀=0 + V-MONO deg-32 証明書・一様鋭意達成定数 margin ≥ 73445564/30731139 (等号は (2,2) のみ)・スライス全域清浄・真の行0エントリ恒等式 d₁₀(0) = s₃−10s₂+45s₁−120s₀ の独立 divided-difference 検証) — 予想 RAW-STEP-3 が M ∈ {0,1,2,3,4,5,6} で完全解決・D(p,3) 全行正値が M ∈ {0..6} で無条件確定"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m6-row, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, d-p-3, closed-forms, general-m-closed-form, r-monotonicity, v-monotonicity, quadrant-coordinates, strip-certificates, 2d-newton-certificates, 1d-newton-certificates, sharp-attained-constant, m-independent-comparison, row0-newton-entries, m6-slice, rawstep3-m0123456-complete]
relations:
  - extends K8387
  - extends K8384
  - extends K8383
  - extends K8382
  - extends K8381
  - extends K8380
  - extends K8377
  - extends K8374
  - extends K8368
  - extends K8367
  - extends K8365
artifacts:
  - research/experiments/caps-m4row-rawstep3-m6-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-m6-20270101/scripts/verify_rawstep3_m6.py
  - research/experiments/caps-m4row-rawstep3-m6-20270101/output/rawstep3_m6_verification.json
  - research/experiments/caps-m4row-rawstep3-m6-20270101/MANIFEST.sha256
scope: |
  K8387 (RAW-STEP-3-M5) に続き、**M=6 スライスを全称証明**した。
  M=6 も K8380 センサスの未網羅帯域で**初の完全な結果**。記号は
  K8365/K8384/K8387 と同一 (s_u = NumL_a(a, M+1+u, v)・M =
  ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・c = v−r・M=6 では t = 7+u・
  w = (M−2)v+r−u = 5v−c−u)。

  **定理 RAW-STEP-3-M6 (全称・M = 6・全 v ≥ 2・全 c ∈ [0,v]・
  a = 7v−c+7 ∈ [6v+7, 7v+7])**: s₃ > 10s₂。さらに**一様鋭意達成
  定数**つき: margin := s₃/(10s₂) ≥ **73445564/30731139**
  (≈ 2.38994)、すなわち s₃/s₂ ≥ 734455640/30731139、**等号成立は
  (v,c) = (2,2) (盤面 a=19) のみ**。K8380〜K8384 + K8387 と合わせ、
  **予想 RAW-STEP-3 は M ∈ {0,1,2,3,4,5,6} で完全解決** (M ≥ 7 は
  K8380 センサスのみ: M=7 v ∈ [2,8] 清浄・一般 M ≥ 8 未着手)。

  **スライスは全域清浄** (M=4/M=5 と同じく反例ゼロ・a 閾値なし・
  境界盤面なし・最小 a = 19 はアンカー盤面そのもの)。

  証明チェーン (全ステップ機械検証・厳密 Fraction・閉形式は K8384
  scope 記録の一般 M 閉形式から M=6 特化で構築):
  (P1) 閉形式: s₂ = (9v)!/(2v+c+2)!·Ψ₂・s₃ = (10v)!/(3v+c+3)!·Ψ₃
  (t = 9/10・w = (M−1)v−c−u = 5v−c−u)。v ∈ [2,40] 全 c + スポット
  v ∈ {60,80,100} で生エンジンと恒等的に一致 (0 不一致)。
  (P2) margin 恒等式: margin(v,c) = (10v)!·(2v+c+2)!·Ψ₃ /
  (10·(9v)!·(3v+c+3)!·Ψ₂)。
  (P3) Ψ₂, Ψ₃ > 0: **象限座標 v = c+1+e** の 2D Newton 証明書
  (Ψ₂: 次数 9・全 55 非零 b ≥ 0・b₀₀ = 46806439680。Ψ₃: 次数 10・
  全 66 非零 b ≥ 0・b₀₀ = 1533922790400) が c ≤ v−1 を、ストリップ
  c = v (v₀ = 2・次数 9/10・全 b ≥ 0・b₀ = 7434477146880/
  462901877222400) が c = v を閉じる (被覆網羅・機械検査)。
  **オフセットは M=3〜M=6 で e₀ = 1 に停滞継続**。
  (P4) R-MONO (**Δ は M 非依存のまま**): Δ の象限証明書は
  **offset-0 (v = c+e) で全非負** (次数 20・全 231 非零 b ≥ 0・
  b₀₀ = 15801827328000・再構成厳密) で c ≤ v 全域を 1 枚で被覆・
  ストリップ不要 (M=4/M=5 と同じ強い形)。
  (P5) V-MONO: margin(v+1,v+1) > margin(v,v) ⟺ D_exact(v) > 0。
  v₀ = 2 の 1D Newton 証明書は**全 33 係数非負** (次数 32・b₀ =
  8620998872266262537021915860249301483520000000)。⟹ V-MONO 全域
  狭義。
  (P6) FINAL: v ≥ 2 で margin(v,c) > margin(v,v) > … > margin(2,2)
  = 73445564/30731139 > 1 (等号は (2,2) のみ)。∎ 直接整数センサス
  (v ∈ [2,60] 全 c・スポット v ∈ {100,150,200}) でも全点
  30731139·s₃ ≥ 734455640·s₂ かつ s₃ > 10s₂・センサス最悪点は
  アンカー (2,2) と一致。

  **行0系 (G7)**: K8365 TAIL-BINOMIAL の行0エントリ D(M+1,3) により
  **d₁₀(0) = s₃−10s₂+45s₁−120s₀**。独立割差導出 (g = NumL/
  t^{(M+1)} の節点 M+1..M+4 における 3 階割差 × (M+4)!) と
  v ∈ [2,20] 全 c で恒等的に検証 (0 不一致)。**d₁₀(0) > 0 は無条件**
  に従属: 本定理が s₃−10s₂ > 0 を与え、G-STEP (K8367/K8368:
  s₁ > (M+2)s₀ = 8s₀) が 45s₁−120s₀ = 15(3s₁−8s₀) > 0 を与える。
  d_{M+1}(0) = s₀ > 0 (BFP-ALL)・d_{M+2}(0) = s₁−8s₀ > 0 (G-STEP)・
  d_{M+3}(0) = s₂−9s₁+36s₀ > 0 (RAW-STEP-2 全 M 解決) と合わせ
  **M=6 盤面の行0も Newton 位数 3 まで無条件に正**。

  **系 (D(p,3) 全行正値・M ∈ {0..6} 無条件確定)**: K8365
  ROW-0-DOMINANCE (i) により、行0が Newton 位数 3 まで正ならば第 3
  beyond 列は全行正。M ∈ {0..6} の全スライスで RAW-STEP-3 が解決済み
  (K8380〜K8384・K8387・本項) であり、G-STEP (全称解決)・RAW-STEP-2
  (全称解決)・BFP-ALL も同様に全称版が存在するため、**M ∈ {0..6} の
  全盤面 (すなわち ⌊(a−1)/(v+1)⌋ ≤ 6 を満たす全 (v,a)) で第 3
  beyond 列 D(p,3) の全行正値性が無条件に確定した**。M ≥ 7 は
  RAW-STEP-3 スライスが未解決のため条件付きのまま。

  **検証キット**: verify_rawstep3_m6.py・7 ゲート 23,411 チェック・
  0 失敗・ALL GATES PASS (決定論的・再実行で全数値完全一致・実行時間
  のみ変動 ~3.5 秒・標準ライブラリのみ・厳密 Fraction)。
  G1-REG 2,542 / G2-CF 1,740 / G3-POS 3,698 / G4-RMONO 3,384 /
  G5-VMONO 228 / G6-FINAL 7,123 / G7-CONSEQ 4,696。G1 の構成は
  K8387 と同一 (TAIL-5TERM 検査・公刊値 6 点エンジン接続・
  M ∈ {1,2,3,4} 閉形式交叉回帰)。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep3-m6-20270101/
  (README.md・scripts/verify_rawstep3_m6.py・output/
  rawstep3_m6_verification.json・MANIFEST.sha256): 7 ゲート
  23,411 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致・elapsed のみ変動)。G2 は一般 M 閉形式から構築した s₂・
  s₃ を v ∈ [2,40] 全 c + スポットで生エンジンと恒等検証。G3 は
  Ψ₂・Ψ₃ の象限 2D 証明書 (b テーブル包除再導出・全非零係数
  pinned・55/66 個・e₀ = 1)・ストリップ c=v 各 1 本 (b リスト全
  pinned・v₀ = 2)・被覆の網羅性を全点で機械検査。G4 は margin
  恒等式・R-MONO 等価性 iff・Δ の offset-0 象限 (全 231 非零係数
  pinned・全非負・b₀₀ = 15801827328000) 証明書・ステップ被覆機械
  検査・狭義 c 単調性グリッド。G5 はコーナー比恒等式・D_exact の
  1D Newton 証明書 (次数 32・全 33 係数 pinned・v₀ = 2)・狭義 v
  単調性グリッド・コーナーチェーン。G6 はアンカー 73445564/30731139
  の厳密 Fraction・アセンブリ (v ∈ [2,80] 全 c)・strict-uniform・
  一様整数形 30731139·s₃ ≥ 734455640·s₂ と直接 s₃ > 10s₂ の全域
  センサス (v ∈ [2,60] 全 c + スポット v ∈ {100,150,200})・センサス
  最悪点のアンカー一致。G7 はスライス清浄性・真の行0恒等式 d₁₀(0) =
  s₃−10s₂+45s₁−120s₀ の独立割差検証 (v ∈ [2,20] 全 c)・行0正値性
  (位数 0..3) と G-STEP bracket のセンサス (v ∈ [2,40] 全 c)・
  K8384-G7 erratum の数値確認 (K8387 と同一の M=4 ブロック)。
---
