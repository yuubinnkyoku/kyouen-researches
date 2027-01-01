---
id: K8393
title: "CAPS クロス除数問題 m=7/m=8 行: Theorems RAW-STEP-3-M7・RAW-STEP-3-M8 (予想 RAW-STEP-3 の M=7・M=8 スライス全称証明 s₃ > 11s₂ (a = 8v−c+8)・s₃ > 12s₂ (a = 9v−c+9)・全 v ≥ 2・全 c ∈ [0,v]・一般 M 閉形式から構築した Ψ₂/Ψ₃ 象限 Newton 証明書 e₀=1 + ストリップ c=v + M 非依存 Δ の象限証明書 e₀=0 + V-MONO deg-35/38 証明書・一様鋭意達成定数 margin ≥ 433376531/147758325・7496743009/2123678700 (等号は (2,2) のみ)・スライス全域清浄・真の行0エントリ恒等式 d₁₁(0)/d₁₂(0) の独立 divided-difference 検証) — 予想 RAW-STEP-3 が M ∈ {0..8} で完全解決・D(p,3) 全行正値が M ∈ {0..8} で無条件確定・K8391 の D(p,4) M ∈ {7,8} 条件を解消し D(p,4) 全行正値が清浄帯域 M ∈ {5,6,7,8} 全域で無条件確定"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m7-row, m8-row, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, fourth-beyond-column, d-p-3, d-p-4, closed-forms, general-m-closed-form, r-monotonicity, v-monotonicity, quadrant-coordinates, strip-certificates, 2d-newton-certificates, 1d-newton-certificates, sharp-attained-constant, m-independent-comparison, row0-newton-entries, m7-slice, m8-slice, rawstep3-m012345678-complete, k8391-condition-discharged]
relations:
  - extends K8388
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
  - related K8391
  - related K8390
  - related K8392
artifacts:
  - research/experiments/caps-m4row-rawstep3-m7-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-m7-20270101/scripts/verify_rawstep3_m7.py
  - research/experiments/caps-m4row-rawstep3-m7-20270101/output/rawstep3_m7_verification.json
  - research/experiments/caps-m4row-rawstep3-m7-20270101/MANIFEST.sha256
  - research/experiments/caps-m4row-rawstep3-m8-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-m8-20270101/scripts/verify_rawstep3_m8.py
  - research/experiments/caps-m4row-rawstep3-m8-20270101/output/rawstep3_m8_verification.json
  - research/experiments/caps-m4row-rawstep3-m8-20270101/MANIFEST.sha256
