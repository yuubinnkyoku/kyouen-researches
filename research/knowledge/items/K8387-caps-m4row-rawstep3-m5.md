---
id: K8387
title: "CAPS クロス除数問題 m=5 行: Theorem RAW-STEP-3-M5 (予想 RAW-STEP-3 の M=5 スライス全称証明 s₃ > 9s₂・全 v ≥ 2・全 c ∈ [0,v]・a = 6v−c+6・一般 M 閉形式から構築した Ψ₂/Ψ₃ 象限 Newton 証明書 e₀=1 + ストリップ c=v + M 非依存 Δ の象限証明書 e₀=0 + V-MONO deg-29 証明書・一様鋭意達成定数 margin ≥ 24416913/12848650 (等号は (2,2) のみ)・スライス全域清浄・真の行0エントリ恒等式 d₉(0) = s₃−9s₂+36s₁−84s₀ の独立 divided-difference 検証 + K8384-G7 erratum) — 予想 RAW-STEP-3 が M ∈ {0,1,2,3,4,5} で完全解決"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m5-row, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, d-p-3, closed-forms, general-m-closed-form, r-monotonicity, v-monotonicity, quadrant-coordinates, strip-certificates, 2d-newton-certificates, 1d-newton-certificates, sharp-attained-constant, m-independent-comparison, row0-newton-entries, m5-slice, k8384-g7-erratum, rawstep3-m012345-complete]
relations:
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
  - research/experiments/caps-m4row-rawstep3-m5-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-m5-20270101/scripts/verify_rawstep3_m5.py
  - research/experiments/caps-m4row-rawstep3-m5-20270101/output/rawstep3_m5_verification.json
  - research/experiments/caps-m4row-rawstep3-m5-20270101/MANIFEST.sha256
