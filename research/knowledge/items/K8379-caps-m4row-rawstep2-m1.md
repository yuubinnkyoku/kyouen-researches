---
id: K8379
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-2-M1 (予想 RAW-STEP-2 の M=1 スライス全称証明 s₂ > 4s₁・全 v ≥ 2・全 a = 2v−c+2 ≥ 6・閉形式 + R-MONO/V-MONO 象限座標 Newton 証明書・全域最小 margin(4,4) = 3464/2035) と Lemma S0CF-M1 (s₀ = 2(2v)!/c!·[2(2v−2)²−(2v+1)c−c²] > 0) — 予想 RAW-STEP-2 がフレームワーク領域 a ≥ 6 で全 M ≥ 0 完全解決"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep2, second-beyond-column, d-p-2, closed-forms, r-monotonicity, v-monotonicity, quadrant-coordinates, 2d-newton-certificates, 1d-newton-certificates, s0-closed-form, g-conv, g-ascent, m1-slice, rawstep2-complete]
relations:
  - extends K8378
  - extends K8377
  - extends K8373
  - extends K8374
  - extends K8367
  - extends K8368
  - extends K8365
artifacts:
  - research/experiments/caps-m4row-rawstep2-m1-20270101/README.md
  - research/experiments/caps-m4row-rawstep2-m1-20270101/scripts/verify_rawstep2_m1.py
  - research/experiments/caps-m4row-rawstep2-m1-20270101/output/rawstep2_m1_verification.json
  - research/experiments/caps-m4row-rawstep2-m1-20270101/MANIFEST.sha256
