---
id: K8380
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-3-M0 (第 3 beyond 列の M=0 スライス全称証明 s₃ > 4s₂・全 v ≥ 5・全 c ∈ [0, v−5]・閉形式 + R-MONO 象限座標 Newton 証明書 + エッジ D_E 証明書) と一様鋭意強化 s₃/s₂ > 4096/729 (定数 sharp・inf margin3 = 1024/729)・D(p,3) 全行正値性 M=0 確定・a=5 符号失敗閉形式 s₃ = −192v(2v−1)(4v+1)、および M=1 a=6 三反例・M=2 二反例の発見"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, d-p-3, m0-slice, closed-forms, r-monotonicity, quadrant-coordinates, 2d-newton-certificates, 1d-newton-certificates, uniform-sharp-constant, limit-sharp-deficit-certificate, row-0-dominance, g-conv, boundary-a5, m1-counterexample, m2-counterexample, census-observations]
relations:
  - extends K8378
  - extends K8379
  - extends K8365
  - extends K8367
  - extends K8368
artifacts:
  - research/experiments/caps-m4row-rawstep3-m0-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-m0-20270101/scripts/verify_rawstep3_m0.py
  - research/experiments/caps-m4row-rawstep3-m0-20270101/output/rawstep3_m0_verification.json
  - research/experiments/caps-m4row-rawstep3-m0-20270101/MANIFEST.sha256
