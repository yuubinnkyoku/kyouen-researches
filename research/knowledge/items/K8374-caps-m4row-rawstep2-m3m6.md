---
id: K8374
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-2-M3-M6 (予想 RAW-STEP-2 の M ∈ {3,4,5,6} 全スライス全称証明 s₂ > (M+3)s₁・全 v ≥ 2・全 r ∈ [0,v]) と Theorem WORST-POINT (チェーン最悪点 (2,M,0) の全称証明)・Lemma BR2X2-M3 (M=3 で Br₂ ≥ 2Br₁) — RAW-STEP-2 の M ∈ [2,6] 完全閉包・残りは M ≥ 7 の corr₂ 符号 (obligation (b)) のみ"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep2, second-beyond-column, d-p-2, worst-point-theorem, r-monotonicity, v-monotonicity, gamma-growth-certificate, rb-bound, newton-certificates, direct-point-checks, m-ge-7-reduction]
relations:
  - extends K8373
  - extends K8365
  - extends K8366
  - extends K8368
  - related K8362
  - related K8367
artifacts:
  - research/experiments/caps-m4row-rawstep2-m3m6-20270101/README.md
  - research/experiments/caps-m4row-rawstep2-m3m6-20270101/scripts/verify_rawstep2_m3456.py
  - research/experiments/caps-m4row-rawstep2-m3m6-20270101/output/rawstep2_m3456_verification.json
  - research/experiments/caps-m4row-rawstep2-m3m6-20270101/MANIFEST.sha256
