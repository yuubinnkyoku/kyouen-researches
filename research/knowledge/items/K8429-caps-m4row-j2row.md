---
id: K8429
title: "CAPS クロス除数問題 t=0 列の k=a−1 行（j=2 スライス＝a=k+1 例外行）完全決定: Theorem J2-ROW-CLOSED (d_{a−1}(0)|(a,v) の全 a ≥ 5・全 v ≥ 0 での陽閉形式 (a−1)!·(e_{a−1}(v)+C(a,2)e_a(v)+S(a+1,a−1)c_a(v))・e_a/c_a は K8427 と同一式・e_{a−1} は11項の新規陽形式) + Lemma STIR-TOP3 (Δ^{a−1}P(0) の3係数 Stirling 帰着・K8427 STIR-TOP2 の拡張) + Corollary J2-V1-NEG (v=1 全域負・4次q(a)=3a⁴−26a³+73a²−50a+216>0 の単調性チェーン証明・K8425 AK1-UNIV 開放課題(a)のv=1部分を全称解決し a=k+1 行は全 k ≥ 2 で v=1 負と確定) + Corollary J2-V2-NEG (v=2 は全 a ≥ 4 で負・a=3 の +8 が唯一例外・K8401 STAIR-T0 (v=2,j=2) を a ≥ 6 から a ≥ 4 に鋭化し独立第2証明) + Theorem J2-V3-CLASS (v=3 は負 ⟺ a ∈ {5} ∪ [32,∞)・K8401 A_2(v=3)=32 の独立導出・a=5 ピンは彼らの定義域外の新規)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, j2-slice, ak1-exception-row, sign-structure, closed-form, stirling-reduction, degree-pairing, exponential-polynomial, staircase-thresholds, machine-complete, v1-column, v2-column, v3-column]
relations:
  - extends K8427
  - extends K8425
  - extends K8401
  - depends-on K8400
  - depends-on K8406
  - depends-on K8427
  - related K8402
  - related K8422
  - related K8428
artifacts:
  - research/experiments/caps-m4row-j2row-20270101/README.md
  - research/experiments/caps-m4row-j2row-20270101/scripts/verify_j2row.py
  - research/experiments/caps-m4row-j2row-20270101/output/j2row_verification.json
  - research/experiments/caps-m4row-j2row-20270101/MANIFEST.sha256