scope: |
  K8388 (RAW-STEP-3-M6) に続き、**M=7 と M=8 の両スライスを全称証明**した
  (K8391 が次のボトルネックとして指摘していた未証明ペア・claim は
  0415z レーンが 6b2803fb で先行取得)。記号は K8365/K8384/K8388 と同一
  (s_u = NumL_a(a, M+1+u, v)・M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・
  c = v−r・M=7 では t = 8+u・w = (M−1)v−c−u = 6v−c−u・M=8 では
  t = 9+u・w = 7v−c−u)。

  **定理 RAW-STEP-3-M7 (全称・M = 7・全 v ≥ 2・全 c ∈ [0,v]・
  a = 8v−c+8 ∈ [7v+8, 8v+8])**: s₃ > 11s₂。さらに**一様鋭意達成定数**つき:
  margin := s₃/(11s₂) ≥ **433376531/147758325** (≈ 2.933009)、すなわち
  s₃/s₂ ≥ 4767141841/147758325、**等号成立は (v,c) = (2,2) (盤面 a=22)
  のみ**。a=22 は K8380 センサスの M=7 最悪点 (2,0,22) ((v,r,a) 座標・
  c = v−r = 2) と同一盤面。

  **定理 RAW-STEP-3-M8 (全称・M = 8・全 v ≥ 2・全 c ∈ [0,v]・
  a = 9v−c+9 ∈ [8v+9, 9v+9])**: s₃ > 12s₂。一様鋭意達成定数つき:
  margin := s₃/(12s₂) ≥ **7496743009/2123678700** (≈ 3.530074)、すなわち
  s₃/s₂ ≥ 89960916108/2123678700、**等号成立は (v,c) = (2,2) (盤面
  a=25) のみ**。M=8 は K8380 センサスの未網羅帯域 (最初の証拠は K8391
  G7 の裏付けセンサス v ∈ [2,40] 0 違反) で、本項が**初の完全な結果**。

  **両スライスとも全域清浄** (M=4〜M=6 と同じく反例ゼロ・a 閾値なし・
  境界盤面なし・最小 a = 22/25 はアンカー盤面そのもの)。
  K8380〜K8384・K8387・K8388 と合わせ、**予想 RAW-STEP-3 は
  M ∈ {0,1,2,3,4,5,6,7,8} で完全解決** (M ≥ 9 は未着手・センサスなし)。

  証明チェーン (全ステップ機械検証・厳密 Fraction・閉形式は K8384
  scope 記録の一般 M 閉形式から M=7/M=8 特化で構築・アーキテクチャは
  K8388 と完全不変):
  (P1) 閉形式: M=7: s₂ = (10v)!/(2v+c+2)!·Ψ₂・s₃ = (11v)!/(3v+c+3)!·Ψ₃。
  M=8: s₂ = (11v)!/(2v+c+2)!·Ψ₂・s₃ = (12v)!/(3v+c+3)!·Ψ₃。v ∈ [2,40]
  全 c + スポット v ∈ {60,80,100} で生エンジンと恒等的に一致
  (0 不一致)。
  (P2) margin 恒等式。
  (P3) Ψ₂, Ψ₃ > 0: **象限座標 v = c+1+e** の 2D Newton 証明書
  (M=7: Ψ₂ 次数 10・全 66 非零 b ≥ 0・b₀₀ = 2204365363200。Ψ₃ 次数
  11・全 78 非零 b ≥ 0・b₀₀ = 82252717747200。M=8: Ψ₂ 次数 11・全 78
  非零・b₀₀ = 110411305804800。Ψ₃ 次数 12・全 91 非零・b₀₀ =
  4601917819699200) が c ≤ v−1 を、ストリップ c = v (v₀ = 2・M=7:
  b₀ = 571931103744000/39540581285990400・M=8:
  47265952301568000/3590951896099814400) が c = v を閉じる
  (被覆網羅・機械検査)。**オフセットは M=3〜M=8 で e₀ = 1 に停滞継続**。
  (P4) R-MONO (**Δ は M 非依存のまま**): Δ の象限証明書は **offset-0
  (v = c+e) で全非負** (M=7: 次数 22・全 276 非零 b ≥ 0・b₀₀ =
  1738201006080000。M=8: 次数 24・全 325 非零 b ≥ 0・b₀₀ =
  229442532802560000) で c ≤ v 全域を 1 枚で被覆・ストリップ不要
  (M=4〜M=6 と同じ強い形)。Δ 比較多項式の M 非依存性は
  M ∈ {1..8} で確認済みに拡張。
  (P5) V-MONO: margin(v+1,v+1) > margin(v,v) ⟺ D_exact(v) > 0。
  v₀ = 2 の 1D Newton 証明書は**全係数非負** (M=7: 次数 35・全 36 係数・
  b₀ = 5790589726995915857388619685846760999931084800000000。M=8:
  次数 38・全 39 係数・b₀ =
  4848675463242156042599077325840697048805560601804800000000)。
  ⟹ V-MONO 全域狭義。
  (P6) FINAL: v ≥ 2 で margin(v,c) > margin(v,v) > … > margin(2,2)
  = 433376531/147758325 (M=7)・7496743009/2123678700 (M=8) > 1
  (等号は (2,2) のみ)。∎ 直接整数センサス (v ∈ [2,60] 全 c・スポット
  v ∈ {100,150,200}) でも全点 147758325·s₃ ≥ 4767141841·s₂ (M=7)・
  2123678700·s₃ ≥ 89960916108·s₂ (M=8) かつ s₃ > 11s₂/12s₂・
  センサス最悪点はアンカー (2,2) と一致。

  **行0系 (G7)**: K8365 TAIL-BINOMIAL の行0エントリ D(M+1,3) により
  **d₁₁(0) = s₃−11s₂+55s₁−165s₀** (M=7)・**d₁₂(0) = s₃−12s₂+66s₁−220s₀**
  (M=8)。独立割差導出 (g = NumL/t^{(M+1)} の節点 M+1..M+4 における
  3 階割差 × (M+4)!) と v ∈ [2,20] 全 c で恒等的に検証 (0 不一致)。
  **d₁₁(0) > 0・d₁₂(0) > 0 は無条件**に従属: 本定理が s₃−11s₂/s₃−12s₂
  > 0 を与え、G-STEP (K8367/K8368) が s₁ > 9s₀ (M=7)/10s₀ (M=8) を
  与えるので、55s₁−165s₀ = 55(s₁−3s₀) > 0・66s₁−220s₀ =
  66(s₁−(10/3)s₀) > 0。

  **系1 (D(p,3) 全行正値・M ∈ {0..8} 無条件確定)**: K8365
  ROW-0-DOMINANCE (i) により、行0が Newton 位数 3 まで正ならば第 3
  beyond 列は全行正。M ∈ {0..8} の全スライスで RAW-STEP-3 が解決済み
  (K8380〜K8384・K8387・K8388・本項) であり、G-STEP・RAW-STEP-2
  (共に全称解決)・BFP-ALL も同様のため、**M ∈ {0..8} の全盤面
  (すなわち ⌊(a−1)/(v+1)⌋ ≤ 8 を満たす全 (v,a)) で第 3 beyond 列
  D(p,3) の全行正値性が無条件に確定した**。M ≥ 9 は RAW-STEP-3
  スライスが未解決のため条件付きのまま。

  **系2 (K8391 の D(p,4) M ∈ {7,8} 条件の解消・D(p,4) 清浄帯域
  M ∈ {5,6,7,8} 全域無条件化)**: K8391 は D(p,4) の帰結を M=6 は
  無条件・M ∈ {7,8} は「位数 3 が未証明 (RAW-STEP-3-M7/M8)」と
  条件付きで記録していた。本項がその条件を解消する: M ∈ {7,8} の
  行0は Newton 位数 4 まで正 (位数 0..2 は BFP-ALL/G-STEP/RAW-STEP-2
  全称で無条件・位数 3 は本定理 + G-STEP・位数 4 は RAW-STEP-4-M7/M8
  (K8391) + RAW-STEP-2 bracket で無条件)。よって **第 4 beyond 列
  D(p,4) の全行正値性が M ∈ {7,8} で無条件確定**し、K8390 (M=5)・
  K8391+K8388 (M=6) と合わせ **D(p,4) は清浄帯域 M ∈ {5,6,7,8} 全域
  で無条件確定**となった。なお K8392 (RAW-STEP-4-M9..M12・並走 0330z
  レーン) の D(p,4) M ∈ {9..12} 帰結は「位数 3 は M=6/K8388 までしか
  証明済みでない」と記録していたが、本項によりその条件の残りは
  RAW-STEP-3-M9..M12 のみに縮小した。

  **検証キット**: verify_rawstep3_m7.py (7 ゲート 23,547 チェック)・
  verify_rawstep3_m8.py (7 ゲート 23,695 チェック)・両者 0 失敗・
  ALL GATES PASS (決定論的・再実行で全数値完全一致・実行時間のみ変動
  ~4.2/~5.1 秒・標準ライブラリのみ・厳密 Fraction)。ゲート構成は
  K8388 と同一 (G1-REG 2,542 / G2-CF 1,740 / G3-POS 3,744・3,794 /
  G4-RMONO 3,474・3,572 / G5-VMONO 228 / G6-FINAL 7,123 /
  G7-CONSEQ 4,696)。G1 の構成は K8387/K8388 と同一 (TAIL-5TERM 検査・
  公刊値 6 点エンジン接続・M ∈ {1,2,3,4} 閉形式交叉回帰)。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット 2 本: research/experiments/caps-m4row-rawstep3-m7-20270101/
  (README.md・scripts/verify_rawstep3_m7.py・output/
  rawstep3_m7_verification.json・MANIFEST.sha256) および
  research/experiments/caps-m4row-rawstep3-m8-20270101/ (同構成)。
  それぞれ 7 ゲート 23,547/23,695 チェック・0 失敗・ALL GATES PASS・
  決定論的 (再実行で全数値完全一致・elapsed のみ変動)。G2 は一般 M
  閉形式から構築した s₂・s₃を v ∈ [2,40] 全 c + スポットで生エンジンと
  恒等検証。G3 は Ψ₂・Ψ₃ の象限 2D 証明書 (b テーブル包除再導出・
  全非零係数 pinned・66/78 (M=7)・78/91 (M=8) 個・e₀ = 1)・ストリップ
  c=v 各 1 本 (b リスト全 pinned・v₀ = 2)・被覆の網羅性を全点で機械
  検査。G4 は margin 恒等式・R-MONO 等価性 iff・Δ の offset-0 象限
  (全 276/325 非零係数 pinned・全非負) 証明書・ステップ被覆機械検査・
  狭義 c 単調性グリッド。G5 はコーナー比恒等式・D_exact の 1D Newton
  証明書 (次数 35/38・全 36/39 係数 pinned・v₀ = 2)・狭義 v 単調性
  グリッド・コーナーチェーン。G6 はアンカー 433376531/147758325・
  7496743009/2123678700 の厳密 Fraction・アセンブリ (v ∈ [2,80] 全
  c)・strict-uniform・一様整数形 147758325·s₃ ≥ 4767141841·s₂ (M=7)・
  2123678700·s₃ ≥ 89960916108·s₂ (M=8) と直接 s₃ > 11s₂/12s₂ の全域
  センサス (v ∈ [2,60] 全 c + スポット v ∈ {100,150,200})・センサス
  最悪点のアンカー一致。G7 はスライス清浄性・真の行0恒等式 d₁₁(0) =
  s₃−11s₂+55s₁−165s₀ (M=7)・d₁₂(0) = s₃−12s₂+66s₁−220s₀ (M=8) の独立
  割差検証 (v ∈ [2,20] 全 c)・行0正値性 (位数 0..3) と G-STEP bracket
  のセンサス (v ∈ [2,40] 全 c)・K8384-G7 erratum の数値確認
  (K8387/K8388 と同一の M=4 ブロック)。
---
