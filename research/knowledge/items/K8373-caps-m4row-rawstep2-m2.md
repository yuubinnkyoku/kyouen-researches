---
id: K8373
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-2-M2 (予想 RAW-STEP-2 の M=2 スライス全称証明 s₂ > 5s₁・全 v ≥ 2・全 r ∈ [0,v]) と構造補題 (Br₂ > Br₁・Br₂ > 4Q3'₂・同値変形 W₂(Br₂/Br₁)(1−τ₂)/(1−τ₁) > M+3) — 第 2 beyond 列 D(p,2) の M=2 スライス閉包・帰結 G-CONV/g-ascent-2 の条件付き確定"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep2, second-beyond-column, d-p-2, row-0-dominance, g-conv, g-ascent, tail-binomial, polynomial-certificates, 2d-newton-certificates, correction-telescope, case-split-m2, m-ge-3-structure]
relations:
  - extends K8365
  - extends K8366
  - extends K8368
  - related K8362
  - related K8367
artifacts:
  - research/experiments/caps-m4row-rawstep2-m2-20270101/README.md
  - research/experiments/caps-m4row-rawstep2-m2-20270101/scripts/verify_rawstep2_m2.py
  - research/experiments/caps-m4row-rawstep2-m2-20270101/output/rawstep2_m2_verification.json
  - research/experiments/caps-m4row-rawstep2-m2-20270101/MANIFEST.sha256
scope: |
  K8368 (G-STEP 完全解決) の次標的リスト「第 2 beyond 列 D(p,2) の全行
  正値性」の第 1 歩。K8365 ROW-0-DOMINANCE (i) n=2 により列 2 全行正値性
  は行 0 の第 3 Newton 係数 d_{M+3}(0) = s₂ − (M+3)s₁ + C(M+3,2)s₀ > 0
  (G-CONV) に帰着し、s₀ 係数が正なので **RAW-STEP-2 (s₂ > (M+3)s₁) は
  G-CONV の従属十分条件** (G-STEP の同値形 s₁ > (M+2)s₀ の u シフト
  そのもの)。さらに (M+3)/2 < M+3 より g-ascent 第 2 歩
  g(M+3) > g(M+2) も従属。記号は K8365/K8368 と同一
  (s_u = NumL_a(M+1+u, v)・M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・
  c = v−r・TAIL-5TERM 分解 s_u = P_u·Br_u − corr_u)。

  **定理 RAW-STEP-2-M2 (全称・M = 2・全 v ≥ 2・全 r ∈ [0, v])**: s₂ > 5·s₁。
  証明チェーン (全ステップ機械検証):
  (P1) TAIL-5TERM より s₁ ≤ P₁Br₁ (corr_u ≥ 0)。
  (P2) corr₂ = t₅(2)(2 + (M+2)(M+3)/δ₂) (t₆(2)δ₂ 恒等式)・
  t₅(2) = P₂Q3'₂L₂・L₂ = δ₂^overline{5}/(tv₂−3)^overline{5}・
  Br₂ > 4Q3'₂ (part2₂+part3₂ = C0(v)+r·t₂R3'₂・C0 Newton 証明書
  at v0=2) ⟹ τ₂ ≤ rb2x = 2(d+1)(d+2)(d+3)(d+4)(d+10)/
  (4(tv₂−3)(tv₂−2)(tv₂−1)tv₂(tv₂+1)) (δ キャンセル正確恒等式・
  d = δ₂ = 3v−2−r・tv₂ = 5v)。
  (P3) rb2x は δ₂ 増加 ⟹ r 減少、W₂ 下界因子 F₀ = (4v+1)/(2v+2)・
  F_v = (5v+1)/(3v+2) は r 増加 ⟹ 最悪 r = 0。
  (P4) W₂ = P₂/P₁ = Π_{i=0}^{v}(N₁−3+i)/(c+v+2+i) (K8366 hockey-stick
  u シフト望遠鏡)・因子 i 減少 (F_i−F_{i+1} = (N₁−c−v−5)/(...) > 0)
  ⟹ W₂ ≥ F₀·F_v^v ≥ Wb(3) = 6656/1331 (全 v ≥ 3)。
  (P5) Br₂/Br₁ ≥ 2: Br₂−2Br₁ は r 線形 ⟹ 端点最小化・両端点
  多項式 E0(v), EV(v) は v0=2 Newton 係数全非負・定数項正。
  (P6) rb2x(v, r=0) ≤ rb2x(3) = 187/1456 (v0=3 交叉乗算証明書)。
  (P7) Wb(3)·2·(1−187/1456) = 81216/9317 > 5 (厳密定数)・
  v = 2 (r ∈ {0,1,2}) は有限厳密検査。
  ⟹ s₂ ≥ P₂Br₂(1−rb2x) > 5P₁Br₁ ≥ 5s₁。

  **構造補題 (全 M ≥ 2・証明済み)**: Br₂ > Br₁ > 0
  (Br₂−Br₁ = A(M,v)r+B(M,v)・2D Newton 証明書 at (2,2)・A(2,2)=6960・
  B(2,2)=16296)、Br₂ > 4Q3'₂ (M ≥ 3 は w₂ ≥ v−2 ≥ 0・M=2 は証明書)、
  正確な同値変形 RAW-STEP-2 ⟺ W₂(Br₂/Br₁)(1−τ₂)/(1−τ₁) > M+3
  (s₁ > 0 は G-STEP (K8368) より 1−τ₁ > 0)、τ_u 分解 + L_u
  rising-factorial 閉形式 (u ∈ {1,2})。

  **帰結 (条件付き)**: M=2 において RAW-STEP-2 ⟹ G-CONV ⟹
  (K8365 (i) n=2 + COL1-AFFINE) 第 2 beyond 列 D(p,2) の全行正値性・
  かつ g-ascent-2 g(M+3) > g(M+2) (重み恒等式
  (M+3)^{(M+1)} = ((M+3)/2)(M+2)^{(M+1)} 経由)。G-CONV・g-ascent-2 の
  全称形 (全 M) は conjecture のまま (M=0/M1/M≥3 は下記未解決)。

  **スコープ外 (明示)**: M = 0 / M = 1 スライス (粗い十分条件は失敗:
  M0 worst suff 0.156 at (40,6,0,5)・M1 (4,6,1,0) suff 0.741 —
  K8368 G-STEP-M0/M1 型の閉形式処理が必要)、M ≥ 3 の per-M ratio
  証明書 (シャープチェーン最悪点 (v,M,r) = (2,3,0)・マージン
  6811/6864 [rb1 落とし版] / 47677/47476 [rb1 込み版] — ratio ≥ 1
  まで届いている・ρ(M) 下界と Wb 成長比較で閉じ得る)、交差列 n ≥ n₀
  (C2-ii)、行 0 Newton 係数の全称決定 (K8364 接続)、g 尾単峰性。
  11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS adjudication
  は chain owner 専権。
