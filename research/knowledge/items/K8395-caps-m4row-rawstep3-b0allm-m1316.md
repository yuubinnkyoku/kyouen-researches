---
id: K8395
title: "CAPS クロス除数問題 RAW-STEP-3 B=0 領域全 M 定理 + Theorems RAW-STEP-3-M13/M14/M15/M16 (B=0 帯域 0 ≤ 3v+c ≤ M−1 での s₃ > (M+4)s₂ が全 M ≥ 9 で無条件全称証明・補題 B0-STRUCT (B 積の消滅領域と s_u 閉形式 s_u = (t(v+1)−4)!/(uv+c+u)!·Br_u)・補題 F (階乗部の行最小値 F(2,2) = (3M+6)(3M+7)(3M+8)/990・c* は単峰で c*(v+1) ≤ c*(v)+1 のステップ制御)・補題 G (Br₃−Br₂ の 95 単項式全係数非負・定数項 1792560 の全 M 有限証明書・パラメータ化 M = g+3v+c+7)・Theorem ANCHOR-ALLM (margin(M) 閉形式・M=9 基点 Taylor 係数全正・M = 0 と全 M ≥ 3 で成立・M ∈ {1,2} では (2,2) が最悪点でないことを正確に記録)・コーナー閉形式 (delta-quad b00 = 12(M+4)!(M+3)!・psi-quad b00 因数分解 Br・strip b0・d_exact b0 = (3T₃)!/(2T₃)!·990·Ψ₃(3,3)Ψ₂(2,2) − (3T₂)!/(2T₂)!·32760·Ψ₃(2,2)Ψ₂(3,3))・M ∈ {13..16} の 4 スライス一括全称証明 s₃ > 17/18/19/20·s₂・一様鋭意達成定数 (等号は (2,2) のみ・アンカー盤面 a=40/43/46/49 は K8392 の RAW-STEP-4 アンカーと一致)) — 予想 RAW-STEP-3 が M ∈ {0..16} で完全解決・D(p,3) 全行正値が M ∈ {0..16} で無条件確定・K8392 の D(p,4) M ∈ {13..16} 条件を解消し D(p,4) 全行正値が証明済み帯域 M ∈ {5..16} 全域で無条件確定・M ≥ 17 の B=0 帯域も本項で無条件"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m13-row, m14-row, m15-row, m16-row, below-tier, universal-theorem, conjecture-rawstep3, third-beyond-column, fourth-beyond-column, d-p-3, d-p-4, closed-forms, general-m-closed-form, b0-region, all-m-theorem, finite-all-m-certificate, taylor-coefficient-certificate, corner-closed-forms, d-exact-closed-form, sharp-attained-constant, multi-slice-kit, rawstep3-m0to16-complete, k8392-condition-discharged, erratum-anchor-allm-m1m2]
relations:
  - extends K8394
  - extends K8393
  - extends K8392
  - extends K8388
  - extends K8387
  - extends K8384
  - extends K8381
  - extends K8380
  - extends K8365
  - extends K8367
  - extends K8368
  - related K8389
  - related K8390
  - related K8391
artifacts:
  - research/experiments/caps-m4row-rawstep3-b0allm-m1316-20270101/README.md
  - research/experiments/caps-m4row-rawstep3-b0allm-m1316-20270101/scripts/verify_rawstep3_b0allm_m1316.py
  - research/experiments/caps-m4row-rawstep3-b0allm-m1316-20270101/output/rawstep3_b0allm_m1316_verification.json
  - research/experiments/caps-m4row-rawstep3-b0allm-m1316-20270101/MANIFEST.sha256
