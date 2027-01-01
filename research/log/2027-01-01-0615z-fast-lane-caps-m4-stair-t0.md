# 2027-01-01 0615z fast lane: caps m4 STAIR-T0 (t=0 帯の階段構造 per-j 全称化, K8401)

## セッションの流れ

前半 (context compaction 前): K8400 の T0-KLO 階段 pin を閉形式で理論化する
ラーニング。NumL_a 上位係数の σ 機械 (Faulhaber + Newton 恒等式) → Stirling
経由の d_k(0) 閉形式導出 (S(n+ℓ,n) の多項式性) → EXP-POLY 構造補題 →
v=2 j=1..20 / v=3 j=1..6 の exact-Fraction fit (engine tie 全点一致) →
遷移点 A_j の特定。

後半 (本 log の対象):

1. **証明書機構の確立**: 各 (v,j) について A'_j ≥ A_j を探索し、−F_j・−G_j を
   A'_j 基底に Taylor 展開した全係数が非負・定数項正なら a ≥ A'_j で両項負。
   窓 [max(6,j), A'_j) は完全整数列挙。結果: 35 ペア中 33 は A' = A、
   例外は (v=2,j=2): A'=11、(v=3,j=1): A'=14。
2. **TIE-UNIV の発見**: 閉形式と engine の一致は有限格子でしか確認できない
   という弱さを、線形漸化式論法で解消した。h(a) = b1^a·φ(a) + b2^a·γ(a)
   (deg ≤ 2j) は階数 4j+2 の漸化式を満たすので、連続 4j+2 点での一致が
   全 a ≥ max(6,j) の一致を含意する。EXP-POLY の次数束縛 (deg ≤ 2j) は
   hand proof 可能 (e_r(1..n) の 2r 次性 + S(n+ℓ,n) の 2ℓ 次性)。
   これで per-j 定理は「有限実験」ではなく「EXP-POLY + TIE-UNIV 条件付き
   全称定理」になった (条件はいずれも hand proof 済み)。
3. **被覆の拡大**: engine 帯 scan を v=2 a≤200・v=3 a≤160 まで延ばし、
   新遷移 v=2: A_24=182, A_25=189, A_26=197 / v=3: A_9=155 を発見。
   fit + 証明書まで通して v=2 j≤26・v=3 j≤9 の 35 ペアが全て全称確定。
   v=3 の A_2=32 (j=2) は K8400 T0-KLO センサス (v=3: k_lo=a, a≤30) の
   外挿が a=32 で破れることの予言であり、engine scan が独立確認
   (a=121..140 の scan で A_7=120・A_8=137 の予測も一致)。
4. **verifier 作成・検証**: stdlib のみ・完全数・fail-closed・決定論的。
   6 ゲート 12,345 チェック ALL PASS (~92 秒)・byte-identical 再実行確認
   (md5 一致)・捏造テスト (A_26 → 196 改変で G4 即 FAIL・exit 1)。

## インシデント・教訓

- **pickle 破損 (import 副作用)**: fit_all.py が main body で
  fit_results.pkl を再生成していたため、fit_ext2.py の `import fit_all` が
  j=21..23 (v=2)・j=7,8 (v=3) の 5 ペアを上書き消去した。gen_pins.py の
  KeyError で発見。fit_all.py に `if __name__ == "__main__":` ガードを追加し、
  消えた 5 ペアを再 fit (遷移値 158/166/174/120/137 が完全再現 → fit の
  決定論性も副次確認)。教訓: ワークフロースクリプトは import 副作用を持たせるな。
- **gen_pins.py のタプルインデックスバグ**: certs.pkl の (A*, A', ok) の
  [0][1] を A'・ok と誤読し A2=A が全ペアに出力された。
  pins の A2≠A が空リストなのを見て発見。機械検証前に人間が目視確認する
  「単純だが壊れやすい」工程は必ず二重化する。
- **NumL_a(a, a, v) = 0 は偽**: verifier G1 の初期版で盤面恒等式を
  NumL_a(a,a,v)=0 と書いて fail-closed が即発火した (正しくは
  NumL_a(a,0,v)=0 と NumL_a(a,1,v)=0)。fail-closed 設計が自分の誤りを
  最初に捕まえた好例。

## エピステミック状態

- Lemma EXP-POLY / Lemma TIE-UNIV: hand proof (標準的事実の積み上げ。
  kit README に証明スケッチ、K8401 item に記述)。
- Theorem STAIR-T0: 全称 (2 補題 + 機械検証の積)。
- Corollary BAND-CHARACT: 包含は全称、等号は engine 窓の有限完全確認
  (v=2 a≤200, v=3 a≤160)。全称等号は未 pin の j > jmax 依存を明示。
- STAIR-GAPS (周期 8/7・18/17 交互): 観測のみ。
- 11×11 は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 判定は chain owner 専権。
- check.py/build.py は PC 到達不可のため未実行。

## 並走状況

- 最新 main 取得: 8677ba8c (06:04:50Z, long-term lane の n11-33003 xcheck)。
  K8400 が最新 K item、K8401 は未使用 (search_code で確認)。
  push 直前に再取得して衝突確認予定。

## 次候補 (次回の高速レーン)

1. v ≥ 4 単点帯の 2 変数定理: d_a(0) > 0 for v ≥ 4, a ≥ 8。
   j=1 の φ_1(a,v), γ_1(a,v) は v の有理関数 (前調査で (8,4) はマージン
   ~1.5x とタight)。これが通れば LOW-DIAG-NONNEG-V4 (K8400 conjecture)
   の帯側が理論化される。
2. A_j の一般 j 単調性の証明と A_j/j → c の漸近定数の理論値
   (観測: v=2 7.58@j=26 増加中 / v=3 17.2@j=9)。
3. j ≥ 27 (v=2) / j ≥ 10 (v=3) への延長 (fit 機械流用・scan は a > 200)。
4. 11×11 接続: STAIR-T0 の構造補題は t=1 側の BAND-NECESSARY (K8400) の
   a ≥ 15 反例 (v=2 のみ) と同型の v=2 特異性。t ≥ 1 の一般帯理論への
   拡張 (d_k(t) の t 方向の階段) が RAW-STEP 系 (K8395/K8397) への
   橋になりうる。
