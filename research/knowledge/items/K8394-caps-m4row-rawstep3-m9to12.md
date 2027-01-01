---
id: K8394
title: "CAPS クロス除数問題 m=9〜m=12 行: Theorems RAW-STEP-3-M9/M10/M11/M12 (予想 RAW-STEP-3 の M ∈ {9,10,11,12} の 4 スライス一括全称証明 s₃ > 13/14/15/16·s₂・全 v ≥ 2・全 c ∈ [0,v]・a = 10v−c+10 〜 13v−c+13・マルチスライス単一キット (K8391/K8392 precedent)・一般 M 閉形式から構築した Ψ₂/Ψ₃ 象限 Newton 証明書 e₀=1 + ストリップ c=v + M 非依存 Δ の象限証明書 e₀=0 + V-MONO deg-41/44/47/50 証明書・一様鋭意達成定数 margin ≥ 5164481/1235124・6682718/1367465・45469/8052・3959569/612810 (等号は (2,2) のみ・アンカー盤面 a=28/31/34/37 は K8392 の RAW-STEP-4 アンカーと一致)・スライス全域清浄・真の行0エントリ恒等式 d₁₃(0)〜d₁₆(0) の独立 divided-difference 検証) — 予想 RAW-STEP-3 が M ∈ {0..12} で完全解決・D(p,3) 全行正値が M ∈ {0..12} で無条件確定・K8392 の D(p,4) M ∈ {9..12} 条件を解消し D(p,4) 全行正値が証明済み帯域 M ∈ {5..12} 全域で無条件確定"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m9-row, m10-row, m11-row, m12-row, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, fourth-beyond-column, d-p-3, d-p-4, closed-forms, general-m-closed-form, r-monotonicity, v-monotonicity, quadrant-coordinates, strip-certificates, 2d-newton-certificates, 1d-newton-certificates, sharp-attained-constant, m-independent-comparison, row0-newton-entries, multi-slice-kit, rawstep3-m0123456789101112-complete, k8392-condition-discharged]
relations:
  - extends K8393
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
  - related K8392
  - related K8391
  - related K8390
artifacts:
  - research/experiments/caps-m4row-rawstep3-m9to12-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-m9to12-20270101/scripts/verify_rawstep3_m9to12.py
  - research/experiments/caps-m4row-rawstep3-m9to12-20270101/output/rawstep3_m9to12_verification.json
  - research/experiments/caps-m4row-rawstep3-m9to12-20270101/MANIFEST.sha256