scope: |
  K8394 (RAW-STEP-3-M9..M12) に続き、**(1) B=0 領域の全 M 構造定理
  2 本、(2) M ∈ {13,14,15,16} の 4 スライス一括全称証明**を単一
  キットで完了した (claim は 0415z レーンが 0ee26c08 で先行取得)。
  記号は K8365/K8384/K8388/K8394 と同一 (s_u = NumL_a(a, M+1+u, v)・
  M = ⌊(a−1)/(v+1)⌋・r = (a−1) mod (v+1)・c = v−r・t = M+1+u・
  w = (M−1)v−c−u)。

  **定理 RAW-STEP-3-B0-ALLM (全称・全 M ≥ 9)**: 任意の M ≥ 9 と
  v ≥ 2・0 ≤ c ≤ min(v, M−1−3v) (スライスの B=0 部分領域・
  0 ≤ 3v+c ≤ M−1・ここで B 積 B = ∏_{k=−M+1}^{3}(3v+c+k) が消滅)
  で **s₃(v,c) > (M+4)s₂(v,c)**。証明チェーン (全ステップ機械検証):
  (A1) B0-STRUCT: B = 0 は 0 ≤ uv+c ≤ M−1 でちょうど成立 (一様
  添字範囲論法)。そこでは Ψ_u = A·Br_u かつ
  s_u(v,c) = (t(v+1)−4)!/(uv+c+u)!·Br_u(v,c) (Br_u = 4Q₄+
  2(t−1)t·Q₃+t·w·R₃・T = tv・Q₄ = T(T−1)(T−2)(T−3)・
  Q₃ = T(T−1)(T−2)・R₃ = (T+t−1)(T+t−2)(T+t−3)) が閉形式で
  成立し、NumL_a 生エンジンと M ∈ 2..24・u ∈ {2,3} で 0 不一致。
  (A2) 補題 F: 階乗部 F(v,c) = ((M+4)v+M)!/((M+3)v+M−1)!·
  (2v+c+2)!/(3v+c+3)! は F(v,c) ≥ F(2,2) = (3M+6)(3M+7)(3M+8)/990。
  手証明: F は c について狭義減少 (ステップ比 (2v+c+3)/(3v+c+4)
  < 1) ので行最小値は c* = min(v, M−1−3v)。**c* は単峰で単調
  ではない** (scope claim の単調性主張は誤り・後述の erratum)。
  修正されたステップ制御: c*(v+1) ≤ c*(v)+1 (∵ min(v+1, M−4−3v)
  ≤ min(v+1, M−3v) = c*(v)+1) と行 (v+1) の c ステップ比
  (2v+c+5)/(3v+c+7) ≥ 1/2 より Y(v+1, c*(v+1)) ≥ Y(v+1, c*(v))/2。
  X(v+1)/X(v) ≥ (M+4)v+2M+4 ≥ 48・Y(v+1,c)/Y(v,c) ≥ 4/9 と合わせ
  行間チェーン係数 48·(4/9)/2 = 32/3 > 1 で行最小値は v について
  増加。基底行 v=2 は M ≥ 9 で c*(2) = 2。全不等式は M ∈ 9..30
  グリッドでも直接検証。
  (A3) 補題 G: Br₃(v,c) ≥ Br₂(v,c) > 0 が領域で全 M ≥ 9 について
  成立。全 M 有限証明書: 領域を v_actual = v+2 (v ≥ 0)・c ≥ 0・
  M = g+3·v_actual+c+1 = **g+3v+c+7** (g ≥ 0) とパラメータ化すると
  Br₃−Br₂ は (g,v,c) のちょうど 95 単項式多項式で**全係数非負・
  定数項 1792560 > 0** (キット内で stdlib 3 変数辞書演算により
  独立再導出・M ∈ 9..24 の整数閉形式と cross-tie)。
  (A4) FINAL-1D: F(2,2) > M+4 (27M³+189M²−552M−3624 > 0・M=9 で
  26400・M ≥ 2 で増加)。
  ∴ s₃/s₂ = F·(Br₃/Br₂) ≥ F(2,2) > M+4。∎

  **定理 ANCHOR-ALLM (独立第 2 ルート・全称)**:
  **s₃(2,2) > (M+4)s₂(2,2) は M = 0 と全 M ≥ 3 で成立**。
  M ≥ 9: 閉形式 margin(M) = 8!(3M+8)(3M+7)(3M+6)Br₃(2,2)/
  (11!(M+4)Br₂(2,2))・Br₃(2,2) = (M+3)(M+4)(70M³+421M²+305M−1078)・
  Br₂(2,2) = 2(M+2)(M+3)(35M³+146M²+39M−264)・N−D =
  120960(M+2)(M+3)(M+4)Q(M) で Q の M=9 基点 Taylor 係数
  [78587140, 40216336, 7964063, 762614, 35289, 630] がすべて正。
  M = 0, 3..8 は直接エンジン検証。

  **ERRATUM (scope claim 0ee26c08 に対する訂正・本項が正式な記録)**:
  (1) claim の ANCHOR-ALLM「ALL M ≥ 0」は**誤り**。margin(2,2) は
  M=1 で 251/352 ≈ 0.713・M=2 で 10234/15705 ≈ 0.652 と 1 未満。
  M ∈ {1,2} では (2,2) がスライスの最悪点でない (K8381/K8382 が
  別アンカーで RAW-STEP-3-M1/M2 を証明済み)。正しい主張は
  「M = 0 と全 M ≥ 3」。A6 が回帰値を正確に記録。
  (2) claim の補題 F 記述「c* は単調減少」は誤り (c* は単峰)。
  上記のステップ制御による修正証明で定理自体はそのまま成立。
  (3) 補題 G のパラメータ化はシフト座標で M = g+3v+c+7 (claim の
  「M = g+3v+c+1」は実際の座標 v_actual で読むのが正しい)。
  (4) d_exact b0 閉形式の積項は p₃ = (3T₃)!/(2T₃)!・
  p₂ = (3T₂)!/(2T₂)! が正しい (claim の (T₃+2k) 形は誤り)。
  いずれも定理の主張自体には影響せず、キット構築中に発見・修正
  ・再検証した。

  **コーナー閉形式 (A8)**: delta-quad b00 = 12(M+4)!(M+3)! (M ≥ 2)。
  psi-quad b00 = (2t−4)!/t!·Br_u(1,0)・Br₂(1,0) = 2(M+2)(M+3)
  (5M³+12M²−20M−39) (M ≥ 3 で正)・Br₃(1,0) = 2(M+3)(M+4)
  (5M³+19M²−29M−112) (M ≥ 4 で正)・各 3 次は基底で値+導関数正・
  f'' = 30M+24 resp. 30M+38 > 0 で増加-正。strip b0 =
  Ψ_u(2,2) = (3t−4)!/(2t)!·Br_u(2,2) (M ≥ 2u+3)。d_exact b0 =
  (3T₃)!/(2T₃)!·990·Ψ₃(3,3)Ψ₂(2,2) − (3T₂)!/(2T₂)!·32760·
  Ψ₃(2,2)Ψ₂(3,3) (M ≥ 13 で恒等的・13..24 で正値検証・全 M 正値は
  主張しない)。

  **定理 RAW-STEP-3-M13/M14/M15/M16 (各スライス全称・Part B)**:
  s₃ > 17/18/19/20·s₂・全 v ≥ 2・全 c ∈ [0,v]・a = 14/15/16/17·v−c+
  14/15/16/17。一様鋭意達成定数 (等号は (v,c) = (2,2) のみ):
  M=13: margin ≥ 41046651/5599660・s₃/s₂ ≥ 697793067/5599660 (a=40)
  M=14: margin ≥ 5671505/687159・s₃/s₂ ≥ 102087090/687159 (a=43)
  M=15: margin ≥ 28806401/3120480・s₃/s₂ ≥ 547321619/3120480 (a=46)
  M=16: margin ≥ 464681/45274・s₃/s₂ ≥ 9293620/45274 (a=49)
  4 アンカー盤面 a=40/43/46/49 は同一 M の RAW-STEP-4 アンカー
  (K8392) と一致。証明アーキテクチャは K8388/K8393/K8394 と完全不変
  (閉形式 vs エンジン・Ψ 象限 e₀=1 + ストリップ証明書・M 非依存 Δ
  の offset-0 象限・D_exact 1D Newton (次数 53/56/59/62)・FINAL・
  G7 センサス v ∈ [2,40] 全 c + スポット v ∈ {60,80,100} で 0 違反)。

  **系1 (RAW-STEP-3 完全解決帯域の拡大)**: K8380〜K8384・K8387・
  K8388・K8393・K8394 と合わせ、**予想 RAW-STEP-3 は M ∈ {0..16}
  で完全解決**。よって **D(p,3) 全行正値が M ∈ {0..16} で無条件確定**。

  **系2 (K8392 の D(p,4) M ∈ {13..16} 条件の解消)**: K8392 は
  D(p,4) の帰結を M ∈ {13..16} では「RAW-STEP-3-M13..M16 に条件
  付き」と記録していた。本項がその条件を解消する: **D(p,4) 全行
  正値が M ∈ {13..16} で無条件確定**し、K8390 (M=5)・K8391+K8388
  (M=6)・K8393 (M=7/M=8)・K8394 (M ∈ {9..12}) と合わせ **D(p,4)
  は RAW-STEP-4 証明済み帯域 M ∈ {5..16} 全域で無条件確定**。

  **M ≥ 17 への寄与**: RAW-STEP-3 の残るギャップは B>0 領域
  (3v+c ≥ M・v ≥ M/4 側) のみ。本項の B0-ALLM により M ≥ 17 の
  B=0 帯域 (v ≤ (M−1)/3 側) は既に無条件で閉じている。

  **検証キット**: verify_rawstep3_b0allm_m1316.py・Part A 8 ゲート +
  Part B 7 ゲート × 4 スライス・**112,277 チェック・0 失敗・
  ALL GATES PASS** (~52.4 秒・決定論的・標準ライブラリのみ・厳密
  Fraction・Part A 12,453 + Part B 99,824 チェック)。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN
  のまま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep3-b0allm-m1316-20270101/
  (README.md・scripts/verify_rawstep3_b0allm_m1316.py・output/
  rawstep3_b0allm_m1316_verification.json・MANIFEST.sha256):
  112,277 チェック・0 失敗・ALL GATES PASS・決定論的 (~52.4 秒)。
  Part A (手証明の機械検証・ハンドプローフと機械検証の区別を明示):
  A1-B0STRUCT (7,840) は B 積の消滅分裂と s_u 閉形式を生エンジンと
  恒等検証 (M ∈ 2..24・u ∈ {2,3})。A2-LEMF (1,895) は補題 F の全
  不等式 (c 減少・c* ステップ制御 c*(v+1) ≤ c*(v)+1・Y c-ステップ
  比 ≥ 1/2・X 比 ≥ 48・Y 比 ≥ 4/9・チェーン係数 32/3 > 1) を
  M ∈ 9..30 グリッドで直接検証。A3-LEMG (875) は 95 単項式全係数
  非負・定数項 1792560 を stdlib 辞書演算で独立再導出し M ∈ 9..24
  の整数閉形式と cross-tie・Br₂ > 0 を直接検証。A4-FINAL1D (595)
  は 1 次元最終不等式 (M ∈ 2..200)。A5-ANCHORCF (49) は margin(M)
  閉形式のエンジン照合・因数分解・N−D 恒等式・Taylor 係数全正。
  A6-SMALLM (9) は M = 0, 3..8 の直接検証と M ∈ {1,2} の回帰値
  記録 (erratum の数値的根拠)。A7-B0CONSEQ (872) は B0-ALLM の
  帰結を M ∈ 9..24 の全領域点で直接整数検証。A8-CORNERS (314) は
  4 種のコーナー閉形式 (delta-quad b00・psi-quad b00 因数分解 Br・
  strip b0・d_exact b0) を M ∈ 2..24 で表値と照合し M ∈ {13..16}
  は pinned 表と tie。Part B は K8394 と同一の 7 ゲート構成
  (G1: TAIL-5TERM・公刊アンカー 6 点エンジン接続・M ∈ {1,2,3,4}
  閉形式交叉回帰。G2: 閉形式 vs エンジン。G3: Ψ 象限+ストリップ
  証明書。G4: R-MONO・Δ offset-0 象限 (nz 630/703/780/861 全非負)。
  G5: D_exact 1D Newton (次数 53/56/59/62・全係数非負)。G6:
  FINAL 一様整数形センサス。G7: 行0恒等式の独立割差検証と
  センサス) を M = 13..16 に展開 (スライス別 24,810/24,865/24,946/
  25,103 チェック)。
---
