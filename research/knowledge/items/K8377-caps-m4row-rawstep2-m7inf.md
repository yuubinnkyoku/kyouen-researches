---
id: K8377
title: "CAPS クロス除数問題 m=4 行: Theorem RAW-STEP-2-M7INF (予想 RAW-STEP-2 の M ≥ 7 全スライス全称証明 s₂ > (M+3)s₁・全 v ≥ 2・全 r ∈ [0,v]) と Lemma CORR-EXACT (corr_u = 2t₅+t₆ = F_u(2δ_u+(t_u−1)t_u) の厳密恒等式と三岔分類)・Lemma DELTA-CANCEL-GEN (Mv+r ≥ 7 で τ₂ ≤ rb2x の因子別キャンセル)・Lemma ZERO-TAU (δ₂ = 0 点で τ₂ ≤ (M+3)/(16·3^(M+2))) — 予想 RAW-STEP-2 の全 M ≥ 2 完全閉包・G-CONV 全称・第 2 beyond 列 D(p,2) 全行正値性の確定"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-rawstep2, second-beyond-column, d-p-2, corr-exact-identity, tail-5term-strengthening, delta-cancellation, zero-tau-bound, worst-point-theorem, m-ge-7-closure, g-conv, g-ascent, trichotomy]
relations:
  - extends K8374
  - extends K8373
  - extends K8368
  - extends K8367
  - extends K8365
  - related K8366
artifacts:
  - research/experiments/caps-m4row-rawstep2-m7inf-20270101/README.md
  - research/experiments/caps-m4row-rawstep2-m7inf-20270101/scripts/verify_rawstep2_m7inf.py
  - research/experiments/caps-m4row-rawstep2-m7inf-20270101/output/rawstep2_m7inf_verification.json
  - research/experiments/caps-m4row-rawstep2-m7inf-20270101/MANIFEST.sha256
