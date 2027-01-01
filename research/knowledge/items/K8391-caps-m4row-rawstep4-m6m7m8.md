---
id: K8391
title: "CAPS クロス除数問題 m=4 行: Theorems RAW-STEP-4-M6/M7/M8 (RAW-STEP-4 のセンサス清浄帯域残り 3 スライスを一括全称証明・マルチスライスキットは K8374 precedent): s₄ > 11s₃ (M=6・a = 7v−c+7・margin ≥ 30654907/23193336 ≈ 1.3217)・s₄ > 12s₃ (M=7・a = 8v−c+8・margin ≥ 5524477157/3467012248 ≈ 1.5934)・s₄ > 13s₃ (M=8・a = 9v−c+9・margin ≥ 42492852200/22490229027 ≈ 1.8894)・全 v ≥ 2・全 c ∈ [0,v]・等号はいずれも (2,2) (a = 19/22/25) のみ・全アンカーが K8389 センサス最悪 margin と厳密一致・Ψ₃/Ψ₄ 象限証明書 e₀=1 (停滞継続・M=6 の Ψ₃ は K8388 ピンと恒等)・Δ₄ offset-0 単枚全非負・D₄-exact 全係数非負 (deg 36/39/42) — **K8390 (M=5) と合わせ予想 RAW-STEP-4-M≥5 の清浄帯域 M ∈ {5..8} が全スライス証明完了**・行0位数4エントリ d_{M+5}(0) の無条件正値性 (RAW-STEP-2 全称 K8377 による bracket 還元)・D(p,4) は M=6 で無条件・M ∈ {7,8} は RAW-STEP-3-M7/M8 に条件付き"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep4, rawstep4-family, multi-slice-kit, fourth-beyond-column, d-p-4, closed-forms, general-m-closed-form, r-monotonicity, v-monotonicity, quadrant-coordinates, strip-certificates, 2d-newton-certificates, 1d-newton-certificates, sharp-attained-constant, row0-newton-entries, clean-band-complete, conjecture-rawstep4-m5-plus]
relations:
  - extends K8390
  - extends K8389
  - extends K8388
  - extends K8384
  - extends K8380
  - extends K8377
  - extends K8374
  - extends K8365
artifacts:
  - research/experiments/caps-m4row-rawstep4-m6m7m8-20270101/README.md
  - research/experiments/caps-m4row-rawstep4-m6m7m8-20270101/scripts/verify_rawstep4_m6m7m8.py
  - research/experiments/caps-m4row-rawstep4-m6m7m8-20270101/output/rawstep4_m6m7m8_verification.json
  - research/experiments/caps-m4row-rawstep4-m6m7m8-20270101/MANIFEST.sha256
