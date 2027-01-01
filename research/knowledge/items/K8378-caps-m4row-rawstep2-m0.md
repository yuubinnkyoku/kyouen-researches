---
id: K8378
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-2-M0 (予想 RAW-STEP-2 の M=0 スライス全称証明 s₂ > 3s₁・全 v ≥ 5・全 a ∈ [6, v+1]・閉形式 + 象限座標 2D Newton 証明書) と Lemma S0CF (s₀ = 3(v!/c!)(a−5) > 0 の閉形式)・Theorem SHARP-A5 (a=5 で RAW-STEP-2 が全 v ≥ 4 で失敗・領域制限 a ≥ 6 の鋭意性) — 予想 RAW-STEP-2 の残る未解決は M=1 スライスのみ"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep2, second-beyond-column, d-p-2, closed-forms, e-ratio-telescope, quadrant-coordinates, 2d-newton-certificates, s0-closed-form, domain-sharpness, g-conv, g-ascent, m0-slice]
relations:
  - extends K8377
  - extends K8373
  - extends K8368
  - extends K8365
  - related K8374
  - related K8367
artifacts:
  - research/experiments/caps-m4row-rawstep2-m0-20270101/README.md
  - research/experiments/caps-m4row-rawstep2-m0-20270101/scripts/verify_rawstep2_m0.py
  - research/experiments/caps-m4row-rawstep2-m0-20270101/output/rawstep2_m0_verification.json
  - research/experiments/caps-m4row-rawstep2-m0-20270101/MANIFEST.sha256