scope: |
  K8374 (RAW-STEP-2-M3-M6) が残した唯一の未解決義務 (b)「δ₂ ≤ −1 の
  corr₂ 符号と δ₂ = 0 点の明示的 τ₂ 上界」を解決し、**予想 RAW-STEP-2
  (s₂ > (M+3)s₁) を全 M ≥ 2 で完全閉包**した。記号は K8365/K8368/K8373/
  K8374 と同一 (s_u = NumL_a(M+1+u, v)・M = ⌊(a−1)/(v+1)⌋・r = (a−1)
  mod (v+1)・δ_u = (u+1)v−M−r・W₂ = P₂/P₁・τ_u = corr_u/(P_uBr_u)・
  m0 = Wb(1−rb2x)/(M+3)・rb2x = rb_ux(2,v,M,r) は δ₂ < 1 で 0)。

  **定理 RAW-STEP-2-M7INF (全称・全 M ≥ 7・全 v ≥ 2・全 r ∈ [0,v])**:
  s₂ > (M+3)s₁。K8373 (M=2) と K8374 (M ∈ [3,6]) と合わせ **予想
  RAW-STEP-2 は全 M ≥ 2 で全称証明済み**。帰結 (K8365 ROW-0-DOMINANCE
  (i) n=2 経由): M ≥ 2 の全盤面で G-CONV > 0 ⟹ **第 2 beyond 列 D(p,2)
  の全行正値性が M ≥ 2 で確定**、g-ascent 第 2 步 g(M+3) > g(M+2) も
  従属 (重み恒等式 (M+3)^{(M+1)} = ((M+3)/2)(M+2)^{(M+1)} 経由)。
  M = 0 / M = 1 スライスはスコープ外のまま (K8373 粗い十分条件は失敗
  済み・閉形式処理が必要)。

  **Lemma CORR-EXACT (新・M 一様・全 u ≥ 0・全 v ≥ 2・全 r ∈ [0,v])**:
  corr_u = 2t₅+t₆ = F_u·(2δ_u+(t_u−1)t_u)、F_u = ∏_{j=δ_u+1}^{tv_u} j
  (= ∏_{i=0}^{a−2}(tv_u−i)、最小因子は δ_u+1)。導出は純代数: P_uBr_u
  の第3項 t·R3·P·w と s_u の −2t₃−t₄ が t·R3·P·(w+2v+t−a) = 0
  (恒等式 w+2v+t−a = 0) で完全相殺し、残る尾部は 2t₅+t₆ のみ。
  **三岔分類**: δ_u ≥ 1 ⟹ corr_u > 0;δ_u = 0 ⟹ corr_u = tv_u!·(t_u−1)t_u
  > 0 (t₆ 起源・t₅ は消える);δ_u ≤ −1 ⟹ **corr_u = 0 (厳密・F_u が
  因子 0 を含む)**。TAIL-5TERM の corr_u ≥ 0 を零の分類付き厳密恒等式
  に強化し、K8374 の義務 (b) の δ₂ ≤ −1 側を最強の形 (τ₂ = 0・
  s₂ = P₂Br₂ 厳密) で解決する。M ≥ 3 制限なし (全 M で成立)。

  **Lemma DELTA-CANCEL-GEN (δ₂ ≥ 1・Mv+r ≥ 7)**: τ₂ ≤ rb2x が因子別
  キャンセルで厳密に従う: τ₂ = corr₂/(P₂Br₂) ≤ F₂(2δ₂+k(k+1))/(4Q3P₂)
  (k = M+2、Br₂ ≥ 4Q3 は w₂ ≥ (M−2)v+r−2 ≥ 8 > 0) で、2つのキャンセル
  恒等式 (i) F₂/Q₃ = ∏_{j=δ₂+1}^{tv₂−4} j・(ii) [∏_{j=δ₂+1}^{tv₂−4} j]/P₂
  = ∏_{i=1}^{k}(δ₂+i)/∏_{i=0}^{k}(tv₂−3+i) (共通区間 [3v+3−r, (M+3)v−4]
  の消去、非空 ⟺ Mv+r ≥ 7) が rb2x 定義と合成して上界式は rb2x と
  完全一致 (τ₂ ≤ rb2x は境界で等号)。**M ≥ 7 では Mv+r ≥ 14 ≥ 7 が
  自動成立**し、δ₂ ≥ 1 点は v ≥ 3 に限る (v=2 は δ₂ ≤ −1)。K8373/
  K8374 の delta-cancellation の M 依存グリッド検証を一般条件つき全称
  証明に昇格。

  **Lemma ZERO-TAU (δ₂ = 0・M ≥ 7 ⟹ v ≥ ⌈M/3⌉ ≥ 3・r = 3v−M)**:
  CORR-EXACT より corr₂ = tv₂!·(M+2)(M+3) (t₆ 起源・微小正)。τ₂ ≤
  B(v,M) := (M+2)(M+3)(M+2)!·((M+3)v−4)!/(4((M+3)(v+1)−4)!) (Br₂ ≥ 4Q3
  ・P₂ = ((M+3)(v+1)−4)!/(M+2)!)、さらに因子ごとに (M+3)v−3+j ≥ 3M+6+j
  (v ≥ 3) とペアリング k/(3M+5+k) ≤ 1/3 (k ≤ M+2 ⟺ 2k ≤ 2M+4 ≤ 3M+5)
  で **B(v,M) ≤ Bs(M) := (M+3)/(16·3^(M+2))**、Bs は狭義減少
  (Bs(M+1)/Bs(M) = (M+4)/(3(M+3)) < 1)、**Bs(7) = 5/157464 < 1/2**。
  K8374 の義務 (b) の δ₂ = 0 側を明示的上界で解決。

  **RAW-STEP-2-M7INF の証明アセンブリ** (全ステップ機械検証):
  (A) 同値変形 (K8373 厳密): s₂ > (M+3)s₁ ⟺ W₂(Br₂/Br₁)(1−τ₂)/(1−τ₁)
  > M+3。CORR-EXACT より τ₁ ≥ 0 が全域成立 (1−τ₁ ≤ 1)、s₁ > 0 は
  G-STEP (K8367/K8368)。
  (B) 一般下界 (K8373/K8374 引用・本キットで回帰検査): W₂ ≥ Wb
  (望遠鏡・F_i 狭義減少は N1−c−v−5 = Mv+M+r−3 > 0、M ≥ 7 で自動)、
  Br₂/Br₁ ≥ 1、WORST-POINT (K8374・全 M ≥ 3): m0(v,M,r) ≥ m0(2,M,0)
  = m0cf(M) = (M+1)(3M+5)²/(128(M+3)) (M ≥ 6)、m0cf は狭義増加
  (差の分子多項式 18M³+147M²+363M+284 > 0・全係数正)、m0cf(7) =
  169/40。
  (C) δ₂ ≥ 1: DELTA-CANCEL-GEN で τ₂ ≤ rb2x ⟹ チェーン ≥ Wb(1−rb2x)
  = (M+3)m0(v,M,r) ≥ (M+3)m0cf(M) > M+3。
  (D) δ₂ = 0: ZERO-TAU で τ₂ ≤ Bs(M) ⟹ チェーン ≥ Wb(1−τ₂) ≥
  (M+3)m0cf(M)(1−Bs(M)) ≥ (M+3)·(169/40)·(157459/157464) > M+3。
  (E) δ₂ ≤ −1: CORR-EXACT で τ₂ = 0 ⟹ チェーン ≥ Wb ≥ (M+3)m0cf(M)
  > M+3 (m0 = Wb/(M+3)、rb2x = 0 定義)。
  最終一様定数 (最悪は (D) の M=7): m0cf(7)(1−Bs(7)) =
  (169/40)(157459/157464) = 26610571/6298560 > 4.22 > 1。3ケースは
  δ₂ の符号で全点を分割 (v=2 の M ≥ 7 点は全て δ₂ ≤ −1)。

  **検証キット**: verify_rawstep2_m7inf.py・8 ゲート 116,629 チェック・
  0 失敗・ALL GATES PASS (決定論的・再実行完全一致・3.6 秒・K8368/
  K8373/K8374 キットと同一エンジン・標準ライブラリのみ・厳密 Fraction)。
  G1-REG 1,302 / G2-CORR-ID 41,580 / G3-CANCEL 17,370 / G4-ZERO 20,106 /
  G5-NEG 8,252 / G6-WORST 8,562 / G7-ASSEMBLY 15,395 / G8-DIRECT 4,062。
  直接センサス (M ∈ [7,30]×v ∈ [2,8] 全 r・M ∈ [7,15]×v ∈ [9,12] 全 r・
  M ∈ [2,6] 回帰) の最悪マージン s₂/((M+3)s₁) = 7.0806。

  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN の
  まま・verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
  adjudication は chain owner 専権。
