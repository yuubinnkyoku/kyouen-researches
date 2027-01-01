---
id: K8384
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-3-M4 (予想 RAW-STEP-3 の M=4 スライス全称証明 s₃ > 8s₂・全 v ≥ 2・全 c ∈ [0,v]・a = 5v−c+5・閉形式 s₂ = (7v)!/(2v+c+2)!·Ψ₂・s₃ = (8v)!/(3v+c+3)!·Ψ₃ + M 非依存 R-MONO 比較多項式 Δ の象限 Newton 証明書 (ストリップ不要・offset-0 象限も全非負) + V-MONO deg-26 証明書・一様鋭意達成定数 margin ≥ 610559/417505 (等号は (2,2) のみ)・スライス全域清浄・一般 M 閉形式の導出とエンジン検証) — 予想 RAW-STEP-3 が M ∈ {0,1,2,3,4} で完全解決"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, d-p-3, closed-forms, r-monotonicity, v-monotonicity, quadrant-coordinates, strip-certificates, 2d-newton-certificates, 1d-newton-certificates, sharp-attained-constant, m-independent-comparison, general-m-closed-form, m4-slice, rawstep3-m01234-complete]
relations:
  - extends K8383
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
  - research/experiments/caps-m4row-rawstep3-m4-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-m4-20270101/scripts/verify_rawstep3_m4.py
  - research/experiments/caps-m4row-rawstep3-m4-20270101/output/rawstep3_m4_verification.json
  - research/experiments/caps-m4row-rawstep3-m4-20270101/MANIFEST.sha256