scope: |
  K8377 (RAW-STEP-2-M7INF・予想 RAW-STEP-2 の全 M ≥ 2 完全閉包) の
  次標的リスト (a)「M=0 / M=1 スライスの閉形式処理」の前半を実行し、
  **M=0 スライスを全称証明**した。記号は K8365/K8368/K8373/K8377 と
  同一 (s_u = NumL_a(1+u, v)・M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・
  c = v−r・TAIL-5TERM 分解 s_u = P_u·Br_u − corr_u・corr_u = 2t₅+t₆
  (CORR-EXACT))。

  **定理 RAW-STEP-2-M0 (全称・M = 0・全 v ≥ 5・全 a ∈ [6, v+1]・
  c ∈ [0, v−5])**: s₂ > 3s₁。K8373 (M=2)・K8374 (M ∈ [3,6])・K8377
  (M ≥ 7) と合わせ、**予想 RAW-STEP-2 の未解決は M=1 スライスのみ**
  となった (フレームワーク領域 a ≥ 6)。M=0 では a ≥ 6 が自動でない
  (a ∈ [1, v+1]) ため a ≥ 6 を明示的に課すのが正しい領域であり、
  その鋭意性は SHARP-A5 で確定する (下記)。K8373 の粗い十分条件は
  M0 worst suff 0.156 at (40,6,0,5) で失敗済みだったが、閉形式 +
  象限座標証明書の経路で直接閉じた。

  証明チェーン (全ステップ機械検証・厳密 Fraction):
  (P1) 閉形式: E₁ = (2v)!/(v+c−1)!・E₂ = (3v)!/(2v+c−1)!・
  X = (v+c)(v+c+1)・Y = (2v+c)(2v+c+1)(2v+c+2)・
  Ψ = 5v²−4cv−21v−c²−3c+6 (K8368 G-STEP-M0 再利用)・
  **A = 65v³−237v²−80v−24−51v²c−75vc−28c−12vc²−12c²−2c³ (新導出)** とし
  s₁ = 2E₁Ψ/X・s₂ = E₂A/Y (グリッド全域で恒等的に厳密)。
  (P2) margin := s₂/(3s₁) = (E₂/E₁)·H/6・H = AX/(ΨY) (厳密代数)。
  (P3) POS: A・Ψ は c について狭義減少 (c 係数全負) ⟹
  A ≥ A(v,v−5) = 81v²−63v+66 > 0・Ψ ≥ Ψ(v,v−5) = 6v−4 > 0。
  (P4) ERATIO: E₂/E₁ = ∏_{i=1}^{v}(2v+i)/(v+c+i−1) ≥ ∏(2v+i)/(2v+i−6)
  (c ≤ v−5) = ρ(v) = ∏_{j=0}^{5}(3v−5+j)/(2v−5+j) (望遠鏡) ≥
  (3/2)⁶ = 729/64 (各因子 ≥ 3/2 ⟺ j ≤ 5・因子別厳密)。
  (P5) HCERT: H ≥ 3/2 ⟺ D := 2AX − 3ΨY ≥ 0 (POS + Y > 0)。
  D ≥ 0 は**象限座標 v = c+5+e** (楔領域が c,e ≥ 0 の全象限化) での
  2D Newton 証明書: Dq(c,e) = D(c+5+e,c) は全次数 5 で
  Dq = Σ_{j+k≤5} b_{jk}C(c,j)C(e,k)・**b 全 64 エントリ (定義域 [0,7]²)
  非負**・b₀₀ = 3600 > 0・b_{jk} = 0 (j+k > 5・次数整合)・[0,25]² で
  再構成厳密一致。注: (v,d) 座標 (c = v−5−d) アンカー (5,0) の自明な
  証明書は混合係数 7 個の負で失敗し、**象限化が成功する座標**。
  グリッド H 最小値 222/143 at (v,c) = (5,0)。
  (P6) FINAL: margin ≥ (729/64)(3/2)/6 = **729/256 > 1**。∎
  直接整数センサス (v ∈ [5,80] 全 c・スポット v ∈ {150,250} 全 c) の
  最悪マージン 20451469/5258872 ≈ 3.89 (常に a=6 エッジ・v 増加で
  減少・漸近 ~3.8)。

  **Lemma S0CF (全称・同一領域)**: s₀ = NumL_a(a,1,v) = 3(v!/c!)(a−5)
  > 0。NumL の t=1 スライスの完全閉形式 (t₂ = t₆ = 0・t₁ の因数整理で
  帰着)。**帰結**: G-CONV d₃(0) = s₂−3s₁+3s₀ > 3s₀ > 0 が M=0 全盤面
  (a ∈ [6, v+1]) で従属し、(K8365 ROW-0-DOMINANCE (i) n=2) **第 2
  beyond 列 D(p,2) の全行正値性が M=0 で確定**・g-ascent 第 2 步
  (M=0 版・重み恒等式 (M+3)^{(M+1)} = ((M+3)/2)(M+2)^{(M+1)} 経由) も
  K8373/K8377 と同一チェーンで従属。

  **Theorem SHARP-A5 (全称・a = 5・全 v ≥ 4)**: RAW-STEP-2 の M=0
  スライスへの領域制限 a ≥ 6 は**鋭意**。a=5 (M=0・r=4・v ≥ 4) では
  s₁ = 16v(v−1)(2v−1)・s₂ = 72v(3v−1) と閉形式化され、
  3s₁−s₂ = 24v(4v²−15v+5) > 0 (v₀=4 の 1D Newton 証明書
  [864, 2736, 2160, 576] 全非負) ⟹ **s₂ < 3s₁ が全 v ≥ 4 で成立**
  (RAW-STEP-2 は a=5 で全点失敗)・s₂/s₁ = (9/2)(3v−1)/((v−1)(2v−1))
  → 0。a=5 の M=0 への被接点は v ≥ 4 全て。M=1 でも a=5 の被接点
  (v,r) = (2,1), (3,0) は共に失敗 (有限厳密値 −18/5・−65/12) —
  M=1 スライスの正しい領域も a ≥ 6。

  **検証キット**: verify_rawstep2_m0.py・7 ゲート 49,162 チェック・
  0 失敗・ALL GATES PASS (決定論的・再実行で全数値完全一致・実行時間
  のみ変動 0.3〜0.4 秒・K8368/K8373/K8374/K8377 キットと同一エンジン・
  標準ライブラリのみ・厳密 Fraction)。G1-REG 824 / G2-CF 1,746 /
  G3-POS 6,576 / G4-ERATIO 5,334 / G5-HCERT 21,828 / G6-FINAL 9,172 /
  G7-CONSEQ 3,682。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN の
  まま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep2-m0-20270101/
  (README.md・scripts/verify_rawstep2_m0.py・output/
  rawstep2_m0_verification.json・MANIFEST.sha256): 7 ゲート
  49,162 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致・elapsed のみ変動)。ゲート構成は scope 記載のとおり。
  G1 は TAIL-5TERM 分解 (corr_u = 2t₅+t₆ 含む・CORR-EXACT の M=0
  適用) を u ∈ {0,1,2}・v ∈ [5,20] 全 c で検査し M ≥ 2 アンカー点で
  過去キットとエンジン接続。G2 は閉形式を v ∈ [5,45] 全 c (1,037 点)
  + スポット v ∈ {60,80,100,150} で恒等的に検査。G3 は A・Ψ の
  c 単調性と境界恒等式 A(v,v−5) = 81v²−63v+66・Ψ(v,v−5) = 6v−4 を
  v ∈ [5,80] で検査。G4 は E₂/E₁ 因子分解・分母界・望遠鏡恒等式・
  因子別 3/2 界 (j ≤ 5・j=6 で違反確認込み) を検査。G5 は H グリッド
  (v ∈ [5,120] 全 c・argmin 222/143 at (5,0))・H−3/2 = D/(2ΨY) 恒等式・
  b テーブル包除導出 (全 64 エントリ非負・b₀₀ = 3600・次数整合
  b_{jk} = 0 for j+k > 5)・[0,25]² 再構成厳密一致・D スポット
  (v ≤ 800) を検査。G6 は margin 恒等式・一様定数 729/256 > 1・直接
  整数センサス (v ∈ [5,80] 全 c + v ∈ {150,250} 全 c) を検査。
  G7 は S0CF (v ∈ [5,45] 全 c)・G-CONV d₃(0) > 0 (v ∈ [5,60] 全 c)・
  SHARP-A5 (閉形式・証明書・失敗センサス v ∈ [4,60])・M=1 a=5 境界
  事実を検査。check.py / build.py は未実行 (PC 到達不可・その旨明記)。