evidence: |
  機械検証キット research/experiments/caps-m4row-rawstep2-m7inf-20270101/
  (README.md・scripts/verify_rawstep2_m7inf.py・output/
  rawstep2_m7inf_verification.json・MANIFEST.sha256): 8 ゲート
  116,629 チェック・0 失敗・ALL GATES PASS・決定論的 (再実行で全数値
  完全一致)。ゲート構成は scope 記載のとおり。G2 は CORR-EXACT を
  u ∈ {0,1,2}・M ∈ [2,45]×v ∈ [2,10] 全 r で恒等式レベルで検査
  (2t₅+t₆ 形・F 形・整数区間積形の3形態 + 三岔分類 + エンジン相殺
  恒等式 w+2v+t−a = 0)。G3 は δ₂ ≥ 1 点 (M ∈ [7,40]×v ∈ [3,12]) で
  キャンセル恒等式2式・rb2x 定義恒等式・合成等号・τ₂ ≤ rb2x を検査。
  G4 は δ₂ = 0 点 (M ∈ [7,60]・列挙完全性 [⌈M/3⌉, ⌊M/2⌋] を機械検証)
  で corr₂ 厳密値・τ₂ ≤ B(v,M)・B ≤ Bs・因子条件を検査。G6 は
  WORST-POINT センサス (M ∈ [7,35]×v ∈ [2,14] 全 r)・m0cf 単調性
  (M ∈ [6,90] 差分恒等式)・望遠鏡条件・最終定数を検査。G7 は
  M ∈ [7,35]×v ∈ [2,10] 全 r で同値変形 lhs == rhs 厳密一致と
  3ケース別チェーン下界 > M+3 を検査。G8 は直接整数検査 RAW-STEP-2
  と G-CONV d_{M+3}(0) = s₂−(M+3)s₁+C(M+3,2)s₀ > 0 を検査。
  check.py / build.py は未実行 (PC 到達不可・その旨明記)。
notes: |
  セッション来歴: 0245z fast lane (2027-01-01)。K8375 出版直後の
  同レーン継続。K8374 の「残作業 (M ≥ 7・次回レーン)」を直接実行。
  K番号は仮番号 K8376 で起草したが、出版直前の list_commits で
  0225z レーンの L(45) claim ログ (552db92c) が仮番号 K8376
  (定理 EXITL45-P) を main に先行出版していたため、AGENTS.md の
  再採番プロトコルに従い本 item を **K8377 に採番し直した**
  (main 先着順・本レーンが後着)。
  本質的発見は CORR-EXACT: corr_u の全成分のうち t·R3·P·w・2t₃・t₄
  が w+2v+t−a = 0 で完全相殺し、corr_u = 2t₅+t₆ が厳密恒等式になる
  こと。これにより (1) δ₂ ≤ −1 での corr₂ = 0 が「符号補題」ではなく
  恒等式になり、(2) δ₂ = 0 の t₆ 起源値が閉形式 tv₂!(M+2)(M+3) で
  確定し、(3) K8373/K8374 の delta-cancellation が一般条件 Mv+r ≥ 7
  つきで全称化される (M ≥ 7 で自動)。結果として WORST-POINT (K8374
  で全 M ≥ 3 証明済み) + 閉形式 m0cf(M) ≥ 169/40 が全 M ≥ 7 を一括
  閉包し、RAW-STEP-2 が全 M ≥ 2 で全称証明された。D(p,1) (K8368) に続き
  beyond 列ラダー D(p,n) の n=2 段が完成。残る自然な次標的:
  (a) M = 0 / M = 1 スライスの閉形式処理 (RAW-STEP-2 の最後の隙間・
  D(p,2) の M ∈ {0,1} 行)、(b) D(p,3) (第 3 beyond 列・n=3 段) への
  同型拡張 (u シフト RAW-STEP-3: s₃ > (M+4)s₂ 型、CORR-EXACT は全 u で
  成立するため構造は流用可)、(c) 交差列 n ≥ n₀ (C2-ii)、(d) 行 0
  Newton 係数の全称決定 (K8364 接続)。