scope: |
  K8383 (RAW-STEP-3-M3) に続き、**M=4 スライスを全称証明**した。
  記号は K8365/K8368/K8373/K8377/K8378/K8379/K8380〜K8383 と同一
  (s_u = NumL_a(a, M+1+u, v)・M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・
  c = v−r・TAIL-5TERM 分解・M=4 では t = 5+u・w = (M−2)v+r−u =
  3v−c−u)。

  **定理 RAW-STEP-3-M4 (全称・M = 4・全 v ≥ 2・全 c ∈ [0,v]・
  a = 5v−c+5 ∈ [4v+5, 5v+5])**: s₃ > 8s₂。さらに**一様鋭意達成定数**つき:
  margin := s₃/(8s₂) ≥ **610559/417505** (≈ 1.46240)、すなわち
  s₃/s₂ ≥ 4884472/417505、**等号成立は (v,c) = (2,2) (盤面 a=13) のみ**。
  K8380〜K8383 (M=0,1,2,3) と合わせ、**予想 RAW-STEP-3 は
  M ∈ {0,1,2,3,4} で完全解決** (M ≥ 5 は K8380 センサスのみ)。

  **スライスは全域清浄**: M=1 (3 枚)・M=2 (2 枚) と違い M=4 も反例ゼロ
  (最小 a = 4v+5 ≥ 13・a 閾値なし・境界盤面なし)。K8380 センサスの
  最悪点 (v,r,a) = (2,0,13) がそのままアンカー。

  証明チェーン (全ステップ機械検証・厳密 Fraction):
  (P1) 閉形式 (2 つとも新結果・追加分母なし):
  s₂ = (7v)!/(2v+c+2)!·Ψ₂、Ψ₂ = (7v+1)(7v+2)(7v+3)·Br₂ − (2v+c−3)
  ..(2v+c+2)(4v+2c+34)、Br₂ = 4(7v)(7v−1)(7v−2)(7v−3) + 84(7v)
  (7v−1)(7v−2) + 7(3v−c−2)(7v+6)(7v+5)(7v+4)。
  s₃ = (8v)!/(3v+c+3)!·Ψ₃、Ψ₃ = (8v+1)(8v+2)(8v+3)(8v+4)·Br₃ −
  (3v+c−3)..(3v+c+3)(6v+2c+48)、Br₃ = 4(8v)(8v−1)(8v−2)(8v−3) +
  112(8v)(8v−1)(8v−2) + 8(3v−c−3)(8v+7)(8v+6)(8v+5)。v ∈ [2,40]
  全 c + スポット v ∈ {60,80,100} で生エンジンと恒等的に一致
  (0 不一致)。
  (P2) margin 恒等式: margin(v,c) = (8v)!·(2v+c+2)!·Ψ₃ /
  (8·(7v)!·(3v+c+3)!·Ψ₂) (厳密代数・全グリッド点で検証)。
  (P3) Ψ₂, Ψ₃ > 0: **象限座標 v = c+1+e** の 2D Newton 証明書
  (Ψ₃: 全次数 8・全 45 非零 b ≥ 0・b₀₀ = 526901760。Ψ₂: 全次数 7・
  全 36 非零 b ≥ 0・b₀₀ = 23768640) が c ≤ v−1 を、ストリップ c = v
  (v₀ = 2・次数 8/7・全 b ≥ 0・b₀ = 73853216640/1530345600) が c = v を
  閉じる (被覆網羅・機械検査)。**オフセットは M=3 と同じ e₀ = 1 で
  停滞** (M=1: e₀=5・ストリップ5本 → M=2: e₀=2・2本 → M=3: e₀=1・
  1本 → M=4: e₀=1・1本)。offset-0 象限は Ψ ごとにちょうど 1 個の
  負係数 (Ψ₂ b₀₀ = −10080・Ψ₃ b₀₀ = −120960) を持つため、
  Ψ 正値性のストリップ完全消滅は M=4 では起きなかった。
  (P4) R-MONO (**比較多項式は M 非依存・M ∈ {1,2,3,4} で確認**):
  margin(v,c+1) ≤ margin(v,c) ⟺ Δ := (3v+c+4)·Ψ₃(v,c)·Ψ₂(v,c+1) −
  (2v+c+3)·Ψ₃(v,c+1)·Ψ₂(v,c) ≥ 0。Δ > 0 は**象限証明書 1 枚だけ**
  (v = c+1+e・全次数 16・全 153 非零 b ≥ 0・b₀₀ =
  24017094936576000・再構成厳密) で全ステップ域 c ∈ [0, v−1] (v ≥ 2)
  を被覆 (**ストリップ不要**)。**さらに M=4 では offset-0 象限
  (v = c+e) も全非負** (b₀₀ = 2438553600 > 0)・つまり Δ > 0 は
  c = v 線上でも成立する (定理に必要な範囲より強い)。
  (P5) V-MONO: margin(v+1,v+1) ≥ margin(v,v) ⟺ NUM_X ≥ DEN_X
  (コーナー比の厳密交叉乗法):
  NUM_X = (8v+1)..(8v+8)(3v+3)(3v+4)(3v+5)·Ψ₃(v+1,v+1)·Ψ₂(v,v)、
  DEN_X = (7v+1)..(7v+7)(4v+4)(4v+5)(4v+6)(4v+7)·Ψ₃(v,v)·
  Ψ₂(v+1,v+1)。D_exact := NUM_X − DEN_X の v₀ = 2 における 1D
  Newton 証明書は**全 27 係数非負** (次数 26・b₀ =
  36861534905051867854904937676800000)。⟹ **V-MONO も全域で狭義**・
  帰納で margin(v,v) ≥ margin(2,2) = **610559/417505 > 1** (等号は
  v = 2 のみ)。
  (P6) FINAL: v ≥ 2 で margin(v,c) > margin(v,v) ≥ margin(2,2)
  (c < v、等号は (2,2) のみ)。全証明書が v₀ = 2 (= 領域最初の行)
  から始まる。**一様定数 610559/417505 は鋭意かつ (2,2) で一意に
  達成**。∎ 直接整数センサス (v ∈ [2,60] 全 c・スポット
  v ∈ {100,150,200}) でも全点 s₃ > 8s₂ かつ 417505·s₃ ≥ 4884472·s₂
  を確認・センサス最悪点はアンカー (2,2) と一致 (K8380 センサスの
  最悪点 (2,0,13) 予測と一致)。

  **一般 M 閉形式 (本次セッションで導出・エンジン検証済み・
  観測として記録)**: 任意の M ≥ 1・t = M+1+u ≥ 4 に対し
  s_u = (tv)!/(uv+c+u)!·Ψ_u、
  Ψ_u = [(tv+1)..(tv+t−4)]·[4Q₄ + 2(t−1)t·Q₃ + t·w·R₃]
      − [2(uv+c−M)+(t−1)t]·[(uv+c−M+1)..(uv+c+u)]
  (Q₄ = tv(tv−1)(tv−2)(tv−3)・Q₃ = tv(tv−1)(tv−2)・
  R₃ = (tv+t−1)(tv+t−2)(tv+t−3)・w = (M−1)v−c−u)。K8383 の
  pinned 定数を完全再現し、M ∈ {1,2,4} は v ∈ [2,14] 全 c (t ≥ 4 の
  全 u)・M=3 は v ∈ [2,25] 全 c で生エンジンと厳密一致。t < 4 の
  コーナー (M=1 の u<2・M=2 の u<1) は (N−4)!/(tv)! 前置因子が
  多項式でなくなる箇所と正確に一致。これが一般 M 定理の足場になる
  (残る M 依存部は Ψ/Δ 証明書の非負性と Br 補正項 w の挙動のみ)。

  **帰結 (G7)**: 定理は s₃−8s₂ > 0 を与える。
  **[erratum 2027-01-01 0330z fast lane]** 当初の記録
  「d₈(0) = s₃−8s₂+24s₁−40s₀ = (s₃−8s₂)+8(3s₁−5s₀)」には同定誤りが
  あった。K8365 TAIL-BINOMIAL の行0エントリ D(M+1,3) =
  Σ_{u=0..3}(−1)^{3−u}C(8,5+u)·s_u による正しい恒等式は **d₈(0) =
  s₃−8s₂+28s₁−56s₀** (C(8,2)=28・C(8,3)=56)。当初キット G7 の
  「d₈ 分割恒等式」検査は多項式分割 (s₃−8s₂)+8(3s₁−5s₀) 自体としては
  代数的に正しいが、その多項式を行0エントリ d₈(0) と同定した点が
  誤り。観測記録 (d₈(0) > 0・3s₁ > 5s₀ が v ∈ [2,60] 全 c + スポット
  で清浄) は、真の d₈(0) も旧多項式もこの域で全域正値のため
  数値としては保存される (真の d₈(0) の v ∈ [2,60] 全 c 正値は
  K8387/K8388 セッションで再確認)。**訂正後は条件付き記録が不要に
  なる**: 真の恒等式は d₈(0) = (s₃−8s₂)+28(s₁−2s₀) であり、
  G-STEP 全称解決 (K8367/K8368: s₁ > (M+2)s₀ = 6s₀) から
  28(s₁−2s₀) > 0 が無条件で従属する。よって本定理から d₈(0) > 0 が
  **無条件**に従属し、K8365 ROW-0-DOMINANCE の n=3・M=4 帰結
  (第 3 beyond 列 D(p,3) の M=4 全行正値性) が確定する
  (K8387/K8388 により M ∈ {0..6} 全体に拡大済み)。訂正恒等式は
  K8387/K8388 キットの G7 で独立 divided-difference 導出と恒等的に
  検証済み。定理本体 (P1〜P6) と G1〜G6 には影響なし。

  **検証キット**: verify_rawstep3_m4.py・7 ゲート 40,774 チェック・
  0 失敗・ALL GATES PASS (決定論的・再実行で全数値完全一致・
  実行時間のみ変動 ~6 秒・標準ライブラリのみ・厳密 Fraction)。
  G1-REG 5,247 / G2-CF 2,592 / G3-POS 6,669 / G4-RMONO 11,636 /
  G5-VMONO 436 / G6-FINAL 13,830 / G7-CONSEQ 364。
  G1 は M=4 の t = 5+u・w = 3v−c−u 規約を TAIL-5TERM 分解で
  v ∈ [2,25] 全 c に検査し、M ∈ {1,2,3,4,7} アンカー点と
  K8379/K8380/K8381/K8382/K8383 公刊値 9 点 (343/165・3645/5488・
  149990/133437・10234/15705・16478/16525・19679/13248・
  3129836/2506595・149591/140085・610559/417505) で過去キットと
  エンジン接続。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep3-m4-20270101/
  (README.md・scripts/verify_rawstep3_m4.py・output/
  rawstep3_m4_verification.json・MANIFEST.sha256): 7 ゲート
  40,774 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致・elapsed のみ変動)。G2 は閉形式 2 種 (s₂・s₃・ともに新)
  を v ∈ [2,40] 全 c + スポット v ∈ {60,80,100} で生エンジンと
  恒等検証し正値性グリッド。G3 は Ψ₂・Ψ₃ の象限 2D 証明書
  (b テーブル包除再導出・**全非零係数 pinned**・36/45 個・次数整合)・
  ストリップ c=v 各 1 本 (b リスト全 pinned・v₀ = 2)・**被覆の網羅性
  を全点で機械検査**・正値性グリッド。G4 は margin 恒等式とステップ比
  恒等式を全グリッド点で厳密検証 (Fraction 等式)・R-MONO 等価性
  iff・Δ の象限 (**全 153 非零係数 pinned**・全非負・b₀₀ =
  24017094936576000) 証明書・ステップ被覆機械検査・狭義 c 単調性
  グリッド。G5 はコーナー比恒等式・等価性 iff・D_exact の 1D Newton
  証明書 (次数 26・全 27 係数 pinned・v₀ = 2)・狭義 v 単調性グリッド。
  G6 はアンカー 610559/417505 の厳密 Fraction・アセンブリチェーン
  (v ∈ [2,80] 全 c)・等号が (2,2) のみの全点検査 (strict-uniform)・
  一様整数形 417505·s₃ ≥ 4884472·s₂ と直接 s₃ > 8s₂ の全域センサス
  (v ∈ [2,60] 全 c + スポット v ∈ {100,150,200})・センサス最悪点の
  アンカー一致。G7 はスライス清浄性 (最小 a = 13・最悪点が領域内
  アンカー)・d₈(0)/3s₁ > 5s₀ センサス (観測として明示)・d₈ 分割
  恒等式を検査。(G7 の行0同定は scope の erratum [2027-01-01 0330z
  fast lane] で訂正済み・正しい恒等式 d₈(0) = s₃−8s₂+28s₁−56s₀ は
  K8387/K8388 キットで独立検証。)
---
