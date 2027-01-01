---
id: K8381
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-3-M1 (予想 RAW-STEP-3 の M=1 スライス全称証明 s₃ > 5s₂・全 v ≥ 3・全 a = 2v−c+2 ≥ 7・閉形式 s₃ = (5v)!/(3v+c+3)!·Ψ₃ + R-MONO/V-MONO 象限・ストリップ Newton 証明書・一様鋭意達成定数 margin ≥ 149990/133437 (等号は (5,5) のみ)・境界の完全特徴付け a ≥ 7) — 予想 RAW-STEP-3 が M ∈ {0,1} で完全解決"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, d-p-3, closed-forms, r-monotonicity, v-monotonicity, quadrant-coordinates, strip-certificates, 2d-newton-certificates, 1d-newton-certificates, sharp-attained-constant, boundary-characterization, m1-slice, rawstep3-m01-complete]
relations:
  - extends K8380
  - extends K8379
  - extends K8378
  - extends K8377
  - extends K8373
  - extends K8374
  - extends K8365
  - extends K8368
artifacts:
  - research/experiments/caps-m4row-rawstep3-m1-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-m1-20270101/scripts/verify_rawstep3_m1.py
  - research/experiments/caps-m4row-rawstep3-m1-20270101/output/rawstep3_m1_verification.json
  - research/experiments/caps-m4row-rawstep3-m1-20270101/MANIFEST.sha256