scope: |
  K8373 (RAW-STEP-2-M2) と per-M シャープチェーン センサス (K8373 addendum)
  の直接の続き。K8373 が残した証明義務 (a) 最悪点補題・(c) 端点評価・
  (d) M=3 スライスを一挙に解決し、**予想 RAW-STEP-2 (s₂ > (M+3)s₁) を
  M ∈ [2,6] で完全閉包**した。記号は K8365/K8368/K8373 と同一
  (s_u = NumL_a(M+1+u, v)・δ_u = (u+1)v−M−r・W₂ = P₂/P₁・
  τ_u = corr_u/(P_uBr_u)・m0 = Wb(1−rb2x)/(M+3))。

  **定理 RAW-STEP-2-M3-M6 (全称・M ∈ {3,4,5,6}・全 v ≥ 2・全 r ∈ [0,v])**:
  s₂ > (M+3)s₁。K8373 と合わせ RAW-STEP-2 は M ∈ [2,6] で全称証明済み。
  帰結 (K8365 ROW-0-DOMINANCE (i) n=2 経由): M ∈ [2,6] の全盤面で
  G-CONV > 0 ⟹ **第 2 beyond 列 D(p,2) の全行正値性が M ∈ [2,6] で確定**、
  g-ascent 第 2 步 g(M+3) > g(M+2) も従属。

  **定理 WORST-POINT (全称・全 M ≥ 3・全 v ≥ 2・全 r ∈ [0,v])**:
  センサス m0 チェーン関数 (rb2x = 0 at δ₂ < 1 の区分的定義込み) は
  各 M で (v,r) = (2,0) で最小。3 補題:
  (R-MONO) Wb は r について狭義増加 (分母 c+v+2, c+2v+2 は r 増加で
  減少)・rb_ux は r について非増加 (厳密恒等式
  rb_ux = (2δ+k(k+1))·Π_{i=1}^{k}(δ+i)/(4·Π_{i=0}^{k}(tv−3+i))・
  k = M+u: 全因子が δ の増加関数で δ は r の減少関数・δ<1 での 0 への
  ジャンプも減少) ⟹ m0 は r について非減少。
  (WB-V) Wb は r=0 で v について増加。M ∈ [3,8]: Fv は v 増加
  (dFv/dv = (9−M)/(3v+2)² > 0) かつ Fv > 1・F₀ 増加。M ≥ 9
  (a = M+3 ≥ 12・b = a−4): Fv = (av+b)/(3v+2) ≥ 4 (厳密多項式
  v(a−12)+(a−12) ≥ 0) かつ d/dv[v log Fv] = log Fv +
  v(12−a)/((av+b)(3v+2)) ≥ log 4 − 1/8 > 0 (厳密: −12v ≤ a−4)。
  (V-STEP) v ≥ 3 で m0(v) ≥ Wb(2)·γ(M)·(1/2)/(M+3) ≥ m0(2)。
  γ(M) = Wb(3)/Wb(2) ≥ γ(3) = 136000/65219 > 2 (γ の M 増加は厳密
  3(M+1)²(4M+5) − (M+2)(3M+5) = 12M³+36M²+31M+5 > 0)。RB-BOUND:
  rb2x(v,M,0) ≤ 1/2 for v ≥ 3 (L₂ ≤ f(M+2)^{M+3}・f(i) は i 増加
  (tv−3−δ = Mv+M−3 > 0)・M ∈ [3,8] は C(3,M) ≤ 1/2 の有限確定・
  M ≥ 9 は f(M+2) ≤ 3/(M+3) と U(M) ≤ U(9) ≤ 1/2 の単調減少)。

  **Lemma BR2X2-M3 (全称・M = 3・全 v ≥ 2・全 r ∈ [0,v])**: Br₂ ≥ 2Br₁。
  Br₂−2Br₁ は r について線形 (w_u のみ r 依存) ⟹ 端点最小。
  E0 (r=0) の二項基底 Newton 証明書 [6960, 47556, 67992, 35976, 5520]・
  EV (r=v) の [12240, 59124, 79992, 41892, 6624]・全係数非負・定数項正。

  **RAW-STEP-2-M3-M6 の証明アセンブリ**:
  (i) K8373 の同値変形 s₂ > (M+3)s₁ ⟺ W₂(Br₂/Br₁)(1−τ₂)/(1−τ₁) > M+3
  (s₁ > 0 は G-STEP (K8367/K8368 全称証明済み) より 1−τ₁ > 0)。
  (ii) M = 3: δ₂ = 3v−3−r ≥ 1 が全域で成立 (v=2: 3−r ≥ 1・v ≥ 3:
  2v−3 ≥ 3) ⟹ τ₂ ≤ rb2x が全域有効。Br₂/Br₁ ≥ 2 (BR2X2-M3) ⟹
  チェーン ≥ 2·6·m0(v,3,r) ≥ 2·6·(6811/6864) = 6811/572 > 6。
  (iii) M ∈ {4,5,6}: δ₂ ≥ 1 点で Br₂/Br₁ ≥ 1 (Br₂ > Br₁・K8373) ⟹
  チェーン ≥ (M+3)·m0 ≥ (M+3)·m0(2,M,0) > M+3 (端点値
  824585/512512・1259555/537472・閉形式 3703/1152)。δ₂ < 1 の点は
  M ∈ {4,5,6} でちょうど 7 点 ((2,4,2)・(2,5,1)・(2,5,2)・(2,6,0)・
  (2,6,1)・(2,6,2)・(3,6,3)・列挙完全性は δ₂ ≥ 2v−M ≥ 1 for
  v ≥ 4)、各点で s₂ > (M+3)s₁ を整数厳密計算で直接検証 (マージン
  5.6〜93)。
  (iv) なお Br₂/Br₁ ≥ 2 は M ≥ 4 では偽 (M=4: 1.875・M=60: 1.064 と
  減少、lim (M→∞) = 1) であることを census で確認済み — ratio ≥ 2
  トリックが使えるのは M=3 のみで、m1 チェーン (rb1 除算) は不要と
  なった (obligation (d) は此度の経路で解消)。

  **残作業 (M ≥ 7・次回レーン)**: (b) corr₂ ≤ 0 at δ₂ ≤ −1 の符号
  補題と δ₂ = 0 点での corr₂ (= t6 起源・微小正) の明示的 τ₂ 上界。
  これが閉じれば WORST-POINT + 閉形式 (M+1)(3M+5)²/(128(M+3)) ≥
  3703/1152 で全 M ≥ 7 が一括閉包し RAW-STEP-2 が全 M ≥ 2 で全称証明
  される (G-CONV 全称 ⟹ D(p,2) 全行正値性の完全確定)。

  **検証キット**: verify_rawstep2_m3456.py・9 ゲート 66,114 チェック・
  0 失敗・ALL GATES PASS (決定論的・再実行一致・K8368/K8373 キットと
  同一エンジン・標準ライブラリのみ・厳密 Fraction)。
  G1-REG 61 / G2-RMONO 18,997 / G3-WBV 14,798 / G4-GAMMA 234 /
  G5-RBBOUND 13,616 / G6-WORST 6,578 / G7-RATIO-M3 614 / G8-DIRECT 504 /
  G9-CHAIN 10,712。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN の
  まま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
