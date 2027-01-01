---
id: K8397
title: "CAPS クロス除数問題 Theorem DEXB0-ALLM (u=3 V-MONO コーナー分子 d_exact b0 = D_exact(2) が全 M ≥ 13 で正値・K8395 A8 の 13..24 帯域制限を解消・証明は d_exact b0 > 0 を正量除算で LHS > RHS に帰着させ、LHS > 1 を 17 単項式シフト証明書 (M → M+13・全係数非負・定数項 58838598932977299469824000) で・RHS ≤ 52/175 < 1 を h(x) = (2x+1)(2x+2)/((3x+1)(3x+2)(3x+3)) の単調減少 5 単項式シフト証明書 (x → x+16・定数項 9543528) で閉じる二段構え・4 コーナー点 Br_u 正値の 6 単項式シフト証明書 (定数 238552500/48869760/61968672/186672096)・Psi 比の階乗消去恒等式 F' = (4M+9)(4M+10)(4M+11)(4M+12)(2M+7)(2M+8)/((3M+6)(3M+7)(3M+8)(3M+10)(3M+11)(3M+12))・M ∈ {13..16} は K8395 pinned D_exact b0 値と tie・エンジン corner identity margin(3,3)/margin(2,2) = NUM_X(2)/DEN_X(2) で接続) — u=3 証明書ファミリーの M 依存構造で V-MONO 錨点が全 M で正と確定"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, closed-forms, general-m-closed-form, all-m-theorem, finite-all-m-certificate, shifted-1d-certificates, v-monotonicity, d-exact-closed-form, corner-closed-forms, k8395-band-restriction-discharged, m-dependence-structure]
relations:
  - extends K8395
  - extends K8394
  - extends K8388
  - extends K8384
  - related K8396
  - related K8393
artifacts:
  - research/experiments/caps-m4row-rawstep3-dexb0allm-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-dexb0allm-20270101/scripts/verify_rawstep3_dexb0allm.py
  - research/experiments/caps-m4row-rawstep3-dexb0allm-20270101/output/rawstep3_dexb0allm_verification.json
  - research/experiments/caps-m4row-rawstep3-dexb0allm-20270101/MANIFEST.sha256
