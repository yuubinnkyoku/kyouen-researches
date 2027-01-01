---
id: K8382
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-3-M2 (予想 RAW-STEP-3 の M=2 スライス全称証明 s₃ > 6s₂・全 v ≥ 3・全 c ∈ [0,v]・a = 3v−c+3・閉形式 s₂ = (5v)!/(2v+c+2)!·Ψ₂・s₃ = (6v)!/(3v+c+3)!·Ψ₃ + R-MONO/V-MONO 象限・ストリップ Newton 証明書・一様鋭意達成定数 margin ≥ 3129836/2506595 (等号は (3,3) のみ)・鋭意閾値 a ≥ 9・境界の完全特徴付け) — 予想 RAW-STEP-3 が M ∈ {0,1,2} で完全解決"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, d-p-3, closed-forms, r-monotonicity, v-monotonicity, quadrant-coordinates, strip-certificates, 2d-newton-certificates, 1d-newton-certificates, sharp-attained-constant, boundary-characterization, sharp-threshold, m2-slice, rawstep3-m012-complete]
relations:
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
  - research/experiments/caps-m4row-rawstep3-m2-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-m2-20270101/scripts/verify_rawstep3_m2.py
  - research/experiments/caps-m4row-rawstep3-m2-20270101/output/rawstep3_m2_verification.json
  - research/experiments/caps-m4row-rawstep3-m2-20270101/MANIFEST.sha256
