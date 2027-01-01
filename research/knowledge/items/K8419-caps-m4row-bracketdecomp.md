---
id: K8419
title: "差分のブラケット分解補題 Lemma BRACKET-DECOMP (全称代数・hand proof): f(0)=0 の任意の列に対し D_k = f(k) − k·f(k−1) + Σ_{j=1}^{k−2} (k−1−j)·C(k,j)·D_j が成立 (D_k = 第 k 差分)。シフト演算子 u = E−1 で R_k(u) = (1+u)^k − k(1+u)^{k−1} + Σ_{j=1}^{k−2}(k−1−j)C(k,j)u^j − u^k の非定数係数が吸収恒等式 C(k,i)(k−i) = k·C(k−1,i) で全消滅し残差は定数 −(k−1) (= f(0)=0 で消滅)。NumL 適用で d_k のブラケット B_k = Σ_{j=1}^{k−2}(k−1−j)C(k,j)d_j が全正整数係数の既証明 d_j の正結合になることを一般化: K8414 の BRACKET (k=5) と K8418 の B6 (k=6) はこの一般公式のインスタンス、k=7 は B7 = 21d₅+70d₄+105d₃+84d₂+35d₁ が即座に確定。K-EXACT-FIXED 一般 k プログラムの帰納骨格を確立"
kind: lemma
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, t0-column, universal-theorem, hand-proof, binomial-identity, difference-operator, bracket-decomposition, k-exact-fixed, induction-skeleton, structural-lemma]
relations:
  - explains K8414
  - explains K8418
  - related K8406
  - related K8409
  - related K8411
  - related K8413
  - related K8417
scope: |
  t=0 列の一般 k (K-EXACT-FIXED) プログラムの構造的基盤を与える
  純代数の全称補題。K8414 は BRACKET = 10NumL(3)−10NumL(2)+
  5NumL(1) を3 sub-range で直接処理し、K8418 は B6 =
  15d₄+40d₃+45d₂+24d₁ を経験的に発見して使用した。本補題は
  これらを一般公式 D_k = f(k) − kf(k−1) + Σ(k−1−j)C(k,j)D_j
  のインスタンスとして説明し、全 k でブラケット係数が全正
  整数であることを確定する。d_j ≥ 0 (j ≤ k−2) の帰納仮定の下
  で d_k の符号問題は主ペア f(k) − kf(k−1) の符号問題に帰着し、
  一般 k への道が開ける。