scope: |
  K8390 (RAW-STEP-4-M5) に続き、K8389 センサスで清浄と確認されていた
  残り 3 スライス M ∈ {6,7,8} を**1 つのマルチスライスキットで一括
  全称証明**した (K8374 RAW-STEP-2-M3-M6 の precedent 形式)。
  **K8390 と合わせ、予想 RAW-STEP-4-M≥5 の清浄帯域 M ∈ {5..8} が
  全スライス証明完了**。残る一般 M ≥ 9 は予想のまま (M=8 まで証明書
  構造は不変で継続、M ≥ 9 のセンサス自体が未採取)。

  **定理 RAW-STEP-4-Mk (全称・k ∈ {6,7,8}・全 v ≥ 2・全 c ∈ [0,v]・
  a = (k+1)v−c+(k+1))**: s₄ > (k+5)s₃。さらに**一様鋭意達成定数**つき:
  - M=6: margin := s₄/(11s₃) ≥ **30654907/23193336** (≈ 1.32171)・
    s₄/s₃ ≥ 337203977/23193336・等号は (2,2) (a=19) のみ
  - M=7: margin := s₄/(12s₃) ≥ **5524477157/3467012248** (≈ 1.59344)・
    s₄/s₃ ≥ 66293725884/3467012248・等号は (2,2) (a=22) のみ
  - M=8: margin := s₄/(13s₃) ≥ **42492852200/22490229027** (≈ 1.88939)・
    s₄/s₃ ≥ 552407078600/22490229027・等号は (2,2) (a=25) のみ
  3 つのアンカーはいずれも **K8389 センサス S3_clean の最悪 margin
  と厳密に一致**。各スライスは全域清浄。

  証明チェーン (スライス毎・全ステップ機械検証・厳密 Fraction・閉形式
  は K8384 一般 M 閉形式の u=4 (t = M+5) で構築):
  (P1) 閉形式: s₃ = ((M+4)v)!/(3v+c+3)!·Ψ₃・s₄ = ((M+5)v)!/(4v+c+4)!·Ψ₄。
  v ∈ [2,40] 全 c + スポット v ∈ {60,80,100} で生エンジンと恒等 (0 不一致)。
  (P2) margin 恒等式。
  (P3) Ψ₃, Ψ₄ > 0: 象限座標 v = c+1+e の 2D Newton 証明書 (Ψ₃ 次数
  10/11/12・b₀₀ = 1533922790400/82252717747200/4601917819699200。
  Ψ₄ 次数 11/12/13・b₀₀ = 54094129689600/3306622769049600/
  206177181757747200。全非零 b ≥ 0) + ストリップ c=v (v₀ = 2・全
  b ≥ 0)・被覆網羅機械検査。**オフセットは e₀ = 1 に停滞継続**
  (M=3〜M=8 すべて)。**M=6 の Ψ₃ 証明書は公開済み K8388 ピンと恒等**
  (G1 横断検証)。
  (P4) R-MONO: Δ₄ = (4v+c+5)·Ψ₄(v,c)·Ψ₃(v,c+1) − (3v+c+4)·Ψ₄(v,c+1)·
  Ψ₃(v,c) について margin(v,c+1) < margin(v,c) ⟺ Δ₄ > 0。
  **offset-0 象限で全非負** (次数 22/24/26・非零 276/325/378 個・
  b₀₀ = 2897001676800000/382404221337600000/59655058528665600000) で
  全ステップ c+1 ≤ v を 1 枚で被覆・ストリップ不要。b₀₀ > 0 により
  狭義正。
  (P5) V-MONO: D₄-exact の v₀ = 2 1D Newton 証明書は**全係数非負**
  (次数 36/39/42・37/40/43 係数)。コーナー比恒等式は NUM =
  Π_{k=1..M+5}((M+5)v+k)·Π_{k=4..7}(4v+k)·Ψ₄(v+1,v+1)·Ψ₃(v,v)、
  DEN = Π_{k=1..M+4}((M+4)v+k)·Π_{k=5..9}(5v+k)·Ψ₄(v,v)·Ψ₃(v+1,v+1)
  (v ∈ [2,25]・0 不一致)。
  (P6) FINAL: margin(v,c) ≥ margin(v,v) ≥ margin(2,2)・等号は (2,2) のみ。
  直接センサス (v ∈ [2,60] 全 c + スポット v ∈ {100,150,200}) で
  一様整数形・s₄ > (M+5)s₃ 全点成立・最悪点はアンカー (2,2)。

  **行0位数4系 (G7・スライス毎)**: 真の行0位数4エントリ
  d_{M+5}(0) = s₄−(M+5)s₃+C(M+5,2)s₂−C(M+5,3)s₁+C(M+5,4)s₀ を独立
  割差ルート (節点 M+1..M+5・×(M+5)!) と恒等検証。**d_{M+5}(0) > 0 は
  全 M ≥ 2 で無条件**: 分割 d_{M+5}(0) = (s₄−(M+5)s₃) + [C(M+5,2)s₂−
  C(M+5,3)s₁+C(M+5,4)s₀] の第1項は本定理から、第2項 (bracket) は
  **RAW-STEP-2 全称解決 (K8377: s₂ > (M+3)s₁・全 M ≥ 2)** から
  C(M+5,2)s₂−C(M+5,3)s₁+C(M+5,4)s₀ > (C(M+5,2)(M+3)−C(M+5,3))s₁ +
  C(M+5,4)s₀ > 0 (還元定数 330/440/572 と C(M+5,4) = 330/495/715 を
  G7 で機械検証)。

  **D(p,4) 系の条件構造 (正確に記述)**:
  - **M=6**: 行0の位数 0..4 正値がすべて無条件 (BFP-ALL + G-STEP +
    RAW-STEP-2 + RAW-STEP-3-M6 (K8388) + 本定理) → **K8365
    ROW-0-DOMINANCE(i) により第 4 beyond 列 D(p,4) の全行正値性が
    M=6 で無条件確定**。
  - **M ∈ {7,8}**: 位数4エントリ自体は無条件に正だが、行0の位数 4
    までの正値性には位数 3 = d_{M+4}(0) > 0 (すなわち
    RAW-STEP-3-M7/M8) が必要で、こちらは**未証明** (K8380 センサス
    と本キット G7 センサス v ∈ [2,40] で 0 違反の裏付けのみ)。
    よって M ∈ {7,8} の D(p,4) 全行正値性は **RAW-STEP-3-M7/M8 に
    条件付き**。M=7/M=8 は RAW-STEP-3 ラダーの次の標的として
    本キットの機械 (Ψ₂/Ψ₃ 証明書構造が M=6 まで停滞なしで続く) で
    直接解決可能見込み。

  **予想 RAW-STEP-4-M≥5 の状況**: 清浄帯域 M ∈ {5..8} 完全証明
  (K8390 + 本項目)。残り M ≥ 9: センサス未採取だが証明書構造は
  M=8 まで変化なし (e₀=1 停滞・Δ₄ offset-0 単枚・D₄-exact 全係数
  非負・アンカー (2,2))。M=9 以降のスライス証明は機械的に可能
  (次数と係数サイズが増えるのみ)。一般 M 一括の帰納証明 (Δ₄ の
  M 非依存構造の利用) が真の完結ルート。

  いつもの通り: check.py/build.py 未実行 (本セッションは PC 到達不可)・
  11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending
  scratch・WIN/LOSS adjudication は chain owner 専権。