scope: |
  K8378 (RAW-STEP-2-M0) の次標的「M=1 スライス」を実行し、**M=1 スライス
  を全称証明**した。記号は K8365/K8368/K8373/K8377/K8378 と同一
  (s_u = NumL_a(a, 1+u, v)・M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・
  c = v−r・TAIL-5TERM 分解 s_u = P_u·Br_u − corr_u・corr_u = 2t₅+t₆)。

  **定理 RAW-STEP-2-M1 (全称・M = 1・全 v ≥ 2・全 c ∈ [0, min(v, 2v−4)]・
  a = 2v−c+2 ∈ [6, 2v+2])**: s₂ > 4s₁。K8378 (M=0)・K8373 (M=2)・
  K8374 (M ∈ [3,6])・K8377 (M ≥ 7) と合わせ、**予想 RAW-STEP-2 は
  フレームワーク領域 a ≥ 6 で全 M ≥ 0 について完全解決**した。

  証明チェーン (全ステップ機械検証・厳密 Fraction):
  (P1) 閉形式: E₁ = (3v)!/(v+c−2)!・E₂ = (4v)!/(2v+c−2)!・
  D₁′ = 3v(v+c−1)(v+c)(v+c+1)・D₂ = (2v+c−1)(2v+c)(2v+c+1)(2v+c+2) とし
  Ψ₁ = 4(3v)(3v−1)(3v−2)(3v−3) + 12(3v)(3v−1)(3v−2)
       − 3(c+1)(3v)(3v+1)(3v+2) − 6v(v+c)(v+c+1)(v+c+2)、
  Ψ₂ = 4(4v)(4v−1)(4v−2)(4v−3) + 24(4v)(4v−1)(4v−2)
       − 4(c+2)(4v+1)(4v+2)(4v+3) − 2D₂
       − 12(2v+c)(2v+c+1)(2v+c+2)
  のとき s₁ = E₁Ψ₁/D₁′・s₂ = E₂Ψ₂/D₂ (グリッド全域で恒等的に厳密)。
  (P2) margin := s₂/(4s₁) = Er·H₁/4・Er = (4v)!/(3v)!·(v+c−2)!/(2v+c−2)!・
  H₁ = Ψ₂D₁′/(Ψ₁D₂) (厳密代数)。
  (P3) Ψ₂ > 0: **象限座標 v = c+4+e** の 2D Newton 証明書 (全次数 4・
  全 b ≥ 0・b₀₀ = 190128・再構成厳密) が c ≤ v−4 を、ストリップ
  c = v−k (k ∈ {0,1,2,3}) の 1D Newton 証明書 (v₀=4・次数 4・全 b ≥ 0・
  先頭 41568/84168/122736/157872) が c ∈ {v−3..v} を、v ∈ {2,3} は有限
  検査で閉じる。Ψ₁ > 0 は s₁ = E₁Ψ₁/D₁′・E₁, D₁′ > 0・s₁ > 0
  (G-STEP・K8367/K8368 全称) から引用。以後の除算は全て正の量に対して
  正当化。
  (P4) R-MONO: margin(v,c+1) ≤ margin(v,c) ⟺ Δ₁(v,c) :=
  Ψ₂(v,c)Ψ₁(v,c+1)(2v+c+3) − Ψ₂(v,c+1)Ψ₁(v,c)(v+c+2) ≥ 0 (正値性の
  下での厳密交叉乗法)。Δ₁ ≥ 0 は象限座標 2D Newton 証明書 (全次数 9・
  全 b ≥ 0・b₀₀ = 43482776832) + ストリップ k ∈ {1,2,3} (1D・次数 9・
  全 b ≥ 0) で c ∈ [0, v−1] 全域を閉じる (象限が c ≤ v−4、ストリップが
  c ∈ {v−3, v−2, v−1})。⟹ margin(v,c) ≥ margin(v,v) (v ≥ 4)。
  (P5) V-MONO: margin(v+1,v+1) ≥ margin(v,v) ⟺ D_V(v) := NUM−DEN ≥ 0
  (1D・次数 22)。v₀ = 4 の 1D Newton 証明書は**全 23 係数非負**
  (b₀ = 4905151100151489847296000)。帰納で margin(v,v) ≥ margin(4,4)
  = **3464/2035 > 1** (v ≥ 4)。
  (P6) FINAL: v ≥ 4 なら margin(v,c) ≥ margin(4,4) > 1。v ∈ {2,3} は
  有限厳密検査 (最悪 550/303 at (3,2)・v=2 は 343/165)。∎
  グリッド全域での最悪 margin は 3464/2035 at (v,c) = (4,4) (a=6 エッジ)
  で、直接整数センサス (v ∈ [2,80] 全 c + スポット v ∈ {120,200}) でも
  全点 s₂ > 4s₁ を確認。

  **Lemma S0CF-M1 (全称・同一領域)**: s₀ = NumL_a(a,2,v) = 2(2v)!/c!·
  [2(2v−2)² − (2v+1)c − c²] > 0。括弧内は c について狭義減少で、
  最悪は c = min(v, 2v−4): v ≥ 4 なら c = v で 5v²−17v+8 (離散単調性
  P(v+1)−P(v) = 10v−12 > 0 for v ≥ 2・P(3) = 2 > 0 ⟹ v ≥ 3 全てで正)、
  v ∈ {2,3} は有限 (8, 14)。**帰結**: G-CONV d₄(0) = s₂−4s₁+6s₀ > 6s₀
  > 0 が M=1 全盤面 (a ≥ 6) で従属し、(K8365 ROW-0-DOMINANCE (i) n=2)
  **第 2 beyond 列 D(p,2) の全行正値性が M=1 でも確定**・g-ascent 第 2
  步 (M=1 版・重み恒等式 (M+3)^{(M+1)} = ((M+3)/2)(M+2)^{(M+1)} 経由) も
  従属。K8378 (M=0)・K8373/K8374/K8377 (M ≥ 2) と合わせ、**D(p,2) 全行
  正値性と g-ascent 第 2 步はフレームワーク領域 a ≥ 6・全 M ≥ 0 で
  無条件確定**となった。

  境界の鋭意性 (K8378 SHARP-A5 の補完): a=5 の M=1 被接点 (v,r) =
  (2,1), (3,0) は共に失敗 (margin −18/5・−65/12) — M=1 スライスの
  正しい領域も a ≥ 6 (本キット G7 で再検証)。

  **検証キット**: verify_rawstep2_m1.py・7 ゲート 37,624 チェック・
  0 失敗・ALL GATES PASS (決定論的・再実行で全数値完全一致・実行時間の
  み変動 ~1.2 秒・K8368/K8373/K8374/K8377/K8378 キットと同一エンジン・
  標準ライブラリのみ・厳密 Fraction)。G1-REG 1,390 / G2-CF 3,252 /
  G3-PSI2 8,183 / G4-RMONO 5,416 / G5-VMONO 198 / G6-FINAL 13,263 /
  G7-CONSEQ 5,922。等価性ゲート (R-MONO iff・V-MONO iff) は margin 直接
  値との一致を全グリッド点で検査し、証明で使う交叉乗法が厳密同値である
  ことを機械確認する。

  開発中に発見・修正した導出バグ 2 件 (記録として README に明記):
  (i) 早期の R-MONO 候補 Δ₁′ = (v+c)(2v+c+2)A − (v+c+1)(2v+c)B は
  margin 単調性と同値でなく c ≥ 1 で**真に弱い**主張だった (両者の
  差 = cA ≥ 0)。本キットは厳密交叉乗法 Δ₁ = A − B を証明。
  (ii) 早期の V-MONO の DEN は 3v(2v−1)(2v)(2v+1) を (2v)²(2v−1)(2v+1)
  と誤り、正しい主張より弱い NUM ≥ (2/3)DEN しか証明していなかった。
  修正後の正しい D_V でも全係数非負の証明書が成立した。数値グリッドで
  は両バグとも「真の主張が成立している」ため等価性検査をすり抜ける
  ことに注意 (等価性 iff ゲートが必須の理由)。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep2-m1-20270101/
  (README.md・scripts/verify_rawstep2_m1.py・output/
  rawstep2_m1_verification.json・MANIFEST.sha256): 7 ゲート
  37,624 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致・elapsed のみ変動)。ゲート構成は scope 記載のとおり。
  G1 は TAIL-5TERM 分解 (corr_u = 2t₅+t₆・CORR-EXACT の M=1 適用) を
  u ∈ {0,1,2}・v ∈ [2,25] 全 c で検査し M ∈ {0,2,3,7} アンカー点で
  過去キットとエンジン接続。G2 は閉形式 (S0CF-M1・s₁・s₂) を
  v ∈ [2,45] 全 c + スポット v ∈ {60,80,100} で恒等的に検査。G3 は
  Ψ₂ の象限 2D 証明書 (b テーブル包除再導出・全非負・b₀₀ = 190128・
  次数整合)・ストリップ 1D 証明書 4 本・グリッド正値性・Ψ₁ の
  G-STEP 引用整合を検査。G4 は margin = Er·H₁/4 恒等式・R-MONO
  等価性 iff (全グリッド点で margin 直接値と Δ₁ 符号が一致)・Δ₁ の
  象限 + ストリップ証明書・margin c 単調性グリッドを検査。G5 は
  D_V の 1D Newton 証明書 (次数 22・全 23 係数非負)・V-MONO 等価性
  iff・v 単調性グリッドを検査。G6 は margin(4,4) = 3464/2035 の厳密
  Fraction・有限点 (v ∈ {2,3})・アセンブリチェーン margin(v,c) ≥
  margin(v,v) ≥ margin(4,4) (v ∈ [4,80] 全 c)・直接整数センサス
  (v ∈ [2,80] 全 c + v ∈ {120,200} スポット)・グリッド最悪
  3464/2035 at (4,4) を検査。G7 は S0CF-M1 (括弧の c 単調性・
  5v²−17v+8 の離散単調性証明書・s₀ > 0 グリッド)・G-CONV
  d₄(0) > 6s₀ > 0 (v ∈ [2,45] 全 c)・a=5 境界失敗 (−18/5・−65/12)
  を検査。check.py / build.py は未実行 (PC 到達不可・その旨明記)。