scope: |
  K8395 (RAW-STEP-3-B0-ALLM/M13..M16) の A8 ゲートは d_exact b0 閉形式
  (2 項差) の正値性を M ∈ 13..24 でのみ検証し、全 M 正値は意図的に
  主張しなかった。本項がその帯域制限を解消した: **d_exact b0(M) > 0
  が全 M ≥ 13 で全称証明された** (Theorem DEXB0-ALLM)。d_exact b0 =
  D_exact(2) = NUM_X(2) − DEN_X(2) は u=3 RAW-STEP-3 プログラムの
  V-MONO コーナー分子 (錨ステップ (v,c) = (2,2) → (3,3)・
  margin(v+1,v+1)/margin(v,v) = NUM_X(v)/DEN_X(v)・K8388/K8394/K8395
  系譜)。記号は K8384/K8388/K8395 と同一。

  **証明チェーン (全ステップ機械検証・657 チェック・0 失敗・0.8 秒・
  決定論的・stdlib のみ・厳密 Fraction)**:
  (D1) 恒等式: d_exact b0 = 990·p₃·Ψ₃(3,3)Ψ₂(2,2) − 32760·p₂·
  Ψ₃(2,2)Ψ₂(3,3) (p₃ = (3T₃)!/(2T₃)!・p₂ = (3T₂)!/(2T₂)!・
  T₂ = M+3・T₃ = M+4)。M ∈ 13..24 で Ψ 表構築と恒等・M ∈ {13..16}
  は K8395 の pinned D_exact b0 値と tie・NumL_a エンジンとは
  corner identity margin(3,3)/margin(2,2) = NUM_X(2)/DEN_X(2) で接続。
  (D2) 4 コーナー点 (3,3,3)/(2,2,2)/(3,2,2)/(2,3,3) はいずれも
  M ≥ 13 で B=0 領域内で Ψ_u = (tv+t−4)!/(tv)!·Br_u が成立し、
  Br_u の各点値は**全 M ≥ 13 で正**: シフト 1D 証明書 (M → M+13)・
  各 6 単項式・全係数非負・定数項 238552500/48869760/61968672/
  186672096 > 0 (stdlib 辞書演算で再導出・M ∈ 13..30 の整数閉形式
  と cross-tie)。
  (D3) d_exact b0 > 0 ⟺ LHS > RHS (正量 32760·p₂·Ψ₃(2,2)Ψ₂(3,3) で
  除算)。LHS = Ψ₃(3,3)Ψ₂(2,2)/(Ψ₃(2,2)Ψ₂(3,3))・RHS =
  (32760/990)·p₂/p₃。階乗消去により LHS = F'·Br₃(3,3)Br₂(2,2)/
  (Br₃(2,2)Br₂(3,3))・F' = (4M+9)(4M+10)(4M+11)(4M+12)(2M+7)(2M+8)/
  ((3M+6)(3M+7)(3M+8)(3M+10)(3M+11)(3M+12))。LHS ≥ 1 ⟺ N(M) :=
  fnum·Br₃(3,3)Br₂(2,2) − fden·Br₃(2,2)Br₂(3,3) ≥ 0 で、N は
  **シフト 1D 全 M 証明書を持つ: M → M+13 でちょうど 17 単項式・
  全係数非負・定数項 58838598932977299469824000 > 0**。よって
  LHS > 1 (全 M ≥ 13)。
  (D4) p₂/p₃ = (2T₂+1)(2T₂+2)/((3T₂+1)(3T₂+2)(3T₂+3)) =: h(T₂) は
  x ≥ 16 で単調減少 (シフト証明書 x → x+16・5 単項式・全係数非負・
  定数項 9543528 > 0)。よって RHS(M) ≤ RHS(13) = **52/175 < 1**
  (全 M ≥ 13)。
  (D5) LHS > 1 > 52/175 ≥ RHS ⟹ **d_exact b0 > 0 (全 M ≥ 13)**。∎
  M ∈ 13..60 で直接厳密確認も実施 (D5)。

  **位置づけ**: K8396 (0330z レーン) が u=4 証明書ファミリー
  (Δ₄・D4_exact・Ψ₃/Ψ₄) の M 依存構造調査を開始したのと対称に、
  本項は u=3 ファミリーの V-MONO 錨点 (d_exact b0) の全 M 正値を
  確定した。u=3 の残る M 依存構造課題は Δ (R-MONO 比較多項式) の
  象限全非負性と Ψ 象限の全 M 非負性 (K8394 は M ∈ {9..12} で
  確認済み・一般 M は未着手)。

  **u=4 への横断ノート (定理ではなく観測・0330z レーンの K8396
  プログラムへの提供)**: Br₄−Br₃ も全 M シフト証明書を持つ。
  領域 4v+c ≤ M−1・v ≥ 2 を v_actual = v+2・M = g+4v+c+9 と
  パラメータ化すると Br₄−Br₃ は (g,v,c) の 95 単項式多項式で
  **全係数非負・定数項 5009160 > 0** (sympy 導出・u=3 の補題 G
  (K8395 A3) と完全に同型)。K8396 の候補 (a)-(d) ルートとは独立な
  B=0 領域ルートの要となる。本項では証明・出版しない (0330z
  レーンの RAW-STEP-4 プログラムと重複回避)。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep3-dexb0allm-20270101/
  (README.md・scripts/verify_rawstep3_dexb0allm.py・output/
  rawstep3_dexb0allm_verification.json・MANIFEST.sha256):
  5 ゲート 657 チェック・0 失敗・ALL GATES PASS・決定論的 (2 回
  再実行で出力 md5 完全一致)・0.8 秒・stdlib のみ・厳密 Fraction。
  D1-IDENT (40): Ψ 表構築との恒等 (M ∈ 13..24)・K8395 pinned tie
  (M ∈ {13..16})・エンジン corner identity (M ∈ 13..24)。
  D2-BRPOS (228): Br_poly1d (stdlib 1D 辞書演算) と整数閉形式の
  cross-tie (M ∈ 13..30・4 点)・シフト証明書 (各 6 単項式・全非負・
  定数項 pinned)・Ψ 4 点値の表 vs 閉形式 tie と正値 (M ∈ 13..30)。
  D3-LHS1 (50): fnum/fden (線形形積)・N の辞書再導出と直接整数計算
  cross-tie (M ∈ 13..30)・シフト証明書 (17 単項式・全非負・定数項
  58838598932977299469824000)・LHS > 1 の厳密分数グリッド
  (M ∈ 13..40)。D4-RHS (147): h 単調性の直接検査 (x ∈ 16..60) と
  シフト証明書 (5 単項式・定数項 9543528)・RHS(13) = 52/175 < 1・
  RHS ≤ 52/175 グリッド (M ∈ 13..60)。D5-FINAL (192): チェーン
  組立 (LHS > 1 > RHS・M ∈ 13..60) と d_exact b0 直接正値
  (M ∈ 13..60)。
---