scope: |
  K8384 (RAW-STEP-3-M4) に続き、**M=5 スライスを全称証明**した。
  M=5 は K8380 センサスの未網羅帯域 (M ∈ {0..4,7} のみ網羅) で
  **初の完全な結果**。記号は K8365/K8384 と同一 (s_u =
  NumL_a(a, M+1+u, v)・M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・
  c = v−r・M=5 では t = 6+u・w = (M−2)v+r−u = 4v−c−u)。

  **定理 RAW-STEP-3-M5 (全称・M = 5・全 v ≥ 2・全 c ∈ [0,v]・
  a = 6v−c+6 ∈ [5v+6, 6v+6])**: s₃ > 9s₂。さらに**一様鋭意達成
  定数**つき: margin := s₃/(9s₂) ≥ **24416913/12848650**
  (≈ 1.90035)、すなわち s₃/s₂ ≥ 219752217/12848650、**等号成立は
  (v,c) = (2,2) (盤面 a=16) のみ**。K8380〜K8384 (M=0..4) と合わせ、
  **予想 RAW-STEP-3 は M ∈ {0,1,2,3,4,5} で完全解決** (M=6 は
  K8388・M ≥ 7 は K8380 センサスのみ)。

  **スライスは全域清浄** (M=4・K8384 と同じく反例ゼロ・a 閾値なし・
  境界盤面なし・最小 a = 16 はアンカー盤面そのもの)。

  証明チェーン (全ステップ機械検証・厳密 Fraction・閉形式は K8384
  scope 記録の一般 M 閉形式から M=5 特化で構築):
  (P1) 閉形式: s₂ = (8v)!/(2v+c+2)!·Ψ₂・s₃ = (9v)!/(3v+c+3)!·Ψ₃
  (Ψ_u = [(tv+1)..(tv+t−4)]·[4Q₄+2(t−1)t·Q₃+t·w·R₃]
  − [2(uv+c−M)+(t−1)t]·[(uv+c−M+1)..(uv+c+u)]・t = 8/9・
  w = (M−1)v−c−u = 4v−c−u)。v ∈ [2,40] 全 c + スポット
  v ∈ {60,80,100} で生エンジンと恒等的に一致 (0 不一致)。
  (P2) margin 恒等式: margin(v,c) = (9v)!·(2v+c+2)!·Ψ₃ /
  (9·(8v)!·(3v+c+3)!·Ψ₂)。
  (P3) Ψ₂, Ψ₃ > 0: **象限座標 v = c+1+e** の 2D Newton 証明書
  (Ψ₂: 次数 8・全 45 非零 b ≥ 0・b₀₀ = 1045820160。Ψ₃: 次数 9・
  全 55 非零 b ≥ 0・b₀₀ = 29163214080) が c ≤ v−1 を、ストリップ
  c = v (v₀ = 2・次数 8/9・全 b ≥ 0・b₀ = 103611513600/
  5733206075520) が c = v を閉じる (被覆網羅・機械検査)。
  **オフセットは M=3/M=4 と同じ e₀ = 1 で停滞継続** (M=1: e₀=5・
  5本 → M=2: e₀=2・2本 → M=3/M=4/M=5: e₀=1・1本)。
  (P4) R-MONO (**比較多項式 Δ は M 非依存のまま**):
  margin(v,c+1) < margin(v,c) ⟺ Δ := (3v+c+4)·Ψ₃(v,c)·Ψ₂(v,c+1) −
  (2v+c+3)·Ψ₃(v,c+1)·Ψ₂(v,c) > 0。Δ の象限証明書は M=4 と同じく
  **offset-0 (v = c+e) で全非負** (次数 18・全 190 非零 b ≥ 0・
  b₀₀ = 175575859200・再構成厳密) で c ≤ v 全域 (定理に必要な
  c ∈ [0,v−1] より強い) を 1 枚で被覆・ストリップ不要。
  (P5) V-MONO: margin(v+1,v+1) > margin(v,v) ⟺ D_exact(v) :=
  NUM_X−DEN_X > 0 (コーナー比の厳密交叉乗法・NUM_X =
  (9v+1)..(9v+9)(3v+3)(3v+4)(3v+5)·Ψ₃(v+1,v+1)·Ψ₂(v,v)・
  DEN_X = (8v+1)..(8v+8)(4v+4)..(4v+7)·Ψ₃(v,v)·Ψ₂(v+1,v+1))。
  v₀ = 2 の 1D Newton 証明書は**全 30 係数非負** (次数 29・b₀ =
  16045096712752437817599790975077580800000)。⟹ V-MONO 全域狭義。
  (P6) FINAL: v ≥ 2 で margin(v,c) > margin(v,v) > … > margin(2,2)
  = 24416913/12848650 > 1 (等号は (2,2) のみ)。∎ 直接整数センサス
  (v ∈ [2,60] 全 c・スポット v ∈ {100,150,200}) でも全点
  12848650·s₃ ≥ 219752217·s₂ かつ s₃ > 9s₂・センサス最悪点は
  アンカー (2,2) と一致。

  **行0系 (G7・新結果)**: K8365 TAIL-BINOMIAL の行0エントリ
  D(M+1,3) = Σ_{u=0..3}(−1)^{3−u}C(M+4,M+1+u)·s_u により
  **d₉(0) = s₃−9s₂+36s₁−84s₀**。この恒等式を独立な割差
  (g = NumL/t^{(M+1)} の節点 M+1..M+4 における 3 階割差 × (M+4)!)
  と v ∈ [2,20] 全 c で恒等的に検証 (0 不一致)。**d₉(0) > 0 は
  無条件**に従属する: 本定理が s₃−9s₂ > 0 を与え、G-STEP 全称解決
  (K8367/K8368: s₁ > (M+2)s₀ = 7s₀) が 36s₁−84s₀ =
  12(3s₁−7s₀) > 0 を与えるため。d_{M+1}(0) = s₀ > 0 (BFP-ALL)・
  d_{M+2}(0) = s₁−7s₀ > 0 (G-STEP)・d_{M+3}(0) =
  s₂−8s₁+28s₀ > 0 (RAW-STEP-2 全 M 解決: K8373/K8374/K8377/
  K8378/K8379) と合わせ **M=5 盤面の行0は Newton 位数 3 まで
  無条件に正**。K8365 ROW-0-DOMINANCE (i) により**第 3 beyond 列
  D(p,3) は M ∈ {0..5} の全盤面で全行正値確定** (M=4 までは
  K8384 の G7 条件付き記録だったが、erratum (下記) により
  M=4 も無条件化・M=6 は K8388)。

  **K8384-G7 erratum**: K8384 の帰結 (G7) に記録された行0同定
  d₈(0) = s₃−8s₂+24s₁−40s₀ は誤り (正しくは d₈(0) =
  s₃−8s₂+28s₁−56s₀)。本キット G7 で M=4 盤面 v ∈ [2,12] 全 c に
  ついて (i) 真の恒等式が割差導出と一致・(ii) 旧記録多項式が
  **全盤面**で真の行0エントリと不一致・(iii) 真の d₈(0) > 0 を
  機械確認した (v ∈ [2,60] 全 c でも 0 違反・セッション内直接
  センサス)。K8384 item は本 commit で erratum 更新済み。

  **検証キット**: verify_rawstep3_m5.py・7 ゲート 23,287 チェック・
  0 失敗・ALL GATES PASS (決定論的・再実行で全数値完全一致・
  実行時間のみ変動 ~3 秒・標準ライブラリのみ・厳密 Fraction)。
  G1-REG 2,542 / G2-CF 1,740 / G3-POS 3,656 / G4-RMONO 3,302 /
  G5-VMONO 228 / G6-FINAL 7,123 / G7-CONSEQ 4,696。G1 は TAIL-5TERM
  一般 u 恒等式を v ∈ [2,25] 全 c で検査し、K8381/K8382/K8383/
  K8384 公刊値 6 点 (3645/5488・19679/13248・16478/16525・
  10234/15705・149591/140085・610559/417505) でエンジン接続・
  M ∈ {1,2,3,4} の閉形式交叉回帰 (t ≥ 4 の全 u)。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep3-m5-20270101/
  (README.md・scripts/verify_rawstep3_m5.py・output/
  rawstep3_m5_verification.json・MANIFEST.sha256): 7 ゲート
  23,287 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致・elapsed のみ変動)。G2 は一般 M 閉形式 (K8384 scope) から
  構築した s₂・s₃ を v ∈ [2,40] 全 c + スポット v ∈ {60,80,100} で
  生エンジンと恒等検証。G3 は Ψ₂・Ψ₃ の象限 2D 証明書 (b テーブル
  包除再導出・全非零係数 pinned・45/55 個・e₀ = 1)・ストリップ c=v
  各 1 本 (b リスト全 pinned・v₀ = 2)・被覆の網羅性を全点で機械検査・
  正値性グリッド。G4 は margin 恒等式・R-MONO 等価性 iff・Δ の
  offset-0 象限 (全 190 非零係数 pinned・全非負・b₀₀ =
  175575859200) 証明書・ステップ被覆機械検査・狭義 c 単調性グリッド。
  G5 はコーナー比恒等式・D_exact の 1D Newton 証明書 (次数 29・
  全 30 係数 pinned・v₀ = 2)・狭義 v 単調性グリッド・コーナー
  チェーン。G6 はアンカー 24416913/12848650 の厳密 Fraction・
  アセンブリ (v ∈ [2,80] 全 c)・strict-uniform (等号は (2,2) のみ)・
  一様整数形 12848650·s₃ ≥ 219752217·s₂ と直接 s₃ > 9s₂ の全域
  センサス (v ∈ [2,60] 全 c + スポット v ∈ {100,150,200})・センサス
  最悪点のアンカー一致。G7 はスライス清浄性・真の行0恒等式 d₉(0) =
  s₃−9s₂+36s₁−84s₀ の独立割差検証 (v ∈ [2,20] 全 c)・行0正値性
  (位数 0..3) と G-STEP bracket のセンサス (v ∈ [2,40] 全 c)・
  K8384-G7 erratum の数値確認 (M=4・全盤面で旧記録多項式が真の行0
  エントリと不一致・真の d₈(0) > 0)。
---