evidence: |
  機械検証キット scripts/verify_rawstep2_m2.py (標準ライブラリのみ・
  厳密整数/Fraction・fail-closed・@gate 構成・決定論的・外部データ
  非依存・K8368 キットと同一エンジン): **6 ゲート 94,744 チェック・
  0 失敗・ALL GATES PASS (13.6 秒・再実行で完全一致)**。G1-REG 3,566
  (エンジン回帰: アンカー (7,2,2,0) s₁/s₀ = 3836/195・s₂/(5s₁) =
  5235/3836・TAIL-5TERM) / G2-CENSUS 13,467 (RAW-STEP-2・G-CONV
  センサス 0 違反・D(p,2) 全行直接検査) / G3-REDUCE 4,735 (RAW⟹G-CONV
  帰結・重み恒等式・g-ascent-2 同値) / G4-STRUCT 44,272 (W₂ 望遠鏡
  恒等式・因子単調・τ_u/L_u 恒等式・Br₂−Br₁ の r 線形性・
  part2₂+part3₂ 恒等式) / G5-M2CERT 9,820 (E0/EV Newton 証明書・
  C0 証明書・rb2x 閉形式・rb2x(v) ≤ 187/1456 証明書・F₀/F_v 単調
  (階差 6/((2v+2)(2v+4))・7/((3v+2)(3v+5)))・Wb(3) = 6656/1331・
  最終 81216/9317 > 5・v=2 有限検査 a ∈ {7,8,9}) / G6-M2P-STRUCT
  45,348 (A/B 2D Newton 証明書 6960/16296・M ≥ 3 で Br₂ > 4Q3'₂・
  同値変形恒等式・M ≥ 3 シャープチェーンセンサス最悪点 (2,3,0)
  記録)。
  センサス (computation・証明ではない): RAW-STEP-2 と G-CONV は
  v ∈ [2,16]×a ∈ [6,120]・v=2×a ∈ [6,900]・v ∈ {3,4,5}×a ∈ [6,400]
  で違反ゼロ・最悪マージン RAW 5235/3836・G-CONV 5625/3836・ともに
  アンカー (7,2,2,0) (G-STEP と同じ最悪点)。
  check.py / build.py は未実行 (PC 到達不可・その旨明記)。
notes: |
  セッション来歴: 0130z fast lane (2027-01-01)。K8368 の次標的
  リストから「第 2 beyond 列 D(p,2)」を選定 (search_code で他レーン
  未着手を確認)。K番号は仮番号 — K8372 が 0111z レーンの log
  (exitL43 predict) で出版予約済みのため K8373 を使用 (main 衝突時は
  再採番)。M=2 スライスの本質: (a) τ₂ の δ キャンセルにより
  rb2x が d の有理関数として閉じること、(b) Br₂−2Br₁ の r 線形性に
  より端点 Newton 証明書 2 枚で比 ≥ 2 が全称化できること、
  (c) W₂ 望遠鏡の下界 Wb(3) = 6656/1331 が (81216/9317)/5 = 1.7418…
  の要求を満たすこと。M ≥ 3 は粗い定数比較では閉じないが、
  シャープチェーン (rb1 込み) の最悪点 (2,3,0) マージン 47677/47476
  は ratio ≥ 1 まで届いており、per-M ratio 証明書 ρ(M) と Wb(M)
  成長比較で閉じ得る (最有力次標的)。M = 0 / M = 1 は閉形式処理が
  必要。閉じれば G-CONV 全称 ⟹ D(p,2) 全行正値性が K8368 の
  D(p,1) と同型で確定し、beyond 列ラダー D(p,n) の n=2 段が完成。