content: |
  **Lemma BRACKET-DECOMP (全称・hand proof)**:
  f: Z≥0 → Z, f(0) = 0, D_k := Σ_{j=0}^{k}(−1)^{k−j}C(k,j)f(j)
  とするとき、全 k ≥ 2 で
  D_k = f(k) − k·f(k−1) + Σ_{j=1}^{k−2}(k−1−j)·C(k,j)·D_j。

  証明: シフト演算子 E ((Ef)(n) = f(n+1))・u = E−1 で
  D_k = (u^k f)(0)。R_k(u) := (1+u)^k − k(1+u)^{k−1} +
  Σ_{j=1}^{k−2}(k−1−j)C(k,j)u^j − u^k の u^i 係数 (1 ≤ i ≤ k−2)
  は C(k,i) − kC(k−1,i) + (k−1−i)C(k,i) = C(k,i)(k−i) −
  kC(k−1,i) = 0 (吸収恒等式 C(k,i)(k−i) = kC(k−1,i))。i = k−1:
  k − k = 0、i = k: 1 − 1 = 0。定数項は 1 − k。よって
  R_k(u) ≡ −(k−1) で、R_k(E−1) を f の 0 点評価に適用すると
  D_k − f(k) + kf(k−1) − Σ_{j=1}^{k−2}(k−1−j)C(k,j)D_j
  = −(k−1)·f(0) = 0。∎

  **帰結1 (ブラケットの一般公式)**: f(t) = NumL_a(a,t,v)
  (NumL(0) = 0) 適用で D_k = d_k(0)|(a,v)、
  d_k = NumL(k) − k·NumL(k−1) + B_k、
  B_k = Σ_{j=1}^{k−2}(k−1−j)C(k,j)·d_j (全係数正整数)。
  インスタンス: k=5: B5 = 10d₃+20d₂+15d₁ = 10NumL(3)−
  10NumL(2)+5NumL(1) (K8414 の BRACKET)、k=6: B6 =
  15d₄+40d₃+45d₂+24d₁ (K8418)、k=7: B7 = 21d₅+70d₄+105d₃+
  84d₂+35d₁ = 21NumL(5)−35NumL(4)+35NumL(3)−21NumL(2)+7NumL(1)
  (T7-EXACT 用に確定済み)。

  **帰結2 (K-EXACT-FIXED 帰納骨格)**: (a) d_j ≥ 0 全平面
  (j ≤ k−2、T_j-EXACT の帰納、基底 j ≤ 6 は既証明) かつ
  (b) NumL(k) − k·NumL(k−1) > 0 (帯外 v ≥ band_{k−1}+1・
  a ≥ 2k−2、G-k-POS: PAIR-(k,k−1) (k−1)(kv−m) − k((k−1)v−m)
  = m ≥ 0・証明書基底 a₀ = 2k−2・指数定数 k((k−1)/k)^{k−1} は
  a₀ で厳密、は k=5 (a₀=8, 320/125)・k=6 (a₀=10, 625/216) で
  観測済み) ならば a ≥ 2k−2 で d_k > 0 (band_k 帯外)。
  一般 k の残作業は (b) の per-k Taylor 証明書と a < 2k−2 の
  有限個陽多項式にモジュール化された。

  **開放課題**: G-k-POS (k ≥ 7) の per-k 証明書、a = k+1 例外
  パターン (v ∈ {1,2} 負) の k ≥ 7 での継続、帯外閾値が全 k で
  厳密に 2k−2 か (k=5: a ∈ {7} で失敗・k=6: a ∈ {8,9} で失敗)。
evidence: |
  専用 kit research/experiments/caps-m4row-bracketdecomp-20270101/
  (README.md + scripts/verify_bracketdecomp.py +
  output/bracketdecomp_verification.json + MANIFEST.sha256):
  4 ゲート ALL PASS (~1.2 秒・13,116 チェック)・決定論的
  (再実行で byte-identical、md5
  05a17cd50811972534b84a2900803e1e)・stdlib のみ・完全数
  (Fraction)・fail-closed。
  G1-COEF 39 (演算子係数恒等式 R_k(u) ≡ −(k−1)、k ∈ [2,40] を
  完全数で直接検証) / G2-RANDOM 4,800 (seeded 乱数列 400 本 ×
  k ∈ [2,13]) / G3-ENGINE 5,952 (NumL エンジン格子 k ∈ [2,9] ×
  a ∈ [7,30] × v ∈ [0,30]、d_k vs 分解の完全整数一致) /
  G4-INST 2,325 (k ∈ {5,6,7} ブラケットインスタンスを生 NumL
  組合せと照合、K8414/K8418 交差タイ + k=7 フォワードタイ)。
  捏造テスト 2 種 fail-closed 確認 (engine +1・係数公式
  (k−1−j) → (k−j)、いずれも検出・exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Lemma BRACKET-DECOMP は hand proof 付き全称代数補題 (シフト
  演算子による係数比較、吸収恒等式が唯一の外部恒等式)。
  エピステミック階層: (i) 補題本体は純代数・hand proof、機械は
  k ∈ [2,40] の係数残差・乱数列・NumL エンジン格子で完全数
  支持、(ii) 帰結1・2 は既証明定理 (K8404/K8409/K8411/K8413/
  K8414/K8418) との接続で、G-k-POS 一般 k は未証明 (k=5,6 のみ
  既証明・観測パターンは予想として明記)。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner
  専権。
