---
id: K8399
title: "CAPS クロス除数問題 D(p,4) M∈{0..4} スライス地図: Theorem RAW-STEP-4-M0-REFUTED (a=6 全 v≥5・a=7 v≥19 で s₄ ≤ 5s₃、証明書付き全称) + Theorem M0-DP4-A67 (a∈{6,7} の M=0 全盤面で D(p,4) > 0、全称) — NEWTON-PAIR (H1) が M=0 で必要条件であることの最初の実証・K8389 例外5盤面の p<M+1 拡張センサス"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, row0-newton-entries, raw-step-4, m0-slice, slice-map, d-p-4, newton-pair-h1-necessity, refutation, all-coefficient-certificates, shifted-certificate, census-observations, exception-boards, k8389-tie, conjecture-m0-dp4-alla]
relations:
  - extends K8365
  - extends K8398
  - extends K8396
  - extends K8397
  - extends K8377
  - related K8389
  - related K8390
  - related K8391
  - related K8392
  - related K8393
  - related K8395
artifacts:
  - research/experiments/caps-m4row-m0dp4-20270101/README.md
  - research/experiments/caps-m4row-m0dp4-20270101/scripts/verify_m0_dp4.py
  - research/experiments/caps-m4row-m0dp4-20270101/output/m0_dp4_verification.json
  - research/experiments/caps-m4row-m0dp4-20270101/MANIFEST.sha256
scope: |
  K8365 ROW-0-DOMINANCE の Newton 係数プログラムの M∈{0..4} スライスを直接計算で埋める。
  D(p,4) の全行正値性は M∈{5..16} で出版済み (K8390..K8392 + K8393 + K8395 Cor.2)。
  M∈{0..4} は本 item まで未カバー。K8396 は u=4 証明書族の M 依存性をセンサスし
  M=0 が唯一の完全汚染スライス (D4-exact 全15係数負) であることを示したが、
  RAW-STEP-4 自体の M=0 での真偽は値レベルで未確定だった。本 item は
  (1) RAW-STEP-4 の M=0 での反例を全称証明 (2) D(p,4) の M=0 a∈{6,7} 全称証明
  (3) M∈{1..4} 窓の例外盤面の完全特定 (K8389 と同一の5盤面 + p<M+1 違反の新規 pin)
  を確定する。

  **Theorem RAW-STEP-4-M0-REFUTED (全称・証明書検証済み)**: RAW-STEP-4
  (s₄ > (M+5)s₃) は M=0 スライスで失敗する。
  - a=6: 全盤面 (v ≥ 5) で E₆(k) = s₄−5s₃ at v=5+k =
    −34523400 −35237930k −14659225k² −3104065k³ −333935k⁴ −14565k⁵
    (全係数厳密に負) → 全 k ≥ 0 で E₆(k) < 0。
  - a=7: E₇(k) at v=6+k =
    1730280960 +1374541560k +408783240k² +50501970k³ +728010k⁴ −363690k⁵ −22770k⁶。
    k∈[0,12] (v=6..18) で正 (13値 pin)、k ≥ 13 で負 (k=13..18 の直接 pin 6値 +
    シフト証明書 E₇(19+x) = −1355081832000 −483691247280x −64592369460x²
    −4330678770x³ −157122090x⁴ −2959470x⁵ −22770x⁶ 全係数負 → v ≥ 25)。
    最初の非正 v は厳密に 19。
  - a ≥ 8 は a∈{8..25} で E_a(k) 全係数非負 (センサス・非全称)。
  これは Lemma NEWTON-PAIR (K8398) の仮説 (H1) が M=0 で本当に必要条件であることの
  最初の実証であり、任意の M スライスにおける RAW-STEP-4 の最初の反例。
  K8396 の「M=0 完全汚染」センサスと値レベルで整合する。

  **Theorem M0-DP4-A67 (全称・証明書検証済み)**: a∈{6,7} の M=0 全盤面
  (v ≥ a−1) で D(p,4) > 0 (p∈{0,1} の両行)。
  証明: M=0 盤面では NumL_a(a,0,v) = 0 (各項が零因子を持つ: t1,t2 は
  prod_{i=0..3}(tv−i)、t3,t4 は明示的 t 因子、t5 は prod_{i=0..a−1}(tv−i)、
  t6 は (t−1)t 経由)。よって d₅(0) = s₄ − 5s₃ + 10s₂ − 10s₁ + 5s₀ であり、
  d₅(0) と d₄(1) の k 多項式 (v = a−1+k) が全係数厳密に正:
  a=6: d₄(1) = 25293600 +27407040k +11642184k² +2429304k³ +249360k⁴ +10080k⁵、
  d₅(0) = 11342400 +13319280k +5947560k² +1278480k³ +133200k⁴ +5400k⁵。
  a=7: d₄(1) = 7492899168 +7456942944k +3087116280k² +680287248k³ +84129624k⁴
  +5533920k⁵ +151200k⁶、d₅(0) = 5291192160 +5229122400k +2147965560k²
  +469193040k³ +57451320k⁴ +3736800k⁵ +100800k⁶。
  a=6 では RAW-STEP-4 が失敗しているのに d₅(0) > 0 が成り立つ:
  NEWTON-PAIR の十分条件は必要ではない (H1 は必要だが十分でない)。

  **Census M0-DP4-A8UP (有限・非定理)**: a∈{8..30}, v∈[a−1, a+14] の M=0
  全 368 盤面で D(p,4) > 0 (違反 0)。RAW-STEP-4-M0 は a∈{8..25} で値レベル成立。
  **Conjecture M0-DP4-ALLA**: 全 M=0 盤面で D(p,4) > 0 (a ≥ 8 部分は未解決。
  ルート: E_a(k) 係数族の非負性の全称化、K8396 GEN (a) と同じ壁)。

  **Census M14-DP4-EXCEPTIONS (有限・非定理)**: M∈{1..4}, a∈[6,40], v∈[2,45]
  (625盤面) の窓で D(p,4) ≤ 0 は正確に5盤面 {(6,2),(6,3),(6,4),(7,2),(8,2)}
  (= K8389 の d_{M+5}(0) ≤ 0 盤面と同一集合)・計12違反。違反 p 集合:
  (6,2):{0,1,2}, (6,3):{0,1,2}, (6,4):{1,2}, (7,2):{1,2,3}, (8,2):{3}。
  p = M+1 の違反はすべて K8389 の出版値と一致。p < M+1 の違反 (例: (6,2) p=0) は
  新規 pin データ。M∈{3,4} は窓内違反 0。D(p,3) の例外盤面 {(6,2),(7,2)}
  (K8398) はこの5盤面の部分集合。

  **意味**: D(p,4) の M スライス地図が完成: M=0 は a∈{6,7} 全称証明 + a∈{8..30}
  センサス 0違反、M∈{1,2} は例外正確に5盤面、M∈{3,4} は窓内 0違反 (全称化は
  RAW-STEP-4 M∈{3,4} が必要・未解決)、M∈{5..16} は既に全称証明済み。

  **次課題**: (i) Conjecture M0-DP4-ALLA の全称化 (a ≥ 8)、
  (ii) M∈{3,4} の D(p,4) 全称化 (K8396 GEN ルート)、
  (iii) 例外5盤面の p<M+1 違反の構造説明 (なぜ (6,2),(6,3) は全 p で破れ、
  (8,2) は p=3 のみか)。