evidence: |
  マルチスライス機械検証キット research/experiments/
  caps-m4row-rawstep4-m6m7m8-20270101/ (README.md・scripts/
  verify_rawstep4_m6m7m8.py・output/rawstep4_m6m7m8_verification.json・
  MANIFEST.sha256): 7 ゲート × 3 スライス **77,488 チェック・0 失敗・
  ALL GATES PASS・決定論的 (再実行で全数値完全一致・elapsed のみ変動)・
  stdlib のみ・厳密整数/Fraction・fail-closed (~12.8 秒)**。G1 は
  TAIL-5TERM 一般 u (u ∈ {0..4}) 恒等式 (3 スライス)・K8389 センサス
  接続 (M=0 反証盤面厳密値・3 アンカー・M ∈ {1..4} 全 18 枚境界盤面
  の違反再検証)・K8388 Ψ₃ ピン横断整合 (M=6)・クロス M 閉形式回帰。
  G2 は閉形式の生エンジン恒等検証 (3 スライス × v ∈ [2,40] 全 c +
  スポット)。G3 は Ψ₃・Ψ₄ の象限 2D 証明書 (b テーブル包除再導出・
  全非零係数 pinned・被覆網羅機械検査)・ストリップ c=v。G4 は
  margin 恒等式・R-MONO 等価性 iff・Δ₄ offset-0 象限 (全非零係数
  pinned・全非負)・ステップ被覆・狭義 c 単調性グリッド。G5 は
  コーナー比恒等式・D₄-exact 1D 証明書 (全係数 pinned・全非負)・
  狭義 v 単調性・コーナーチェーン。G6 は 3 アンカーの厳密 Fraction・
  アセンブリ (v ∈ [2,80])・strict-uniform・一様整数形と直接
  s₄ > (M+5)s₃ の全域センサス (v ∈ [2,60] 全 c + スポット
  v ∈ {100,150,200})・センサス最悪点のアンカー一致。G7 はスライス
  清浄性・真の行0位数4恒等式の独立割差検証 (節点 M+1..M+5)・行0
  正値性 (位数 0..4)・RAW-STEP-2 bracket とその還元形・G-STEP
  bracket のセンサス (v ∈ [2,40] 全 c)。
