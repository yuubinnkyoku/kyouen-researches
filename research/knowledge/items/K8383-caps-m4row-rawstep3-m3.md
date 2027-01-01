---
id: K8383
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-3-M3 (予想 RAW-STEP-3 の M=3 スライス全称証明 s₃ > 7s₂・全 v ≥ 2・全 c ∈ [0,v]・a = 4v−c+4・閉形式 s₂ = (6v)!/(2v+c+2)!·Ψ₂・s₃ = (7v)!/(3v+c+3)!·Ψ₃ + M 非依存 R-MONO 比較多項式 Δ = (3v+c+4)Ψ₃(v,c)Ψ₂(v,c+1) − (2v+c+3)Ψ₃(v,c+1)Ψ₂(v,c) の象限 Newton 証明書 (ストリップ不要) + V-MONO deg-23 証明書・一様鋭意達成定数 margin ≥ 149591/140085 (等号は (2,2) のみ)・スライス全域清浄) — 予想 RAW-STEP-3 が M ∈ {0,1,2,3} で完全解決"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, d-p-3, closed-forms, r-monotonicity, v-monotonicity, quadrant-coordinates, strip-certificates, 2d-newton-certificates, 1d-newton-certificates, sharp-attained-constant, m-independent-comparison, m3-slice, rawstep3-m0123-complete]
relations:
  - extends K8382
  - extends K8381
  - extends K8380
  - extends K8379
  - extends K8378
  - extends K8377
  - extends K8373
  - extends K8374
  - extends K8365
  - extends K8368
artifacts:
  - research/experiments/caps-m4row-rawstep3-m3-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-m3-20270101/scripts/verify_rawstep3_m3.py
  - research/experiments/caps-m4row-rawstep3-m3-20270101/output/rawstep3_m3_verification.json
  - research/experiments/caps-m4row-rawstep3-m3-20270101/MANIFEST.sha256
