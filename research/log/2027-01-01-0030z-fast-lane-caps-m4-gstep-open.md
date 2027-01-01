# 2027-01-01 00:30Z fast lane (caps m=4 row, 2345z lane session 2): 予想 G-STEP の完全解決 — K8368 G-STEP-OPEN (開放集合 M ≤ c の 3 スライス全称証明)

## やったこと

- K8365 (6) 予想 G-STEP (g(M+2) > g(M+1)) の残る開放集合 M ≤ c
  (⟺ M+r ≤ v) を 3 スライスで完全証明した (Theorem G-STEP-OPEN):
  - **(A) M = 0** (G-STEP-M0): 完全閉形式 s₀ = 3(v!/c!)(v−c−4)・
    s₁ = 2C·Ψ/(2v+1) と初等連鎖 (Ψ ≥ 6v−4・積下界 ((2v+1)/v)^n > 2^n・
    2^(n+1) ≥ 3(n−4) 帰納証明書) で s₁ > 2s₀。
  - **(B) M = 1** (G-STEP-M1): 完全閉形式 s₀ = 2C₀Ψ₀/(2v+1)・s₁ = D·Φ₁
    と連鎖 (D/C₀ ≥ (3/2)^(v+1) ≥ 243/32・Φ₁(v,v) = P(v)/((3v+2)(3v+1))・
    Ψ₀ ≤ 8v²−18v+6・多項式証明書 243P(2v+1) > 192(8v²−18v+6)(3v+2)(3v+1))
    で s₁ > 3s₀ (v = 3 は有限検証)。
  - **(C) M ≥ 2, M ≤ c** (G-STEP-M2C): K8367 型連鎖。u = 0 側補正を
    上界 s₀ ≤ P₀Br₀ として吸収し、十分条件 W(Br₁/Br₀)(1−τ₁) > M+2 を
    証明 (Br₁ > Br₀ > 0 の M 別証明書 (M=2: A(v)r+B(v) 二項証明書・
    M≥3: part3 鎖 3M²−21)・Br₁ > 4Q3'₁・W 望遠鏡 (M=2: (8/5)^(v+1)・
    M≥3: 2^(v+1))・τ₁ ≤ relb(δ₁) (M=2: 8/35 厳密恒等式・M≥3: G(x,v)
    2D Newton 証明書で 1/4)・M=2 では Br₁/Br₀ ≥ 3 (S(v) Newton 証明書
    + quartic 65v⁴+831v³−1208v²−300v−72)・最終積比較)。
- **K8367 (M ≥ c+1) と合わせて予想 G-STEP は全称解決**。
  COL1-AFFINE (K8365 (4)) により**第 1 beyond 列 D(p,1) が全行で正**
  になる (M+2 個の行命題が単一不等式に崩壊していた残りが閉じた)。
- 検証キット verify_gstep_open.py (9 ゲート・186,148 チェック・0 失敗・
  ALL GATES PASS・3.4 秒・決定論的・stdlib のみ・厳密 Fraction) を
  同伴出版。二項基底証明書 (Newton 前進差分) を全多項式正値性に、
  2D Newton 証明書を G(x,v) の 2 変数全域非負性に使用。

## インシデント記録 (環境リセットによる成果物喪失と再構築)

- 0030z セッションで最初のキットが完成 (9 ゲート 390,242 チェック
  ALL PASS・fetch 前まで確認済み) した直後、コンテキスト圧縮をまたいで
  サンドボックス環境がリセットされ、作業ファイル一式
  (/home/user/work-fastlane/L-gstep/) が喪失した。**push は一度も
  実行しておらず repo は未汚染** (main の K8365/K8367 も無事・fetch
  で確認)。
- 圧縮サマリに残っていた証明構造 (docstring) と main の K8365/K8367
  から独立にキットを再構築した。再構築前に手計算で全アンカーを検証
  済み: B(2) = 7944・Br₁/Br₀(2,0) = 451/120・quartic(3) = 15858・
  (a,v,M,r) = (7,2,2,0) で s₁/s₀ = 3836/195 (s₁/((M+2)s₀) = 959/195)・
  Φ₁(v,v) = P(v)/((3v+2)(3v+1))・G(5,3) = 720・8/35 恒等式。すべて
  再構築キットのゲートで再確認。
- **教訓**: 高速レーンの成果物は push まで /home/user 配下の揮発領域に
  置かないこと。以後、作業ディレクトリを knowledge ボリューム配下
  (/home/user/knowledge/kyouen-research/ の scratch) に置く運用に
  切り替えた (本キットもそこで再構築・検証した)。

## エピステミック状態

- Theorem G-STEP-OPEN: **証明済み** (手証明 + 機械照合 ALL PASS)。
- 予想 G-STEP: **完全解決** (K8367 + K8368)。第 1 beyond 列 D(p,1):
  **全行正値確定** (COL1-AFFINE)。
- 11×11 空盤: **UNKNOWN のまま**・verdicts 不消費・全行 adoption-pending
  scratch・WIN/LOSS adjudication は chain owner 専権。
- check.py / build.py は未実行 (PC 到達不可)。

## 出版

- research/experiments/caps-m4row-gstep-open-20270101/ (README.md・
  scripts/verify_gstep_open.py・output/gstep_open_verification.json・
  MANIFEST.sha256)
- research/knowledge/items/K8368-caps-m4row-gstep-open.md
- K8365/K8367 に更新ノート追記 (予想 G-STEP 完全解決)。

## 次の候補 (高速レーン)

1. 交差列 n ≥ n₀ の解析 (C2-ii 残り・行 0 Newton 係数との接続)。
2. 第 2 beyond 列 D(p,2) 以降の全行正値性の一般則 (TAIL-BINOMIAL の
   Pascal 構造と G-STEP の積を使う方向)。
3. g 尾単峰性 (K8365 観測 (a) の仮説化)。