scope: |
  K8380 (RAW-STEP-3-M0) のセンサス・K8381 (RAW-STEP-3-M1) に続き、
  **M=2 スライスを全称証明**した。記号は K8365/K8368/K8373/K8377/
  K8378/K8379/K8380/K8381 と同一 (s_u = NumL_a(a, M+1+u, v)・
  M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・c = v−r・TAIL-5TERM 分解
  s_u = P_u·Br_u − corr_u・corr_u = 2t₅+t₆・M=2 では t = 3+u・
  w = v−c−u)。

  **定理 RAW-STEP-3-M2 (全称・M = 2・全 v ≥ 3・全 c ∈ [0,v]・
  a = 3v−c+3 ∈ [2v+3, 3v+3])**: s₃ > 6s₂。さらに**一様鋭意達成定数**つき:
  margin := s₃/(6s₂) ≥ **3129836/2506595** (≈ 1.2486)、すなわち
  s₃/s₂ ≥ 18779016/2506595、**等号成立は (v,c) = (3,3) のみ**。
  K8380 (M=0)・K8381 (M=1) と合わせ、**予想 RAW-STEP-3 は
  M ∈ {0,1,2} で完全解決**。

  **境界の完全特徴付けと鋭意閾値**: M=2 スライスに a < 7 の盤面は
  存在しない (最小 a = 2v+3 ≥ 7)。s₃ > 6s₂ が失敗するのはちょうど
  2 枚の v=2 盤面 (v,c,a) = (2,2,7) (margin 10234/15705) と
  (2,1,8) (16478/16525) (いずれも s₂,s₃ > 0 の本物の反例)。残る
  v=2 盤面 (2,0,9) は 19679/13248 で通過かつ アンカーより大。
  すなわち **M=2 スライスの正しい領域は a ≥ 9 で鋭意** (v ≥ 3 全域
  + (2,0,9))、この全域で一様boundも成立。

  証明チェーン (全ステップ機械検証・厳密 Fraction):
  (P1) 閉形式 (2 つとも新結果・追加分母なし):
  s₂ = (5v)!/(2v+c+2)!·Ψ₂、Ψ₂ = (5v+1)·Br₂ − (2v+c−1)(2v+c)(2v+c+1)
  (2v+c+2)(4v+2c+16)、Br₂ = 4(5v)(5v−1)(5v−2)(5v−3) + 40(5v)(5v−1)
  (5v−2) + 5(v−c−2)(5v+4)(5v+3)(5v+2)。
  s₃ = (6v)!/(3v+c+3)!·Ψ₃、Ψ₃ = (6v+1)(6v+2)·Br₃ − (3v+c−1)(3v+c)
  (3v+c+1)(3v+c+2)(3v+c+3)(6v+2c+26)、Br₃ = 4(6v)(6v−1)(6v−2)(6v−3)
  + 60(6v)(6v−1)(6v−2) + 6(v−c−3)(6v+5)(6v+4)(6v+3)。
  v ∈ [2,40] 全 c + スポットで生エンジンと恒等的に一致 (0 不一致)。
  (P2) margin 恒等式: margin(v,c) = (6v)!·(2v+c+2)!·Ψ₃ /
  (6·(5v)!·(3v+c+3)!·Ψ₂) (厳密代数・全グリッド点で検証)。
  (P3) Ψ₂, Ψ₃ > 0: **象限座標 v = c+2+e** の 2D Newton 証明書
  (Ψ₃: 全次数 6・全 28 非零 b ≥ 0・b₀₀ = 18033120・再構成厳密。
  Ψ₂: 全次数 5・全 21 非零 b ≥ 0・b₀₀ = 529920) が c ≤ v−2 を、
  ストリップ c = v−k (k ∈ {0,1}) の 1D Newton 証明書 (v₀ = 3・
  次数 6/5・全 b ≥ 0・b₀ = 132557760/163271520・2644320/3217440)
  が c ∈ {v−1, v} を閉じる (被覆は網羅・機械検査)。M=1 では
  ストリップ 5 本必要だったのが M=2 では 2 本で済む (象限の
  開始位置が c = v−5 から c = v−2 に前進)。以後の除算は全て
  正の量に対して正当化。
  (P4) R-MONO (M=1 と同一形): margin(v,c+1) ≤ margin(v,c) ⟺
  Δ := (3v+c+4)·Ψ₃(v,c)·Ψ₂(v,c+1) − (2v+c+3)·Ψ₃(v,c+1)·Ψ₂(v,c)
  ≥ 0 (階乗前置因子はステップ比 (2v+c+3)/(3v+c+4) のみ寄与・
  ステップ比恒等式を全グリッド点で厳密検証)。Δ > 0 は象限証明書
  (v = c+2+e・全次数 12・全 91 非零 b ≥ 0・b₀₀ = 23509110643200)
  がステップ c ≤ v−2 を、ストリップ c = v−1 (v₀ = 3・次数 12・
  全 b ≥ 0・b₀ = 1784669153817600) が c = v−1 を閉じる。全被覆点で
  Δ ≥ b₀₀ (resp. b₀) > 0 より **R-MONO は全域で狭義**。
  ⟹ margin(v,c) > margin(v,v) (c < v)。
  (P5) V-MONO: margin(v+1,v+1) ≥ margin(v,v) ⟺ NUM_X ≥ DEN_X
  (コーナー比の厳密交叉乗法):
  NUM_X = (6v+1)(6v+2)(6v+3)(6v+4)(6v+5)(6v+6)(3v+3)(3v+4)(3v+5)·
  Ψ₃(v+1,v+1)·Ψ₂(v,v)、
  DEN_X = (5v+1)(5v+2)(5v+3)(5v+4)(5v+5)(4v+4)(4v+5)(4v+6)(4v+7)·
  Ψ₃(v,v)·Ψ₂(v+1,v+1)。
  D_exact := NUM_X − DEN_X の v₀ = 3 における 1D Newton 証明書は
  **全 21 係数非負** (次数 20・b₀ = 171963879399028033486848000)。
  ⟹ **V-MONO も全域で狭義**・帰納で margin(v,v) ≥ margin(3,3) =
  **3129836/2506595 > 1** (等号は v = 3 のみ)。
  (P6) FINAL: v ≥ 3 で margin(v,c) > margin(v,v) ≥ margin(3,3)
  (c < v、等号は (3,3) のみ)。全証明書が v₀ = 3 (= 領域最初の行)
  から始まるため M=1 のような有限盤面の特別扱いは不要。
  **一様定数 3129836/2506595 は鋭意かつ (3,3) で一意に達成**。∎
  直接整数センサス (v ∈ [3,60] 全 c・スポット v ∈ {100,150,200})
  でも全点 s₃ > 6s₂ かつ 2506595·s₃ ≥ 18779016·s₂ を確認・
  センサス最悪点はアンカー (3,3) と一致 (K8381 log の
  「M=2 最悪点 (v=3,r=0,a=9)」予測とも一致)。

  **帰結 (G7)**: d₆(0) = s₃−6s₂+15s₁−20s₀ = (s₃−6s₂) + 5(3s₁−4s₀)
  について、定理は s₃−6s₂ > 0 を与える。d₆(0) > 0 と 3s₁ > 4s₀ は
  v ∈ [3,60] 全 c + スポットのセンサスで清浄 (観測・定理ではない)。
  3s₁ > 4s₀ が証明されれば d₆(0) > 0 が従属し、K8365
  ROW-0-DOMINANCE の n=3・M=2 帰結 (第 3 beyond 列 D(p,3) の
  M=2 全行正値性) が確定する (当面は条件付きとして記録)。

  **検証キット**: verify_rawstep3_m2.py・7 ゲート 40,126 チェック・
  0 失敗・ALL GATES PASS (決定論的・再実行で全数値完全一致・
  実行時間のみ変動 ~2.6 秒・標準ライブラリのみ・厳密 Fraction)。
  G1-REG 5,241 / G2-CF 2,589 / G3-POS 6,428 / G4-RMONO 11,254 /
  G5-VMONO 430 / G6-FINAL 13,815 / G7-CONSEQ 369。
  G1 は M=2 の t = 3+u・w = v−c−u 規約を TAIL-5TERM 分解で
  v ∈ [2,25] 全 c に検査し、M ∈ {1,3,4,7} アンカー点と
  K8379/K8380/K8381 公刊値 6 点 (343/165・3645/5488・149990/133437・
  10234/15705・16478/16525・19679/13248) で過去キットとエンジン接続。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep3-m2-20270101/
  (README.md・scripts/verify_rawstep3_m2.py・output/
  rawstep3_m2_verification.json・MANIFEST.sha256): 7 ゲート
  40,126 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致・elapsed のみ変動)。G2 は閉形式 2 種 (s₂・s₃・ともに新)
  を v ∈ [2,40] 全 c + スポット v ∈ {60,80,100} で生エンジンと
  恒等検証し v ≥ 3 正値性グリッド。G3 は Ψ₃・Ψ₂ の象限 2D 証明書
  (b テーブル包除再導出・**全非零係数 pinned**・28/21 個・次数整合)・
  ストリップ各 2 本 (b リスト全 pinned)・**被覆の網羅性を全点で
  機械検査**・正値性グリッド。G4 は margin 恒等式とステップ比恒等式
  を全グリッド点で厳密検証 (Fraction 等式)・R-MONO 等価性 iff・
  Δ の象限 (**全 91 非零係数 pinned**・全非負・b₀₀ =
  23509110643200) + ストリップ証明書・ステップ被覆機械検査・
  狭義 c 単調性グリッド。G5 はコーナー比恒等式・等価性 iff・
  D_exact の 1D Newton 証明書 (次数 20・全 21 係数 pinned)・
  狭義 v 単調性グリッド。G6 はアンカー 3129836/2506595 の厳密
  Fraction・アセンブリチェーン (v ∈ [3,80] 全 c)・等号が (3,3) のみ
  の全点検査 (strict-uniform)・境界盤面 (2,0,9) がアンカーより大・
  一様整数形 2506595·s₃ ≥ 18779016·s₂ と直接 s₃ > 6s₂ の全域
  センサス (v ∈ [3,60] 全 c + スポット v ∈ {100,150,200})・
  センサス最悪点のアンカー一致。G7 は v=2 境界 3 枚の厳密 margin・
  本物性 (s₂,s₃ > 0)・a < 7 盤面の不存在・鋭意閾値 a ≥ 9・
  d₆(0)/3s₁ > 4s₀ センサス (観測として明示)・d₆ 分割恒等式。
---