notes: |
  セッション来歴: 0245z fast lane (2027-01-01)。K8377 出版の同
  レーン継続。K8377 notes の次標的 (a) M=0/M=1 スライスの前半。
  M=0 は (v,d) 座標の自明な 2D 証明書が混合係数 7 個負で失敗した
  後、楔領域を象限に変換する v = c+5+e パラメータ化で全係数非負の
  証明書が得られた (b₀₀ = 3600)。「楔 → 象限化」は below-tier 証明
  の再利用可能な技法。SHARP-A5 は「a ≥ 6 制限が本当に必要か」の
  問いへの完全回答で、a=5 の閉形式が 2 次式・3 次式に落ちるため
  1D 証明書で済む。S0CF は G-CONV 帰結に必要な s₀ > 0 を閉形式で
  補填し、M=0 帰結チェーンを自己完結させた。M=1 スライスは次回
  レーン: センサスでは a ≥ 6 領域の最悪点 (v,r) = (4,0) margin
  s₂/(4s₁) ≈ 1.7022 で余裕は小さいが v 増加で急増 (v=5: 2.60・
  v=6: 3.73)、r=0 で最小のため (i) r 単調性 (ii) r=0 の v 方向閉形式
  の 2 補題で閉じる見込み。a=5 は M=1 でも両被接点で失敗済み
  (領域は a ≥ 6)。K番号 K8378 は仮番号 (main 衝突時は後着再採番)。