scope: |
  K8380 (RAW-STEP-3-M0) が予想した「M=1 スライス・a ≥ 7」を実行し、
  **全称証明**した。記号は K8365/K8368/K8373/K8377/K8378/K8379/K8380
  と同一 (s_u = NumL_a(a, M+1+u, v)・M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod
  (v+1)・c = v−r・TAIL-5TERM 分解 s_u = P_u·Br_u − corr_u・corr_u = 2t₅+t₆)。

  **定理 RAW-STEP-3-M1 (全称・M = 1・全 v ≥ 3・全 c ∈ [0, min(v, 2v−5)]・
  a = 2v−c+2 ∈ [7, 2v+2])**: s₃ > 5s₂。さらに**一様鋭意達成定数**つき:
  margin := s₃/(5s₂) ≥ **149990/133437** (≈ 1.1241)、すなわち
  s₃/s₂ ≥ 749950/133437、**等号成立は (v,c) = (5,5) のみ**。
  K8380 (M=0) と合わせ、**予想 RAW-STEP-3 は M ∈ {0,1} で完全解決**。

  **境界の完全特徴付け**: M=1 フレームワーク領域 a ≥ 6 の中で
  s₃ > 5s₂ が失敗するのはちょうど 3 枚の a=6 盤面 (v,c) = (2,0), (3,2),
  (4,4) (margin 3645/5488・1161/1540・2689/3464・いずれも s₂,s₃ > 0 の
  本物の反例)。a=5 の 2 枚 (v,r) = (2,1),(3,0) は符号反転
  (s₂ < 0 かつ s₃ < 0)。よって RAW-STEP-3 の M=1 スライスの正しい
  領域は **a ≥ 7** で確定。

  証明チェーン (全ステップ機械検証・厳密 Fraction):
  (P1) 閉形式: E₃ = (5v)!/(3v+c+3)! とし
  Ψ₃ = (5v+1)·Br₃ − (3v+c)(3v+c+1)(3v+c+2)(3v+c+3)(6v+2c+18)、
  Br₃ = 4(5v)(5v−1)(5v−2)(5v−3) + 40(5v)(5v−1)(5v−2)
  − 5(5v+2)(5v+3)(5v+4)(c+3) のとき **s₃ = E₃·Ψ₃ (追加分母なし)**
  (新結果・グリッド全域で恒等的に厳密)。s₂ = E₂Ψ₂/D₂・s₁・s₀ は
  K8379 の閉形式を再検証して引用。
  (P2) margin 恒等式: margin(v,c) = (5v)!·(2v+c−2)!·Ψ₃·D₂ /
  (5·(4v)!·(3v+c+3)!·Ψ₂) (厳密代数・全グリッド点で検証)。
  (P3) Ψ₃ > 0: **象限座標 v = c+5+e** の 2D Newton 証明書 (全次数 5・
  全 b ≥ 0・b₀₀ = 33850920・再構成厳密) が c ≤ v−5 を、ストリップ
  c = v−k (k ∈ {0,1,2,3,4}) の 1D Newton 証明書 (v₀ = 5/4/3/3/4・
  次数 5・全 b ≥ 0・b₀ = 10799280/4337280/1331280/2020800/10311840)
  が c ∈ {v−4..v} と有限盤面 v ∈ {3,4} を閉じる (被覆は網羅・
  キットで機械検査)。Ψ₂ > 0 は K8379 証明書を再導出・ピン照合して
  引用 (象限 b₀₀ = 190128・ストリップ b₀ = 41568/84168/122736/157872)。
  以後の除算は全て正の量に対して正当化。
  (P4) R-MONO: margin(v,c+1) ≤ margin(v,c) ⟺ Δ :=
  (3v+c+4)·Ψ₃(v,c)·Ψ₂(v,c+1) − (2v+c+3)·Ψ₃(v,c+1)·Ψ₂(v,c) ≥ 0
  (F 比 (2v+c−1) と D₂ 比が相殺した綺麗な交叉乗法・ステップ比
  恒等式を全グリッド点で厳密検証)。Δ > 0 は象限証明書 (v = c+5+e・
  全次数 10・全 b ≥ 0・b₀₀ = 91403096448960) がステップ c ≤ v−5 を、
  ストリップ k ∈ {1,2,3,4} (v₀ = 5/3/3/4・次数 10・全 b ≥ 0・
  b₀ = 17317820053440/121724812800/303538026240/8289653137920) が
  c ∈ {v−4..v−1} と有限ステップ盤面を閉じる。全被覆点で
  Δ ≥ b₀₀ (resp. b₀) > 0 より **R-MONO は全域で狭義**。
  ⟹ margin(v,c) > margin(v,v) (c < v)。
  (P5) V-MONO: margin(v+1,v+1) ≥ margin(v,v) ⟺ NUM_X ≥ DEN_X
  (コーナー比の厳密交叉乗法):
  NUM_X = (5v+1)(5v+2)(5v+3)(5v+4)(5v+5)(3v+3)(3v+4)(3v+5)·
  Ψ₃(v+1,v+1)·Ψ₂(v,v)、
  DEN_X = (4v+1)(4v+2)(4v+3)(4v+4)²(4v+5)(4v+6)(4v+7)·
  Ψ₃(v,v)·Ψ₂(v+1,v+1)。
  D_exact := NUM_X − DEN_X の v₀ = 5 における 1D Newton 証明書は
  **全 18 係数非負** (次数 17・b₀ = 162955223531377385472000)。
  ⟹ **V-MONO も全域で狭義**・帰納で margin(v,v) ≥ margin(5,5) =
  **149990/133437 > 1** (等号は v = 5 のみ)。
  (P6) FINAL: v ≥ 5 なら margin(v,c) > margin(v,v) ≥ margin(5,5)
  (c < v、等号は (5,5) のみ)。v ∈ {3,4} は有限厳密検査 (6 点・
  すべて 149990/133437 より大、最悪 9538/8183 at (4,3))。
  **一様定数 149990/133437 は鋭意かつ (5,5) で一意に達成**。∎
  直接整数センサス (v ∈ [3,60] 全 c・スポット v ∈ {100,150,200})
  でも全点 s₃ > 5s₂ かつ 133437·s₃ ≥ 749950·s₂ を確認・
  センサス最悪点はアンカー (5,5) と一致。

  **開発中に発見・修正した導出バグ 2 件 (記録として README に明記)**:
  (i) 初期ドラフトの V-MONO 多項式 (3v)(3v+1)·NUM_X − DEN_X
  (次数 19・全係数非負の Newton 証明書つき) はコーナー比較の
  **必要条件でしかなく破棄**した (両辺が常に成立するグリッドでは
  「iff」検査が空虚に通過するため、本キットは符号一致ではなく
  コーナー比・ステップ比の**厳密恒等式**を全グリッド点で検証する)。
  (ii) 象限座標の代入バグ: 新しい c 変数に既存の c スロットを
  再使用すると v = 2c+5+e という**誤った領域**の証明書になる
  (b₀₀ は (0,0) で同じ値をとるため発見が遅れた)。正しいパターンは
  K8380 キットどおり新しい c を v スロットに置くもの。数値
  グリッドでの領域確認が効いた。

  **帰結 (G7)**: d₅(0) = s₃−5s₂+10s₁−10s₀ = (s₃−5s₂) + 10(s₁−s₀) に
  ついて、定理は s₃−5s₂ > 0 を与える。s₁ > s₀ は v ∈ [3,60] 全 c +
  スポットのセンサスで清浄 (観測・定理ではない)。s₁ > s₀ が証明
  されれば d₅(0) > 0 が従属し、K8365 ROW-0-DOMINANCE (i) n=3 の
  M=1 帰結 (第 3 beyond 列 D(p,3) の M=1 全行正値性) が確定する
  (当面は条件付きとして記録)。

  **検証キット**: verify_rawstep3_m1.py・7 ゲート 40,645 チェック・
  0 失敗・ALL GATES PASS (決定論的・再実行で全数値完全一致・
  実行時間のみ変動 ~1.6 秒・標準ライブラリのみ・厳密 Fraction)。
  G1-REG 3,467 / G2-CF 4,293 / G3-PSI3 7,310 / G4-RMONO 10,991 /
  G5-VMONO 418 / G6-FINAL 13,796 / G7-CONSEQ 370。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep3-m1-20270101/
  (README.md・scripts/verify_rawstep3_m1.py・output/
  rawstep3_m1_verification.json・MANIFEST.sha256): 7 ゲート
  40,645 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致・elapsed のみ変動)。G1 は TAIL-5TERM 分解 (corr_u =
  2t₅+t₆) を u ∈ {0,1,2,3}・t = 2+u 規約で M=1 領域 v ∈ [2,25] 全 c
  で検査し M ∈ {1,2,3,7} アンカー点と K8379/K8380 公刊値 4 点
  (343/165・3464/2035・10234/15705・16478/16525) で過去キットと
  エンジン接続。G2 は閉形式 4 種 (s₀・s₁・s₂ = K8379 引き・s₃ = 新)
  を M=1 a ≥ 6 領域 v ∈ [2,40] 全 c + スポット v ∈ {60,80,100} で
  恒等的に検証し正値性グリッド。G3 は Ψ₃ 象限 2D 証明書 (b テーブル
  包除再導出・21 非零係数全 pinned・b₀₀ = 33850920・次数整合)・
  ストリップ 1D 証明書 5 本 (b リスト全 pinned)・**被覆の網羅性を
  domain7 全点で機械検査**・Ψ₃ 正値性グリッド・K8379 の Ψ₂ 証明書
  (象限 + 4 ストリップ) 再導出ピン照合・Ψ₁ 正値性グリッド。
  G4 は margin 恒等式とステップ比恒等式を全グリッド点で厳密検証
  (Fraction 等式)・R-MONO 等価性 iff (margin 直接値との一致)・
  Δ の象限 (66 非零係数全非負・b₀₀ = 91403096448960) + ストリップ
  4 本 (b リスト全 pinned) 証明書・**ステップ被覆の網羅性機械検査**・
  狭義 c 単調性グリッド。G5 はコーナー比恒等式・等価性 iff・
  D_exact の 1D Newton 証明書 (次数 17・全 18 係数 pinned)・
  狭義 v 単調性グリッド。G6 はアンカー 149990/133437 の厳密
  Fraction・有限盤面 6 点 pinned・アセンブリチェーン
  (margin(v,c) ≥ margin(v,v) ≥ アンカー・v ∈ [5,80] 全 c)・
  等号が (5,5) のみであることの全点検査 (strict-uniform)・
  一様整数形 133437·s₃ ≥ 749950·s₂ と直接 s₃ > 5s₂ の全域センサス
  (v ∈ [3,60] 全 c + スポット v ∈ {100,150,200})・センサス最悪点の
  アンカー一致。G7 は a=6 の 3 枚の完全列挙と厳密反例 margin・
  本物性 (s₂,s₃ > 0)・a=5 符号反転・d₅(0)/s₁ > s₀ センサス
  (観測として明示)・d₅ 分割恒等式を検査。
---