scope: |
  K8379 (RAW-STEP-2-M1・RAW-STEP-2 完全解決) の次標的「D(p,3) =
  第 3 beyond 列・RAW-STEP-3 (s₃ > (M+4)s₂ 型)」の **M=0 スライスを
  全称証明**し、さらに**一様鋭意定数付きの強化形**を確立した。記号は
  K8365/K8368/K8377/K8378/K8379 と同一 (s_u = NumL_a(a, M+1+u, v)・
  M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・c = v−r・TAIL-5TERM 分解
  s_u = P_u·Br_u − corr_u・corr_u = 2t₅+t₆)。**t 引数は M とともに
  シフトする** (M=0: t = 3,4 / M=1: t = 4,5 / M=2: t = 5,6)。

  **定理 RAW-STEP-3-M0 (全称・M = 0・全 v ≥ 5・全 c ∈ [0, v−5]・
  a = v−c+1 ∈ [6, v+1]・r = v−c ∈ [5, v])**: s₃ > 4s₂。
  さらに**一様強化**: 全盤面で s₃/s₂ > 4096/729 (≈ 5.618 > 5)、
  すなわち margin3 := s₃/(4s₂) > 1024/729。**一様定数は sharp**:
  定義域の inf margin3 = 1024/729 で、c = v−5 エッジの v → ∞ 極限
  (エッジ margin は v について狭義減少 — これはグリッド観測・
  v ∈ [5,300]・定理自体には不要)。

  証明チェーン (全ステップ機械検証・厳密 Fraction):
  (P1) 閉形式: E₂ = (3v)!/(2v+c−1)!・Y = (2v+c)(2v+c+1)(2v+c+2) と
  K8378 の A = 65v³−237v²−80v−24−51v²c−75vc−28c−12vc²−12c²−2c³
  に対し s₂ = E₂A/Y (K8378 再利用)。**新規**: E₃ = (4v)!/(3v+c+1)!・
  Z₃ = (3v+c+2)(3v+c+3) と
  A₃ = 4(4v)(4v−1)(4v−2)(4v−3) + 24(4v)(4v−1)(4v−2)
       − 4(v+c+3)(4v+1)(4v+2)(4v+3)
       − 2(3v+c+1)(3v+c+2)(3v+c+3)(3v+c+6)
  に対し s₃ = E₃A₃/Z₃ (グリッド全域で恒等的に厳密)。
  (P2) A₃ > 0: 厳密 c 減少恒等式
  A₃(v,c) − A₃(v,c+1) = 4(4v+1)(4v+2)(4v+3)
      + 2(3v+c+2)(3v+c+3)(12v+4c+22) > 0 (全因子正)
  ⟹ A₃ は c について狭義減少 ⟹ A₃(v,c) ≥ A₃(v,v−5)。
  A₃(v,v−5) の 1D Newton 証明書 (v₀ = 5・次数 3・全 b ≥ 0・
  b = [83616, 63936, 26496, 4608]) で正。A > 0 は K8378 引用
  (境界恒等式 A(v,v−5) = 81v²−63v+66 とともにキットで再検証)。
  (P3) R-MONO: c 方向の望遠鏡比 (E₃(c+1)/E₃(c) = 1/(3v+c+2) 等) が
  厳密に畳み込まれ、margin3(v,c+1) ≤ margin3(v,c) ⟺
  Δ₃(v,c) := A₃(v,c)A(v,c+1)(3v+c+4)
             − A₃(v,c+1)A(v,c)(2v+c+3) ≥ 0 (全交叉因子正)。
  **象限座標 v = c+6+e の 1 枚の 2D Newton 証明書** (全次数 8・
  全 b ≥ 0・b₀₀ = 5922783936・再構成厳密) がステップ域
  c ∈ [0, v−6] を過不足なく網羅 (ストリップ不要)。等価性 iff は
  margin 直接値との全グリッド一致で機械確認。
  ⟹ margin3(v,c) ≥ margin3(v,v−5)。
  (P4) エッジ: c = v−5 で E₃/E₂ の因子 (3v−5)(3v−4)(3v−3) が Y と、
  (4v−3)(4v−2) が Z₃ と厳密相殺し、
  margin3(v,v−5) = NUM(v)/(4·DEN(v))・NUM = (4v−1)(4v)A₃(v,v−5)・
  DEN = (3v−2)(3v−1)(3v)(81v²−63v+66) (代数恒等式・キット検証)。
  D_E := NUM − 4·DEN > 0 の 1D Newton 証明書 (次数 5・全 b ≥ 0・
  b = [12380160, 18071808, 16671648, 9491616, 3051936, 424800])。
  (P5) **一様強化 (新技法「極限鋭意赤字証明書」)**: NUM ~ 12288v⁵・
  4·DEN ~ 8748v⁵ で 729·12288 = 1024·8748 が厳密成立し
  margin3(v,v−5) → 1024/729。赤字 F := 729·NUM − 4096·DEN
  (次数 4・v⁵ 項相殺) の 1D Newton 証明書 (v₀ = 5・全 b ≥ 0・
  b₀ = 3303930240) から margin3(v,v−5) > 1024/729 (全 v ≥ 5)。
  (P6) FINAL: margin3(v,c) ≥ margin3(v,v−5) > 1024/729
  ⟹ s₃ > (4096/729)s₂ > 4s₂。∎ sharp 性: margin3 − 1024/729 =
  F/(2916·DEN) = O(1/v) でエッジに沿って 0 へ収束するため、
  一様定数はこれ以上改善不能。

  **帰結**: d₄(0) = s₃−4s₂+6s₁−4s₀ = (s₃−4s₂) + (6s₁−4s₀) > 0
  (本定理 + G-STEP M=0 s₁ > 2s₀)。d₁(0) = s₀ > 0 (K8378 S0CF)・
  d₂(0) = s₁−2s₀ > 0 (G-STEP)・d₃(0) = s₂−3s₁+3s₀ > 0 (K8378) と
  合わせ、行 0 の Newton 位数 3 まで正値性が成立 ⟹ (K8365
  ROW-0-DOMINANCE (i) n=3) **第 3 beyond 列 D(p,3) の全行正値性が
  M=0 で確定**。d_k(0) 恒等式はすべて閉形式からでなく独立な
  divided difference (g(t) = NumL(t)/t・ノード {1,2,3,4}) で再導出
  検証。境界の鋭意性: a=5 (M=0) は符号レベルで失敗 — 閉形式
  **s₃(5,v) = −192v(2v−1)(4v+1) < 0 (全 v ≥ 1)**。

  **M ≥ 1 の観測 (有限センサス + 厳密反例分数・定理ではない)**:
  - M=1 (s₃ > 5s₂・t = 4,5): a=6 の 3 盤面 (v,c) = (2,0),(3,2),
    (4,4) が失敗 (margin 3645/5488 ≈ 0.664・1161/1540 ≈ 0.754・
    2689/3464 ≈ 0.776)。a=5 両被接点 (2,1),(3,0) は s₂ < 0 かつ
    s₃ < 0 の符号反転。a ≥ 7 センサス (v ∈ [2,80] 全 r): 違反 0・
    最悪 149990/133437 ≈ 1.124 at (5,0,7)。
    ⟹ **予想 RAW-STEP-3-M1**: a ≥ 7 の M=1 全盤面で s₃ > 5s₂。
  - M=2 (s₃ > 6s₂・t = 5,6): **本物の反例 2 点** (v,r,a) =
    (2,0,7) margin 10234/15705 ≈ 0.652・(2,1,8) margin
    16478/16525 ≈ 0.997 (s₂,s₃ > 0 確認済み)。(2,2,9) は通過。
    v ∈ [3,40] センサス: 違反 0 (最悪 3129836/2506595 ≈ 1.249
    at (3,0,9))。**素朴な全 v の M=2 主張は偽**・v ≥ 3 が予想。
  - M=3 (t = 6,7): v ∈ [2,25] センサス違反 0・最悪 149591/140085
    ≈ 1.068 at (2,0,10) (観測された最タイトなスライス)。
    M=4 (v ∈ [2,12])・M=7 (v ∈ [2,8]) スポットセンサスも違反 0。

  **検証キット**: verify_rawstep3_m0.py・7 ゲート 42,858 チェック・
  0 失敗・ALL GATES PASS (決定論的・実行 ~0.9 秒・K8368〜K8379 キット
  と同一エンジン・標準ライブラリのみ・厳密 Fraction)。G1-REG 2,120 /
  G2-CF 4,342 / G3-A3POS 8,380 / G4-RMONO 3,666 / G5-EDGE 1,770 /
  G6-FINAL 14,644 / G7-CONSEQ 7,936。等価性 iff ゲート (R-MONO・
  D_E 符号・F 符号) は margin 直接値との一致を全グリッド点で検査。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。K番号は仮番号・main 衝突時は後着
  が再採番。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep3-m0-20270101/
  (README.md・scripts/verify_rawstep3_m0.py・output/
  rawstep3_m0_verification.json・MANIFEST.sha256): 7 ゲート
  42,858 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致・elapsed のみ変動 ~0.9 秒)。G1 は TAIL-5TERM 分解を
  u ∈ {0,1,2,3}・v ∈ [5,30] 全 c で検査し M ∈ {1,2,3,7} アンカー点
  + K8379 公刊 margin 値 2 点 (343/165・3464/2035) で過去キットと
  エンジン接続。G2 は閉形式 (s₀ S0CF・s₂ K8378・s₃ 新規) を
  v ∈ [5,50] 全 c + スポット v ∈ {60,80,100} で恒等的に検査。G3 は
  A₃ の c 減少恒等式 (多項式等式 + グリッド)・因子正値性・
  A₃(v,v−5) の 1D 証明書 (b = [83616, 63936, 26496, 4608])・A > 0・
  A₃ > 0 グリッド・K8378 境界恒等式を検査。G4 は R-MONO 等価性 iff
  (全グリッド点で margin 直接値と Δ₃ 符号一致)・交叉因子正値性・
  象限 2D 証明書 (次数 8・全 b ≥ 0・b₀₀ = 5922783936・再構成厳密
  [0,16]²)・margin3 c 単調性グリッドを検査。G5 はエッジ代数恒等式
  margin3(v,v−5) = NUM/(4·DEN) (v ∈ [5,60])・D_E 符号等価
  (v ∈ [5,200]) とその 1D 証明書・F 符号等価とその 1D 証明書
  (次数 4・b₀ = 3303930240)・先頭係数極限代数 (729·12288 =
  1024·8748・12288/8748 = 1024/729)・エッジ margin > 1024/729
  (v ∈ [5,300])・エッジ狭義減少の観測 (v ∈ [5,200]) を検査。G6 は
  アセンブリチェーン margin3(v,c) ≥ margin3(v,v−5) > 1024/729
  (v ∈ [5,80] 全 c)・直接整数センサス s₃ > 4s₂ かつ
  729·s₃ > 4096·s₂ (同域 + スポット v ∈ {120,200})・グリッド
  argmin がエッジ点 (80,75) (減少エッジ構造と整合) を検査。G7 は
  d_k(0) 恒等式の divided-difference 独立検証 (v ∈ [5,50] 全 c +
  スポット) と d₁..d₄ > 0・a=5 閉形式 s₃ = −192v(2v−1)(4v+1)
  (v ∈ [1,100])・M=1 三反例の厳密分数と a=5 符号反転・M=1
  a ≥ 7 センサス (v ∈ [2,80]・違反 0・最悪 149990/133437 at
  (5,0,7))・M=2 二反例の厳密分数 (10234/15705・16478/16525・s₂,s₃
  > 0 確認) と v ∈ [3,40] センサス (最悪 3129836/2506595)・M=3
  センサス (最悪 149591/140085 at (2,0,10))・M=4/M=7 スポット
  センサスを検査。cross-M 項目はすべて有限センサス・厳密反例分数
  の OBSERVATION であることをキット出力にも明示。check.py /
  build.py は未実行 (PC 到達不可・その旨明記)。