scope: |
  K8393 (RAW-STEP-3-M7/M8) に続き、**M ∈ {9,10,11,12} の 4 スライスを
  マルチスライス単一キットで一括全称証明**した (K8391/K8392
  precedent・claim は 0415z レーンが 0a40ef55 で先行取得・K8392 log
  「次の候補」に RAW-STEP-3-M9..M12 は含まれないことを確認済み)。
  記号は K8365/K8384/K8388/K8393 と同一 (s_u = NumL_a(a, M+1+u, v)・
  M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・c = v−r・t = M+1+u・
  w = (M−1)v−c−u)。

  **定理 RAW-STEP-3-M9 (全称)**: s₃ > 13s₂・全 M=9 盤面 (全 v ≥ 2・
  全 c ∈ [0,v]・a = 10v−c+10 ∈ [9v+10, 10v+10])。一様鋭意達成定数つき:
  margin := s₃/(13s₂) ≥ **5164481/1235124** (≈ 4.18064)・
  s₃/s₂ ≥ 67138253/1235124・**等号成立は (v,c) = (2,2) (盤面 a=28)
  のみ**。

  **定理 RAW-STEP-3-M10 (全称)**: s₃ > 14s₂・a = 11v−c+11。
  margin ≥ **6682718/1367465** (≈ 4.88623)・s₃/s₂ ≥ 93558052/1367465・
  等号は (2,2) (a=31) のみ。

  **定理 RAW-STEP-3-M11 (全称)**: s₃ > 15s₂・a = 12v−c+12。
  margin ≥ **45469/8052** (≈ 5.64687)・s₃/s₂ ≥ 682035/8052・
  等号は (2,2) (a=34) のみ。

  **定理 RAW-STEP-3-M12 (全称)**: s₃ > 16s₂・a = 13v−c+13。
  margin ≥ **3959569/612810** (≈ 6.46245)・s₃/s₂ ≥ 63353104/612810・
  等号は (2,2) (a=37) のみ。

  **4 アンカー盤面 a=28/31/34/37 は同一 M の RAW-STEP-4 アンカー
  (K8392) と一致**。M ∈ {9..12} は K8380 センサスの未網羅帯域で、
  最初の証拠は K8392 G7 の裏付けセンサス (v ∈ [2,40] で 0 違反) のみ
  だったが、本項が**初の完全な結果**を与える (検証帯域は v ∈ [2,60]
  全 c + スポット v ∈ {100,150,200})。

  **両スライスとも全域清浄** (反例ゼロ・a 閾値なし・境界盤面なし・
  最小 a = 28/31/34/37 はアンカー盤面そのもの)。
  K8380〜K8384・K8387・K8388・K8393 と合わせ、**予想 RAW-STEP-3 は
  M ∈ {0..12} で完全解決** (M ≥ 13 は未着手・センサスなし)。

  証明チェーン (全ステップ機械検証・厳密 Fraction・閉形式は K8384
  scope 記録の一般 M 閉形式から構築・アーキテクチャは K8388/K8393
  と完全不変・マルチスライス単一キット):
  (P1) 閉形式: s₂ = (T₂v)!/(2v+c+2)!·Ψ₂・s₃ = (T₃v)!/(3v+c+3)!·Ψ₃
  (T₂ = M+3・T₃ = M+4)。v ∈ [2,40] 全 c + スポット v ∈ {60,80,100}
  で生エンジンと恒等的に一致 (0 不一致)。
  (P2) margin 恒等式。
  (P3) Ψ₂, Ψ₃ > 0: **象限座標 v = c+1+e** の 2D Newton 証明書
  (Ψ₂: 次数 12..15・全 91/105/120/136 非零 b ≥ 0・b₀₀ =
  5897212870348800/335706686822707200/20330951114996121600/
  1306823176600381440000。Ψ₃: 次数 13..16・全 105/120/136/153 非零・
  b₀₀ = 270941934290227200/16833654478242201600/
  1103979971668654080000/76352980173611581440000) が c ≤ v−1 を、
  ストリップ c = v (v₀ = 2・全 b ≥ 0) が c = v を閉じる (被覆網羅・
  機械検査)。**オフセットは M=3〜M=12 で e₀ = 1 に停滞継続**。
  (P4) R-MONO (**Δ は M 非依存のまま**): Δ の象限証明書は **offset-0
  (v = c+e) で全非負** (次数 26/28/30/32・全 378/435/496/561 非零
  b ≥ 0・b₀₀ = 35793035117199360000/6514332391330283520000/
  1368009802179359539200000/328322352523046289408000000) で c ≤ v
  全域を 1 枚で被覆・ストリップ不要。Δ 比較多項式の M 非依存性は
  M ∈ {1..12} で確認済みに拡張。
  (P5) V-MONO: v₀ = 2 の 1D Newton 証明書は**全係数非負** (次数
  41/44/47/50・全 42/45/48/51 係数)。
  (P6) FINAL: v ≥ 2 で margin(v,c) > margin(v,v) > … > margin(2,2)
  > 1 (等号は (2,2) のみ)。∎ 直接整数センサス (v ∈ [2,60] 全 c・
  スポット v ∈ {100,150,200}) でも全点で一様整数形
  (den·s₃ ≥ num·(M+4)·s₂) と s₃ > (M+4)s₂ が成立・センサス最悪点は
  アンカー (2,2) と一致 (4 スライスすべて)。

  **行0系 (G7)**: K8365 TAIL-BINOMIAL の行0エントリ D(M+1,3) により
  **d₁₃(0) = s₃−13s₂+78s₁−286s₀** (M=9)・**d₁₄(0) = s₃−14s₂+91s₁−
  364s₀** (M=10)・**d₁₅(0) = s₃−15s₂+105s₁−455s₀** (M=11)・
  **d₁₆(0) = s₃−16s₂+120s₁−560s₀** (M=12)。独立割差導出と
  v ∈ [2,20] 全 c で恒等的に検証 (0 不一致)。**各行0エントリ > 0 は
  無条件**に従属: 本定理が s₃−(M+4)s₂ > 0 を与え、G-STEP
  (K8367/K8368) が s₁ > (M+2)s₀ を与えるので、s₁/s₀ bracket は正
  (78(s₁−(11/3)s₀)・91(s₁−4s₀)・35(3s₁−13s₀)・40(3s₁−14s₀))。

  **系1 (D(p,3) 全行正値・M ∈ {0..12} 無条件確定)**: K8365
  ROW-0-DOMINANCE (i) により、**M ∈ {0..12} の全盤面 (すなわち
  ⌊(a−1)/(v+1)⌋ ≤ 12 を満たす全 (v,a)) で第 3 beyond 列 D(p,3) の
  全行正値性が無条件に確定した** (M ≥ 13 は RAW-STEP-3 スライスが
  未解決のため条件付きのまま)。

  **系2 (K8392 の D(p,4) M ∈ {9..12} 条件の解消・D(p,4) 証明済み
  帯域 M ∈ {5..12} 全域無条件化)**: K8392 は D(p,4) の帰結を
  M ∈ {9..12} では「RAW-STEP-3-M9..M12 に条件付き」と記録していた。
  本項がその条件を解消する: M ∈ {9..12} の行0は Newton 位数 4 まで正
  (位数 0..2 は BFP-ALL/G-STEP/RAW-STEP-2 全称で無条件・位数 3 は
  本定理 + G-STEP・位数 4 は RAW-STEP-4-M9..M12 (K8392) +
  RAW-STEP-2 bracket (還元定数 728/910/1120/1360 を K8392 が機械
  検証済み) で無条件)。よって **D(p,4) 全行正値が M ∈ {9..12} で
  無条件確定**し、K8390 (M=5)・K8391+K8388 (M=6)・K8393 (M=7/M=8)
  と合わせ **D(p,4) は RAW-STEP-4 証明済み帯域 M ∈ {5..12} 全域で
  無条件確定**となった。

  **観測 (定理ではない)**: u=3 アンカー margin は公開帯域 M=6..12
  で狭義単調増加 (2.38994 → 2.93301 → 3.53007 → 4.18064 →
  4.88623 → 5.64687 → 6.46245)。K8392 が u=4 で記録したアンカー
  単調性と対応する。

  **検証キット**: verify_rawstep3_m9to12.py・7 ゲート × 4 スライス・
  **96,500 チェック・0 失敗・ALL GATES PASS** (決定論的・再実行で
  全数値完全一致・実行時間のみ変動 ~30.4 秒・標準ライブラリのみ・
  厳密 Fraction)。スライス別 23,855/24,027/24,211/24,407 チェック。
  ゲート論理は K8388/K8393 と完全不変 (G1: TAIL-5TERM 検査・公刊値
  6 点エンジン接続・M ∈ {1,2,3,4} 閉形式交叉回帰。G7: 真の行0恒等式
  の独立割差検証・行0正値性 (位数 0..3) と G-STEP bracket のセンサス・
  K8384-G7 erratum の数値確認)。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep3-m9to12-20270101/
  (README.md・scripts/verify_rawstep3_m9to12.py・output/
  rawstep3_m9to12_verification.json・MANIFEST.sha256): 7 ゲート × 4
  スライス 96,500 チェック・0 失敗・ALL GATES PASS・決定論的
  (再実行で全数値完全一致・elapsed のみ変動)。G2 は一般 M 閉形式から
  構築した s₂・s₃を v ∈ [2,40] 全 c + スポットで生エンジンと恒等
  検証 (スライスごと)。G3 は Ψ₂・Ψ₃ の象限 2D 証明書 (b テーブル包除
  再導出・全非零係数 pinned・e₀ = 1)・ストリップ c=v 各 1 本 (b リスト
  全 pinned・v₀ = 2)・被覆の網羅性を全点で機械検査。G4 は margin
  恒等式・R-MONO 等価性 iff・Δ の offset-0 象限 (全 378/435/496/561
  非零係数 pinned・全非負) 証明書・ステップ被覆機械検査・狭義 c 単調性
  グリッド。G5 はコーナー比恒等式・D_exact の 1D Newton 証明書 (次数
  41/44/47/50・全係数 pinned・v₀ = 2)・狭義 v 単調性グリッド・
  コーナーチェーン。G6 は 4 アンカーの厳密 Fraction・アセンブリ
  (v ∈ [2,80] 全 c)・strict-uniform・一様整数形と直接 s₃ > (M+4)s₂
  の全域センサス (v ∈ [2,60] 全 c + スポット v ∈ {100,150,200})・
  センサス最悪点のアンカー一致 (4 スライスすべて)。G7 はスライス
  清浄性・真の行0恒等式 d₁₃(0)〜d₁₆(0) の独立割差検証 (v ∈ [2,20]
  全 c)・行0正値性 (位数 0..3) と G-STEP bracket のセンサス
  (v ∈ [2,40] 全 c)・K8384-G7 erratum の数値確認 (K8387/K8388/K8393
  と同一の M=4 ブロック)。
---