notes: |
  セッション来歴: 0245z fast lane (2027-01-01)。K8378 出版の同レーン
  継続・第 5 作目。K8378 notes の次標的「M=1 スライス」を閉じ、
  **予想 RAW-STEP-2 をフレームワーク領域 a ≥ 6 で完全解決**した。
  技法的ポイント: (1) M=1 は M=0 (K8378) と異なり望遠鏡 E 比の一様下界
  が使えず (v−c の自由度が大きい)、代わりに「R-MONO (c 方向単調) +
  V-MONO (対角方向単調) + 対角アンカー margin(4,4)」の 2 単調性アセンブ
  リで閉じた。(2) M=0 の「楔 → 象限化」技法 (v = c+4+e) が Ψ₂ > 0 と
  Δ₁ ≥ 0 の両方でそのまま成功 (K8378 G5 の再利用可能パターン確定)。
  (3) 開発中に 2 つの「弱い主張しか証明しない」導出バグを発見・修正
  した — 交叉乗法の恒等性は手計算でなく等価性 iff ゲートで機械確認
  すべきという教訓 (グリッド上で真の主張が成立しているとバグは数値
  検査をすり抜ける)。S0CF-M1 は M=0 版 S0CF (K8378) の t=2 対応で、
  corr₀ = F₀·2c² が c = 0 も含めて恒等的に成立するきれいな形。
  帰結のまとめ: D(p,2) 全行正値性・g-ascent 第 2 步は a ≥ 6 全 M ≥ 0
  で無条件確定 (K8365 (i) n=2 経由)。a=5 は M=0 全点 (K8378 SHARP-A5)
  と M=1 両被接点で失敗しており、領域 a ≥ 6 はスライス全体として鋭意。
  次標的: D(p,3) (RAW-STEP-3: s₃ > (M+4)s₂ 型) への同型拡張 —
  CORR-EXACT は全 u で成立し、象限座標証明書技法が流用可能。閉形式は
  t = M+3, M+4 スライス (分子次数が 1 ずつ増える) で E は同型・Ψ は
  高次になる。M ∈ {0,1} から着手し V-MONO/R-MONO アセンブリの適用可否
  を最初に確認するのが定石。K番号 K8379 は仮番号 (main 衝突時は後着
  再採番)。