notes: |
  セッション来歴: 0245z fast lane (2027-01-01)。K8379 出版の同レーン
  継続・第 6 作目。K8379 notes の次標的「RAW-STEP-3 M=0 スライス」を
  閉じた。技法的ポイント: (1) M=0 は望遠鏡比が綺麗に畳み込み、
  R-MONO が**ストリップ不要の 1 枚の象限証明書** (v = c+6+e が
  ステップ域 c ≤ v−6 を過不足なく網羅) で閉じる — K8378/K8379 で
  ストリップが必要だったケースより構造が単純。(2) エッジ margin は
  v について減少するため K8379 の V-MONO アセンブリが使えず、D_E の
  1D 証明書で直接証明する方針 (ハンドオフで確定済み) が正解。
  (3) **新技法「極限鋭意赤字証明書」**: 一様定数候補 λ = (E 比と
  分母の先頭係数比から計算) に対し赤字多項式 F_λ := λ_DEN·NUM −
  λ_NUM·DEN の Newton 証明書で「margin > λ が全域で一様成立」を
  直接証明でき、λ を先頭係数比 (真の inf) まで押し上げられる。
  M=0 で λ = 1024/729 (margin3) が次数 4・全 b ≥ 0 で成立。
  この技法は他スライス (M=1 a ≥ 7・M=2 v ≥ 3) の証明にも
  そのまま適用可能で、次回の第一候補。(4) **t-Convention の教訓**:
  前セッションの未公刊 M=2 センサスは t を M=0 規約 (t=4,5) のまま
  誤計算しており「v ∈ [2,10] 全 r 成立」は不正確だった。正しい
  t = M+3, M+4 = 5,6 で再計算したところ v=2 に 2 つの本物の反例
  (s₂,s₃ > 0) を発見した。s_u = NumL_a(a, M+1+u, v) の t シフトは
  スライス横断センサスで最初に確認すべき事項。未公刊だったため
  公刊訂正は不要だが、実験 README に CONVENTION NOTE として記録。
  (5) 反例の構造: 失敗は各 M の最小 a 近傍に集まる (M=0: a=5 全点・
  M=1: a=6 の 3 点・M=2: a=7,8 の 2 点)。M=1 の a=6 は v ≤ 4 にしか
  存在せず (c = 2v−4 ≤ v ⟺ v ≤ 4)、M=2 の a=7,8 は v=2 にしか
  存在しない。「最小 a が v の増加とともに領域から外れる」構造が
  反例の消滅を説明する。M=3 の最小 a = 3v+4 ≥ 10 はすでに安全側で、
  センサス最悪 1.068 (2,0,10) が全スライスで最タイト。
  次標的: (a) 予想 RAW-STEP-3-M1 (a ≥ 7) の証明 — 赤字証明書技法の
  M=1 適用、閉形式は t=4,5・E 比 (4v)!/(3v)! 系で次数が上がる
  ため証明書サイズに注意。(b) M=2 v ≥ 3 の証明。(c) M=3 の一様
  定数特定 (赤字証明書で inf を計算)。(d) D(p,4) (RAW-STEP-4・
  s₄ > (M+5)s₃ 型) への同型拡張 — d₅(0) の divided-difference
  検証は本キット G7 のパターンでそのまま動くはず。