scope: |
  K8382 (RAW-STEP-3-M2) に続き、**M=3 スライスを全称証明**した。
  記号は K8365/K8368/K8373/K8377/K8378/K8379/K8380/K8381/K8382 と同一
  (s_u = NumL_a(a, M+1+u, v)・M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・
  c = v−r・TAIL-5TERM 分解・M=3 では t = 4+u・w = (M−2)v+r−u =
  2v−c−u)。

  **定理 RAW-STEP-3-M3 (全称・M = 3・全 v ≥ 2・全 c ∈ [0,v]・
  a = 4v−c+4 ∈ [3v+4, 4v+4])**: s₃ > 7s₂。さらに**一様鋭意達成定数**つき:
  margin := s₃/(7s₂) ≥ **149591/140085** (≈ 1.06786)、すなわち
  s₃/s₂ ≥ 1047137/140085、**等号成立は (v,c) = (2,2) (盤面 a=10) のみ**。
  K8380〜K8382 (M=0,1,2) と合わせ、**予想 RAW-STEP-3 は M ∈ {0,1,2,3}
  で完全解決**。

  **スライスは全域清浄**: M=1 には 3 枚・M=2 には 2 枚の反例があった
  のに対し、M=3 スライスには反例が 1 枚もない (最小 a = 3v+4 ≥ 10・
  a 閾値なし・境界盤面なし)。定理は M=3 スライス全体をカバーし、
  K8380 センサスの最悪点 (v,r,a) = (2,0,10) がそのままアンカー。

  証明チェーン (全ステップ機械検証・厳密 Fraction):
  (P1) 閉形式 (2 つとも新結果・追加分母なし):
  s₂ = (6v)!/(2v+c+2)!·Ψ₂、Ψ₂ = (6v+1)(6v+2)·Br₂ − (2v+c−2)(2v+c−1)
  (2v+c)(2v+c+1)(2v+c+2)(4v+2c+24)、Br₂ = 4(6v)(6v−1)(6v−2)(6v−3)
  + 60(6v)(6v−1)(6v−2) + 6(2v−c−2)(6v+5)(6v+4)(6v+3)。
  s₃ = (7v)!/(3v+c+3)!·Ψ₃、Ψ₃ = (7v+1)(7v+2)(7v+3)·Br₃ − (3v+c−2)
  ..(3v+c+3)(6v+2c+36)、Br₃ = 4(7v)(7v−1)(7v−2)(7v−3) + 84(7v)(7v−1)
  (7v−2) + 7(2v−c−3)(7v+6)(7v+5)(7v+4)。v ∈ [2,40] 全 c + スポットで
  生エンジンと恒等的に一致 (0 不一致)。
  (P2) margin 恒等式: margin(v,c) = (7v)!·(2v+c+2)!·Ψ₃ /
  (7·(6v)!·(3v+c+3)!·Ψ₂) (厳密代数・全グリッド点で検証)。
  (P3) Ψ₂, Ψ₃ > 0: **象限座標 v = c+1+e** の 2D Newton 証明書
  (Ψ₃: 全次数 7・全 36 非零 b ≥ 0・b₀₀ = 6441120。Ψ₂: 全次数 6・
  全 28 非零 b ≥ 0・b₀₀ = 483840) が c ≤ v−1 を、ストリップ c = v
  (v₀ = 2・次数 7/6・全 b ≥ 0・b₀ = 927924480/22821120) が c = v を
  閉じる (被覆網羅・機械検査)。象限オフセットは M=1 で v = c+5+e
  (ストリップ 5 本) → M=2 で v = c+2+e (2 本) → M=3 で v = c+1+e
  (1 本) と M の増大につれ c = v に接近。
  (P4) R-MONO (**比較多項式は M 非依用と判明**): margin(v,c+1) ≤
  margin(v,c) ⟺ Δ := (3v+c+4)·Ψ₃(v,c)·Ψ₂(v,c+1) − (2v+c+3)·
  Ψ₃(v,c+1)·Ψ₂(v,c) ≥ 0。階乗前置因子の c 依存は (2v+c+2)!/(3v+c+3)!
  のみで M を含まないため、線形係数 (3v+c+4)/(2v+c+3) は
  M ∈ {1,2,3} で共通。Δ > 0 は**象限証明書 1 枚だけ** (v = c+1+e・
  全次数 14・全 120 非零 b ≥ 0・b₀₀ = 12458722752000・再構成厳密)
  で全ステップ域 c ∈ [0, v−1] (v ≥ 2) を被覆 (**ストリップ不要**)。
  Δ ≥ b₀₀ > 0 より **R-MONO は全域で狭義**。
  (P5) V-MONO: margin(v+1,v+1) ≥ margin(v,v) ⟺ NUM_X ≥ DEN_X
  (コーナー比の厳密交叉乗法):
  NUM_X = (7v+1)..(7v+7)(3v+3)(3v+4)(3v+5)·Ψ₃(v+1,v+1)·Ψ₂(v,v)、
  DEN_X = (6v+1)..(6v+6)(4v+4)(4v+5)(4v+6)(4v+7)·Ψ₃(v,v)·
  Ψ₂(v+1,v+1)。D_exact := NUM_X − DEN_X の v₀ = 2 における 1D
  Newton 証明書は**全 24 係数非負** (次数 23・b₀ =
  97696032434931564026265600000)。⟹ **V-MONO も全域で狭義**・帰納で
  margin(v,v) ≥ margin(2,2) = **149591/140085 > 1** (等号は v = 2 のみ)。
  (P6) FINAL: v ≥ 2 で margin(v,c) > margin(v,v) ≥ margin(2,2)
  (c < v、等号は (2,2) のみ)。全証明書が v₀ = 2 (= 領域最初の行)
  から始まる。**一様定数 149591/140085 は鋭意かつ (2,2) で一意に
  達成**。∎ 直接整数センサス (v ∈ [2,60] 全 c・スポット
  v ∈ {100,150,200}) でも全点 s₃ > 7s₂ かつ 140085·s₃ ≥ 1047137·s₂
  を確認・センサス最悪点はアンカー (2,2) と一致 (K8380 センサスの
  最悪点 (2,0,10) 予測と一致)。

  **開発中に発見・修正した導出バグ 1 件 (記録として README に明記)**:
  初期の探索スクリプトが Δ を誤った線形係数 (4v+c+5)/(3v+c+4)
  (M=2 の係数を機械的に +1 したもの) で構築した。正しい比較多項式は
  M 非依存の (3v+c+4)/(2v+c+3)。キットの**全非零係数 pinned**
  方針が初回実行で即座に検出 (106 件の pinned 不一致)、正しい Δ の
  証明書を再生成 (こちらも全 b ≥ 0・b₀₀ = 12458722752000)、厳密
  ステップ比恒等式 + iff 検査が正しい多項式を確定した。K8381/K8382
  の erratum と同じ教訓クラス: 両辺がグリッドで常に一致する場合、
  「iff」検査だけでは誤った比較多項式を検出できない。厳密比恒等式
  と pinned 証明書の組み合わせが効く。

  **帰結 (G7)**: d₇(0) = s₃−7s₂+21s₁−35s₀ = (s₃−7s₂) + 7(3s₁−5s₀)
  について、定理は s₃−7s₂ > 0 を与える。d₇(0) > 0 と 3s₁ > 5s₀ は
  v ∈ [2,60] 全 c + スポットのセンサスで清浄 (観測・定理ではない)。
  3s₁ > 5s₀ が証明されれば d₇(0) > 0 が従属し、K8365
  ROW-0-DOMINANCE の n=3・M=3 帰結 (第 3 beyond 列 D(p,3) の M=3
  全行正値性) が確定する (当面は条件付きとして記録)。

  **検証キット**: verify_rawstep3_m3.py・7 ゲート 40,412 チェック・
  0 失敗・ALL GATES PASS (決定論的・再実行で全数値完全一致・
  実行時間のみ変動 ~4.1 秒・標準ライブラリのみ・厳密 Fraction)。
  G1-REG 5,240 / G2-CF 2,592 / G3-POS 6,518 / G4-RMONO 11,432 /
  G5-VMONO 436 / G6-FINAL 13,830 / G7-CONSEQ 364。
  G1 は M=3 の t = 4+u・w = 2v−c−u 規約を TAIL-5TERM 分解で
  v ∈ [2,25] 全 c に検査し、M ∈ {1,2,7} アンカー点と
  K8379/K8380/K8381/K8382 公刊値 8 点 (343/165・3645/5488・
  149990/133437・10234/15705・16478/16525・19679/13248・
  3129836/2506595・149591/140085) で過去キットとエンジン接続。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep3-m3-20270101/
  (README.md・scripts/verify_rawstep3_m3.py・output/
  rawstep3_m3_verification.json・MANIFEST.sha256): 7 ゲート
  40,412 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致・elapsed のみ変動)。G2 は閉形式 2 種 (s₂・s₃・ともに新)
  を v ∈ [2,40] 全 c + スポット v ∈ {60,80,100} で生エンジンと
  恒等検証し正値性グリッド。G3 は Ψ₃・Ψ₂ の象限 2D 証明書
  (b テーブル包除再導出・**全非零係数 pinned**・36/28 個・次数整合)・
  ストリップ c=v 各 1 本 (b リスト全 pinned・v₀ = 2)・**被覆の網羅性
  を全点で機械検査**・正値性グリッド。G4 は margin 恒等式とステップ比
  恒等式を全グリッド点で厳密検証 (Fraction 等式)・R-MONO 等価性
  iff・Δ の象限 (**全 120 非零係数 pinned**・全非負・b₀₀ =
  12458722752000) 証明書・ステップ被覆機械検査・狭義 c 単調性
  グリッド。G5 はコーナー比恒等式・等価性 iff・D_exact の 1D Newton
  証明書 (次数 23・全 24 係数 pinned・v₀ = 2)・狭義 v 単調性グリッド。
  G6 はアンカー 149591/140085 の厳密 Fraction・アセンブリチェーン
  (v ∈ [2,80] 全 c)・等号が (2,2) のみの全点検査 (strict-uniform)・
  一様整数形 140085·s₃ ≥ 1047137·s₂ と直接 s₃ > 7s₂ の全域センサス
  (v ∈ [2,60] 全 c + スポット v ∈ {100,150,200})・センサス最悪点の
  アンカー一致。G7 はスライス清浄性 (最小 a = 10・最悪点が領域内
  アンカー)・d₇(0)/3s₁ > 5s₀ センサス (観測として明示)・d₇ 分割
  恒等式を検査。
---