scope: |
  t=0 列 d_k(0)|(a,v) の第2対角近傍行 k=a−1（K8401 の j 規約では
  j=2 スライス、固定 k 側からは a=k+1 例外行そのもの）は、
  K8401 STAIR-T0 が v ≥ 2 を F_j/G_j ピン＋Taylor 証明書で per-j
  決定し、K8425 AK1-UNIV が k ∈ [5,8] の {1,2} を証明・k ∈ [9,13]
  を観測していたが、(i) 陽閉形式は未出版（K8401 は φ_j/γ_j の
  存在のみ）、(ii) v=1 は K8401 の EXP-POLY の定義域外で全く
  未開拓、(iii) 小 a 端 (a ∈ {4,5}) は K8401 の定義域
  a ≥ max(6,j) の外、だった。本項目はこの行を陽閉形式で完全決定し、
  v ∈ {0,1,2,3} の符号を全称的に閉じる。

  **Lemma STIR-TOP3 (hand proof)**: 次数 ≤ a+1 の任意の多項式 P に
  つき Δ^{a−1}P(0) = (a−1)!·([t^{a−1}]P + C(a,2)·[t^a]P +
  S(a+1,a−1)·[t^{a+1}]P)、S(a+1,a−1) = C(a+1,3) + 3C(a+1,4)。
  Δ^{a−1}t^i|₀ = (a−1)!·S(i,a−1)（第二種 Stirling）と
  S(a−1,a−1)=1・S(a,a−1)=C(a,2)・S(a+1,a−1)=C(a+1,3)+3C(a+1,4)
  による。K8427 STIR-TOP2（上位2係数で k=a 行）の3係数版で、
  上位3係数で k=a−1 行が同じ構造で落ちる。

  **Theorem J2-ROW-CLOSED (hand proof・機械検証)**: 全整数 a ≥ 5・
  全整数 v ≥ 0 について d_{a−1}(0)|(a,v) = (a−1)!·(e_{a−1}(v) +
  C(a,2)·e_a(v) + S(a+1,a−1)·c_a(v))。S1 = a(a−1)/2−6、
  S3 = a(a−1)/2、T = (a−1)(a−2)/2、E2 = e₂{4..a−1}、
  Q2 = e₂{1..a−1}、E2c6 = e₂{1..a−2} として

    e_{a−1}(v) = −4S1·v⁴(v+1)^{a−5} − 24v³(v+1)^{a−4}
      + 2E2·v³(v+1)^{a−6} + 2S1(3v²+v³)(v+1)^{a−5}
      + 2(2v+3v²)(v+1)^{a−4} + 2S3·v(v+1)^{a−2}
      − Q2(v+1)^{a−3} − aS3(v+1)^{a−2} + 2S3·v^{a−1}
      − E2c6·v^{a−3} − T·v^{a−2}

  （a=5 では E2=0 により第3項は 0）。e_a・c_a は K8427
  DA-ROW-CLOSED と**同一の式**（検証的接続）。証明: NumL の6項の
  t 次数は t2,t4,t6 が a+1、t1,t3,t5 が a（K8400 と整合）。
  STIR-TOP3 により上位3係数のみで決まる。各項の [t^{a−1}] は
  次数ペアリングで陽計算できる（kit G1 が per-term pin を
  a ∈ [6,14] × v ∈ {0,1,2,3} で機械検証）。**開発中の実際の誤り**:
  t5 の pin は −S3·v^{a−1} であり −S3·v^{a−2} ではない（v=1 では
  両者が一致するため v=1 限定検証では検出不能だった。v ≥ 2 の
  grid 検証で発見・修正、kit の tamper T2 がこの誤りを恒久検出）。

  **Corollary J2-V1-NEG (AK1-V1-UNIV)**: v=1 では閉形式が崩壊して
  D1(a) := d_{a−1}(0)|(a,1)/(a−1)! = 2^{a−6}·F(a) + G(a)、
  F(a) = −(3a⁴−26a³+73a²−50a+216)/4、G(a) = −(a−1)(a−2)。
  q(a) = 3a⁴−26a³+73a²−50a+216 は q(5)=416>0・q'(5)=230>0・
  q''(5)=266>0・q'''(a)=72a−156>0 (a≥5) の単調性チェーンで
  a ≥ 5 全域正。よって F<0・G<0 → D1(a) < 0（全 a ≥ 5）。
  k 表示: d_k(0)|(k+1,1) = −k!·[2^{k−5}(3k⁴−14k³+13k²+30k+216)/4
  + k(k−1)] < 0（全 k ≥ 4）。K8425 pin（a=3: −16、a=4: −144）と
  合わせて **a=k+1 例外行は全 k ≥ 2 で v=1 負**。K8425 AK1-UNIV
  開放課題 (a) の v=1 閉形式部分を解決、観測だった k ∈ [9,13] を
  含む全 k に全称化。

  **Corollary J2-V2-NEG**: v=2 では D2(a) = 3^{a−6}·P(a) +
  2^{a−1}·Q(a)（P, Q は a の4次、係数は kit G4 に pin）。
  −6P(a) = a³(33a−464) + (1323a²−892a+3648) で 33·15−464 = 31>0
  （線形増加）かつ判別式 −18509552 < 0 → P(a) < 0 (a ≥ 15)。
  −32Q(a) = (a⁴+6a³) + (19a²−50a+24) で 19·3²−50·3+24 = 45>0
  （導関数正）→ Q(a) < 0 (a ≥ 3)。よって a ≥ 15 は両項負、
  窓 [5,15) は完全列挙 → **D2(a) < 0（全 a ≥ 5）**。K8425 pin
  a=4: −1152 と合わせて v=2 は**全 a ≥ 4 で負**、a=3 の +8 が
  行の唯一の非負セル。K8401 STAIR-T0 (v=2, j=2)（a ≥ 6）を
  a ≥ 4 に鋭化し、独立の第2証明を与える。

  **Theorem J2-V3-CLASS**: v=3 では D3(a) = 4^{a−6}·P₃(a) +
  3^{a−3}·Q₃(a)。−4P₃(a) = a³(45a−1526) + (3519a²−2038a+11112)
  で 45·35−1526 = 49>0・判別式 < 0 → P₃(a) < 0 (a ≥ 35)。
  −6Q₃(a) = (3a⁴+8a³) + (75a²−110a+24) で 75·2²−110·2+24 = 104>0
  → Q₃(a) < 0 (a ≥ 2)。窓 [5,35) は完全列挙し、**d_{a−1}(0)|(a,3)
  < 0 ⟺ a ∈ {5} ∪ [32,∞)**、a ∈ [6,31] で正。K8401 STAIR-T0 の
  A_2(v=3) = 32（彼らの j=2 はこの行）を**独立の手法**（陽閉形式＋
  2次不等式証明書 vs 彼らの EXP-POLY/TIE-UNIV＋Taylor 証明書）で
  再導出し相互検証。a=5 ピン (−41472) は彼らの定義域 a ≥ 6 の外。
  K8425 pin a=4: −3672、a=3: +1272 も合わせ、行全体の v=3 符号が
  完全確定。

  **AK1 例外行の現在地**: a=k+1 行（k ≥ 2）の負値例外集合は
  v=1: 全 k ≥ 2、v=2: 全 k ≥ 3（k=2 が唯一例外）、
  v=3: k ∈ {3,4} ∪ [31,∞)。すなわち K8425 AK1-UNIV の
  「例外集合はちょうど {1,2}」パターンは k ∈ [5,30] でのみ成立し
  **k ≥ 31 で {1,2,3} に成長する**（K8401 A_2(v=3)=32 の帰結を
  AK1 文脈で明示化。T9/T10-EXACT (K8426/K8428) の固定 k 側
  例外行 law とは直交する行方向の構造）。

  **Corollary J2-V0-ZERO**: d_{a−1}(0)|(a,0) = 0（全 a ≥ 5）。
  K8425「v=0 は k ≤ a で構造的ゼロ」の j=2 インスタンス（整合
  確認、新規主張ではない）。NumL(a,t,0) = −(t)_{a+1}（falling
  factorial）という構造式も kit G6 で機械確認。

  **構造タイ**: [v^{a−1}]d_{a−1}(0)|(a,v) = 3(a−5)·C(a,2)·(a−1)!
  （K8422 NUML-LEAD の k=a−1 インスタンス、K8427 log メモの
  機械確認、a ∈ [6,12]）。D_v は v ≥ 2 で特性多項式
  (x−(v+1))⁵(x−v)⁵・v=1 で (x−2)⁵(x−1)³ の線形漸化式を満たし
  （kit G8、K8401 TIE-UNIV 構造）、閉形式と engine の一致は
  v ∈ [0,150] ∪ {200,500,1000} の各 v で連続 10 点（= 4j+2, j=2）
  以上確認済みにつき TIE-UNIV により各 v 全 a ≥ 5 に全称化。

evidence: |
  専用 kit research/experiments/caps-m4row-j2row-20270101/
  (README.md + scripts/verify_j2row.py + output/j2row_verification.json +
  MANIFEST.sha256):
  9ゲート ALL PASS 9,378チェック ~3.6秒・決定論的（再実行で
  byte-identical、出力 JSON md5 6f7485719617a695d2cb9f69c010d352）・
  stdlibのみ・完全数 (int/Fraction)・fail-closed。
  G1-IDENT 2345（密グリッド a ∈ [5,25] × v ∈ [0,20] + sparse
  a ∈ {30,40,60,100} + TIE-UNIV 連続 run v ∈ [0,150] ∪ {200,500,1000}
  × a ∈ [5,14] + per-term [t^{a−1}] pin a ∈ [6,14] × v ∈ {0..3} +
  e_a/c の K8427 タイ）/ G2-STIR3 56（Stirling pin + NumL への
  帰着適用）/ G3-V1 418（崩壊恒等式 a ∈ [5,59] + 4次単調性
  チェーン + 負値 + K8425 pin）/ G4-V2 2963（崩壊 a ∈ [5,119] +
  証明書 + 窓列挙 + 負値 + pin）/ G5-V3 3001（崩壊 + 証明書 +
  分類 NEG ⟺ {5} ∪ [32,∞) + K8401 tie + pin）/ G6-V0 176（恒等ゼロ +
  falling factorial 構造式 + K8425 V0-TOP tie）/ G7-VLEAD 14 /
  G8-REC 227（漸化式 v ∈ {1,2,3,7,50}）/ G9-AK1 178（a=k+1 行
  センサス k ∈ [2,59] + AK1-UNIV tie）。
  捏造テスト 8種すべて検出・exit 1（engine t依存破壊、開発中に
  実際に発生した t5 pin の v^{a−1}→v^{a−2} 誤り、v=3 閾値 32→31、
  4次定数、v=2 証明書基底 15→14、v-lead 係数、v=0 構造破壊、
  漸化式係数）。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Lemma STIR-TOP3 は標準的 Stirling 恒等式に基づく hand proof 付き
  全称。Theorem J2-ROW-CLOSED は hand proof（次数ペアリング、
  per-term pin で機械確認）+ 密グリッド/TIE-UNIV 連続 run による
  機械検証（v ∈ [0,150] ∪ {200,500,1000} は TIE-UNIV で全称化、
  それ以外の v は hand proof の v 一様性で全称）。v=1/v=2/v=3 の
  符号定理は崩壊恒等式（閉形式の代数的帰結として全称）+ 陽証明書
  （2次不等式と単調性、有限窓は完全列挙）で全称。J2-V0-ZERO は
  K8425 既知事実の整合タイ。AK1 例外集合の成長（k ≥ 31 で v=3
  参加）は K8401 A_2(v=3)=32 と本項目の独立導出の双方から従う。
  有限センサス (G9) は補助的証拠としてのみ扱い、全称主張は証明書
  に基づく。verdicts は不消費。WIN/LOSS 判定は chain owner 専権。