evidence: |
  検証 kit research/experiments/caps-m4row-m0dp4-20270101/
  (README.md + scripts/verify_m0_dp4.py + output/m0_dp4_verification.json
  + MANIFEST.sha256): 6 ゲート 2,933 チェック ALL PASS exit 0、0.5秒。
  決定論的 (再実行で byte-identical 確認済み)。stdlib のみ・int/Fraction 完全数・
  fail-closed。G1-REG 196: engine 回帰 (K8398 col-3 pin・M=0 での
  NumL_a(a,0,v)=0・d₅(0) 展開同一性・s 値 pin)。G2-REFUTE 267: E₆/E₇ k 多項式
  再導出+pin、E₇ v=6..24 の19値 pin (13正・6負)、シフト19証明書、最初の非正 v=19。
  G3-A67 440: 定理証明書 4本 (全係数正) + engine tie k=0..24。G4-M0CEN 1996:
  M=0 センサス 368盤面 0違反 + E_a(k) 非負 a∈{8..25}。G5-M14CEN 10: 625盤面窓
  の違反が pinned 12件と厳密一致。G6-TIE 24: K8389 d_{M+5}(0) pin 5値・
  K8398 col-3 tie・5盤面 = d_{M+5}(0)≤0 盤面集合・D(p,3) 例外の部分集合性。
  check.py/build.py は PC 到達不可のため未実行。11×11 空盤は UNKNOWN のまま。
verdict: |
  本 item の定理2件は全称・証明書機械検証済み (RAW-STEP-4-M0-REFUTED は
  「RAW-STEP-4 が M=0 で失敗する」ことの全称主張、M0-DP4-A67 は
  「D(p,4) > 0」の全称主張)。センサス2件 (M0-DP4-A8UP・M14-DP4-EXCEPTIONS)
  は有限観測であり定理として主張しない。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
