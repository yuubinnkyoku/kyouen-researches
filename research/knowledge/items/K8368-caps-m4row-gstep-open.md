---
id: K8368
title: "CAPS クロス除数問題 m=4 行: Theorem G-STEP-OPEN (残る開放集合 M ≤ c の全称証明 — 3 スライス M0/M1/M2C による完全被覆) — 予想 G-STEP (K8365 (6)) の完全解決・K8367 と合わせて全行閉包・COL1-AFFINE により第 1 beyond 列 D(p,1) の全行正値性が確定"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, conjecture-gstep, open-set-closure, closed-forms, partwise-monotonicity, polynomial-certificates, correction-telescope, case-split-m0m1m2, c2-reduction, col1-positive]
relations:
  - extends K8365
  - extends K8366
  - extends K8367
  - related K8331
  - related K8358
  - related K8362
artifacts:
  - research/experiments/caps-m4row-gstep-open-20270101/README.md
  - research/experiments/caps-m4row-gstep-open-20270101/scripts/verify_gstep_open.py
  - research/experiments/caps-m4row-gstep-open-20270101/output/gstep_open_verification.json
  - research/experiments/caps-m4row-gstep-open-20270101/MANIFEST.sha256
scope: |
  K8365 の予想 (6) G-STEP (g(M+2) > g(M+1)・全 v ≥ 2・全 a ≥ 6・同値形
  s₁ > (M+2)s₀) の**残る開放集合 M ≤ c (⟺ M+r ≤ v) における全称証明**。
  K8367 (M ≥ c+1) と合わせて**予想 G-STEP は完全解決**。記号は
  K8365/K8366/K8367 と同一 (s_u = NumL_a(M+1+u,v)・c := v−r・
  TAIL-5TERM 分解 s_u = P_u·Br_u − 2t5(u) − t6(u))。

  **定理 G-STEP-OPEN (全称・手証明)**: v ≥ 2・a ≥ 6・M ≤ c ならば
  **s₁ > (M+2)·s₀**、すなわち **g(M+2) > g(M+1)**。3 スライス:

  **(A) Theorem G-STEP-M0 (M = 0・6 ≤ a ≤ v+1・c ∈ [0, v−5]・v ≥ 5)**:
  完全閉形式 s₀ = 3(v!/c!)(v−c−4)・s₁ = 2C·Ψ/(2v+1)
  (C = (2v+1)!/(v+c+1)!・Ψ = 5v²−4cv−21v−c²−3c+6)。初等連鎖:
  Ψ は c について減少で端点 c = v−5 で Ψ ≥ 6v−4 ≥ 26・
  C·c!/v! = Π_{k=1}^{n}(1+(v+1)/(c+k)) ≥ ((2v+1)/v)^n > 2^n (n = v−c ≥ 5)・
  (6v−4)/(2v+1) > 2・2^(n+1) ≥ 3(n−4) (帰納証明書・n ≥ 5) から
  (C·c!/v!)·Ψ > 3(2v+1)(n−4) ⟺ s₁ > 2s₀。

  **(B) Theorem G-STEP-M1 (M = 1・1 ≤ c ≤ min(v, 2v−4)・v ≥ 3)**:
  完全閉形式 s₀ = 2C₀Ψ₀/(2v+1) (C₀ = (2v+1)!/c!・
  Ψ₀ = 8v²−16v+8−c²−2cv−c)・s₁ = D·Φ₁
  (D = (3v+2)!/(v+c+1)!・Φ₁ = [12v(3v−1)(3v−2) − 2(v+c+1)(v+c)(v+c+2)]/
  [(3v+2)(3v+1)] − 3(c+1))。連鎖 (v ≥ 4): D/C₀ = Π_{x=c+1}^{2v+1}(1+(v+1)/x)
  ≥ (3/2)^(v+1) ≥ 243/32・Φ₁ は c について減少で端点 Φ₁(v,v) =
  P(v)/((3v+2)(3v+1)) (P(v) = 65v³−186v²−17v−6 > 0・二項証明書 at 4)・
  Ψ₀ ≤ 8v²−18v+6 (端点 c=1)・多項式証明書
  243P(v)(2v+1) > 192(8v²−18v+6)(3v+2)(3v+1) (二項証明書 at 4) ⟹
  s₁ > 3s₀。v = 3 (c ∈ {1,2}) は有限検証。

  **(C) Theorem G-STEP-M2C (M ≥ 2・M ≤ c ≤ v・v ≥ 2)**: K8367 型連鎖。
  u = 0 側補正は上界 s₀ ≤ P₀Br₀ として吸収し、十分条件
  **W·(Br₁/Br₀)·(1−τ₁) > M+2** (W = P₁/P₀・τ₁ = corr₁/(P₁Br₁)・
  corr₁ = 2t5(1)+t6(1)) を証明する:
  - **Br₁ > Br₀ > 0**: M = 2: Br₁−Br₀ = A(v)·r + B(v)
    (A(v) = 175v³+303v²+158v+24 全係数正・
    B(v) = 700v⁴+68v³−904v²−80v−24 > 0・ともに二項証明書 at 2)。
    M ≥ 3: part1/part2 は狭義増加・part3 比は
    φ(1)/φ(0) ≥ ((M+2)/(M+1))⁴(1−1/w₀) > 1 (w₀ = (M−2)v+r ≥ 2(M−2) ≥ M−1・
    w₀(4M+10) > M²+6M+11・f(M−1) = 3M²−21 > 0 (M ≥ 3)・K8367 part3 鎖)。
  - **Br₁ > 4Q3'₁** (τ₁ 評価の前提): M = 2:
    part2₁+part3₁ = 4[320v³−384v²+4v−6 + (4v+3)(4v+2)(4v+1)r] (二項証明書
    at 2)・M ≥ 3: part3₁ > 0 (w₁ = w₀−1 ≥ M−2 ≥ 1)。
  - **W 望遠鏡** (K8366 無条件恒等式): W = Π_{i=0}^{v}(N₀−3+i)/(c+1+i)・
    因子は i について減少なので W ≥ f^(v+1)・
    f = (N₀−3+v)/(c+1+v) ≥ ((M+2)v+M−2)/(2v+1):
    M = 2: f ≥ 4v/(2v+1) ≥ 8/5 ⟹ W ≥ (8/5)^(v+1)・
    M ≥ 3: f ≥ 2 (Mv+M−4 ≥ 1) ⟹ W ≥ 2^(v+1)。
  - **τ₁ ≤ relb(δ₁)** (K8367 望遠鏡・δ₁ = 2v−M−r ∈ [v, 2v−2]・δ₁ ≥ v ≥ 2
    なので δ = 0 場合分けは不要): t5(1)/(P₁Q3'₁) = Π_{x=δ}^{tv₁−4} x/(x+M+2)
    ≤ Π x/(x+3) = δ(δ+1)(δ+2)/((tv₁−3)(tv₁−2)(tv₁−1))・
    t6(1)δ = (M+1)(M+2)t5(1) より
    relb = (δ+1)(δ+2)(2δ+(M+1)(M+2))/(4(tv₁−3)(tv₁−2)(tv₁−1))。
    M = 2: relb(2v−2) = v(v+2)/((4v−3)(4v−1)) ≤ 8/35 (厳密恒等式
    8/35 − relb = 3(v−2)(31v−4)/(35(4v−3)(4v−1)) ≥ 0)。
    M ≥ 3: relb ≤ v²(4v−4+x²−x)/(xv−3)³ ≤ 1/4 (x = M+2 ≥ 5) via
    G(x,v) = (xv−3)³ − 4v²(4v−4+x²−x) > 0 (G(5,3) = 720・2D Newton
    証明書で x ≥ 5・v ≥ 3 全域)。
  - **M = 2 では Br₁/Br₀ ≥ 3** (最終積の定数 3 供給): 比の r 単調性は
    r 依存を消した符号 S(v) = X₁Y₀ − Y₁X₀ ≥ 0 (v ≥ 3・Newton 証明書)
    で全称化・v = 2 は単一点 r = 0 で 451/120 ≥ 3・v ≥ 3 は r = v−2
    で最小で Br₁−3Br₀ = 65v⁴+831v³−1208v²−300v−72 (二項証明書 at 3)。
  - **最終比較**: M = 2: (8/5)^(v+1)·3·(27/35) ≥ (512/125)(81/35) > 4 = M+2。
    M ≥ 3: 2^(v+1)·(3/4) > v+2 ≥ M+2 (倍加証明書・v ≥ 3・M ≤ c ≤ v)。

  **系 (K8365 COL1-AFFINE と合わせて)**: 予想 G-STEP の完全解決により
  **第 1 beyond 列 D(p,1) = Num(M+2) − (p+1)Num(M+1) が全行 (全 p・全 M・
  全 v ≥ 2・全 a ≥ 6) で正**。C2 の第 1 beyond 列全行正値性は完全解決。

  **スコープ外 (明示)**: 交差列 n ≥ n₀ の解析 (C2-ii 残り)・行 0 の
  Newton 係数符号の全称決定 (K8364 接続)・g 尾単峰性・k*(t₀) 閉形式。
  11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending
  scratch・WIN/LOSS adjudication は chain owner 専権。
evidence: |
  手証明 (上記・初等: 閉形式の直接展開・単調性・望遠鏡積・二項証明書
  (Newton 前進差分)・2D Newton 証明書・整数不等式のみ・浮動小数点なし) +
  機械照合 scripts/verify_gstep_open.py (標準ライブラリのみ・厳密
  整数/Fraction・fail-closed・@gate 構成・決定論的・外部データ非依存):
  **9 ゲート 186,148 チェック・0 失敗・ALL GATES PASS (3.4 秒・再実行で
  完全一致)**。G1 M0 閉形式 (v ≤ 45 全 (v,c) + 大規模スポット) 2,588 /
  G2 M0 連鎖 (Ψ 単調・積恒等式・因子下界・帰納証明書・最終鎖スポット)
  7,101 / G3 M1 閉形式 (v ≤ 39 全 (v,c) + スポット) 2,343 / G4 M1 連鎖
  (D/C₀ 積恒等式・因子下界・Φ₁/Ψ₀ 単調・P・多項式証明書・v=3 有限)
  18,087 / G5 M2C 分解 (TAIL-5TERM 恒等式 u ∈ {0,1}・corr ≥ 0・
  s₀ ≤ P₀Br₀・τ₁ < 1・開放集合全グリッド直接 s₁ > (M+2)s₀ センサス・
  アンカー (7,2,2,0) s₁/s₀ = 3836/195・959/195) 20,703 / G6 M2C Br
  (Br₀ > 0・Br₁ > Br₀・A/B 恒等式+二項証明書・part2+part3 恒等式・
  比の r 単調 (S(v) Newton 証明書)・451/120・quartic 恒等式+証明書・
  M ≥ 3 part3 鎖 (w₀ 下界・R3' 因子下界・Bernoulli・f(w₀)・3M²−21))
  44,841 / G7 M2C W (望遠鏡恒等式・因子単調・f 下界・ケース別 W 下界)
  60,950 / G8 M2C τ (t5/Q3' 恒等式・x/(x+M+2) 望遠鏡恒等式+不等式・
  t6 恒等式・τ₁ ≤ relb・relb の δ 単調・M=2 8/35 厳密恒等式・M ≥ 3
  G(x,v) 2D Newton 証明書+1/4) 31,368 / G9 M2C 最終 (ケース別定数比較・
  倍加証明書・end-to-end 十分条件 W(Br₁/Br₀)(1−τ₁) > M+2 全開放集合
  グリッド・帰結 s₁ > (M+2)s₀) 7,650。check.py / build.py は未実行
  (PC 到達不可・その旨明記)。
notes: |
  セッション来歴: 2345z lane session 2 (2027-01-01 0030z 開始) で最初の
  キットが完成した直後にサンドボックス環境リセットで作業ファイルを喪失
  (push前・repoは未汚染)。記録済みの証明構造から独立に再構築し、全
  アンカー (B(2) = 7944・451/120・quartic(3) = 15858・(7,2,2,0) の
  3836/195・G(5,3) = 720・8/35 恒等式) が再構築前の値と一致することを
  確認の上、再検証 (9 ゲート ALL PASS) を出版した。M2C の本質は
  K8367 の「u = 0 フロント消滅」が使えない領域で、補正を **s₀ ≤ P₀Br₀
  の上界**として捨てる方向に使うこと (τ₀ は不要) と、M = 2 で比の
  r 単調性が r 依存を消した符号 S(v) で全称化できること。次標的:
  (1) 交差列 n ≥ n₀ の解析 (C2-ii・行 0 Newton 係数との接続)、(2) g 尾
  単峰性、(3) 第 2 beyond 列 D(p,2) 以降の全行正値性の一般則。
