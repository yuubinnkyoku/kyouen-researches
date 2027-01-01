---
id: K8427
title: "CAPS クロス除数問題 t=0 列の k=a 対角行完全決定: Theorem DA-ROW-CLOSED (d_a(0)|(a,v) の全 a ≥ 5・全 v での陽閉形式 a!·(e_a(v) + (a(a+1)/2)·c_a(v))・c_a は K8400 LEAD-T0 と同一式。hand proof: STIR-TOP2 帰着 + 6項次数ペアリング) + Lemma STIR-TOP2 (Δ^a P(0) = a!·([t^a]P + C(a+1,2)[t^{a+1}]P)・次数 ≤ a+1) + Corollary DA-V1-NEG (d_a(0)|(a,1) = −a!·(2^{a−5}(3a²−7a+28)+2a) < 0・全 a ≥ 5・判別式 −287 < 0) + Theorem DA-ROW-COMPLETE (対角行の統一完全分類: v=0 構造的ゼロ・v ≥ 1 で負 ⟺ v ≤ v⁺(a)・v⁺ = 1,1,∞,∞,7,4,3,3,3,… — K8402 (v ≥ 2) と K8425 (a ≤ 5) の最後のギャップ a ≥ 6 の v=1 を閉じる)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, diagonal-row, sign-structure, structural-zero, closed-form, stirling-reduction, degree-pairing, machine-complete, v1-column, vplus-table, k-equal-a-row]
relations:
  - extends K8400
  - extends K8402
  - extends K8425
  - depends-on K8400
  - depends-on K8402
  - depends-on K8425
  - depends-on K8406
  - related K8401
  - related K8418
  - related K8422
artifacts:
  - research/experiments/caps-m4row-darow-20270101/README.md
  - research/experiments/caps-m4row-darow-20270101/scripts/verify_darow.py
  - research/experiments/caps-m4row-darow-20270101/output/darow_verification.json
  - research/experiments/caps-m4row-darow-20270101/MANIFEST.sha256
scope: |
  t=0 列 d_k(0)|(a,v) の対角行 k=a は、コーナー (K8425: a ≤ 5 の
  4 行)、K8402 DA-SIGN-COMPLETE (a ≥ 6, v ≥ 2 の符号分類)、
  K8400 LEAD-T0 (k=a+1 行・最高次係数 c_a) によってほぼ決定済み
  だったが、**a ≥ 6 の v=1 だけが未カバー**だった (K8402 の定義域は
  v ≥ 2、T_k-EXACT 系は定義域 a ≥ k+1 側のため k=a 行を決して
  含まない)。本項目は対角行を陽閉形式で完全決定し、最後のギャップ
  を閉じる。

  **Lemma STIR-TOP2 (hand proof)**: 次数 ≤ a+1 の任意の多項式 P に
  ついて Δ^a P(0) = a!·([t^a]P + C(a+1,2)·[t^{a+1}]P)。標準恒等式
  Δ^a t^i|₀ = a!·S(i,a)（第二種 Stirling 数）と S(i,a) = 0 (i < a)、
  S(a,a) = 1、S(a+1,a) = C(a+1,2) による。K8400 が [t^{a+1}] のみで
  k=a+1 行を得たのに対し、上位 2 係数を使うと k=a 行が同じ構造で
  落ちる。この repo の新しい証明道具。

  **Theorem DA-ROW-CLOSED (hand proof・機械検証)**: 全整数 a ≥ 5・
  全整数 v について d_a(0)|(a,v) = a!·(e_a(v) + (a(a+1)/2)·c_a(v))。
  S1 = a(a−1)/2−6、S3 = a(a−1)/2、T = (a−1)(a−2)/2 として

    e_a(v) = 4v⁴(v+1)^{a−4} − 2v³S1(v+1)^{a−5}
           − 2(3v²+v³)(v+1)^{a−4} − 2v(v+1)^{a−1}
           + S3(v+1)^{a−2} + a(v+1)^{a−1} − 2v^a + Tv^{a−2} + v^{a−1}

    c_a(v) = 2(v+1)^{a−4}v³ − (v+1)^{a−1} − v^{a−1}

  証明: NumL の 6 項の t 次数は t2, t4, t6 が a+1、t1, t3, t5 が a
  (K8400 と整合)。STIR-TOP2 により d_a 行は上位 2 係数のみで決まる。
  各項の [t^a], [t^{a+1}] は次数ペアリングで陽計算できる
  ([t^{n−1}]∏_{j∈J}((v+1)t−j) = −(v+1)^{n−1}ΣJ、
  [t^{n−1}]∏_{i∈I}(vt−i) = −v^{n−1}ΣI、t2 の 5 次前因子
  (t²−t)(v³t³−3v²t²+2vt) = v³t⁵−(3v²+v³)t⁴+(2v+3v²)t³−2vt²)。
  e_{a+1} = 2(v+1)^{a−4}v³ − (v+1)^{a−1} − v^{a−1} = c_a(v) は
  K8400 LEAD-T0 の最高次係数と**同一の式**（検証的接続）。
  a=4 は S1 = 0 規約で同じ閉形式が成立 (engine 恒等式で確認)、
  a ∈ {2,3} では次数構造が変わるためコーナー (K8425) が担当。

  **Corollary DA-V1-NEG (hand proof)**: v=1 では閉形式が崩壊して
  d_a(0)|(a,1) = −a!·(2^{a−5}(3a²−7a+28)+2a) < 0 (全 a ≥ 5)。
  3a²−7a+28 は判別式 49−336 = −287 < 0・leading 3 > 0 により
  全実数で正。a ∈ {2,3,4} はコーナー pin: −18, −48, −768。
  漸近形 d_a(0)|(a,1) ~ −3a²·2^{a−5}·a!。**対角行の最後の未決定
  セル族 (a ≥ 6, v=1) を閉じる新結果**。

  **Theorem DA-ROW-COMPLETE (合成)**: k=a 対角行は全 a ≥ 2・全
  v ≥ 0 で完全分類: v=0 は構造的ゼロ、v ≥ 1 では d_a(0)|(a,v) < 0
  ⟺ v ≤ v⁺(a)、v⁺(a) = 1, 1, ∞, ∞, 7, 4, 3, 3, 3, …
  (a = 2,3,4,5,6,7,8,9,10,…)。v=1 全負は本項目、v ≥ 2 (a ≥ 6) は
  K8402、a ≤ 5 は K8425 コーナー (a ∈ {4,5} は全 v ≥ 1 で負 =
  v⁺ ∞、a ∈ {2,3} は v=1 のみ負)。K8402 の v⁺ 表に v=1 行と小 a を
  接続した統一表。フリップ点の非単調性 (1,1,∞,∞,7,4,3,3,…) は
  対角行の特徴的な構造。

  閉形式は K8402 の例外ボード値 ((6,2..7), (7,2..4)) と正値スポット
  ((6,8), (7,5), (8,4), (10,4)) を全て厳密に再現する (G4)。

  **開放課題**: (a) k=a−1 行 (j=2 スライス) の v=1 列: 3 係数帰着
  (S(a,a−1) = C(a,2)、S(a+1,a−1) = a(a+1)(a+3)/4 系…実際は
  S(a+1,a−1) = C(a+1,3)+3C(a+1,2) 等) で同様の閉形式が狙えるが、
  d_{a−1}(0)|(3,1) = +48 > 0 など対角行とは符号構造が異なる。
  (b) AK1-UNIV (K8425) の a=k+1 行 v=1 閉形式との接続: 本項目の
  STIR-TOP2 は k=a に特化するが、Δ^k (k < a) への一般化
  (上位 a+1−k+1 係数) は一般行の閉形式化への道。
  (c) v⁺(a) の非単調性 (特に a ∈ {4,5} の ∞ と a=6 の 7) の構造的
  説明。
evidence: |
  専用 kit research/experiments/caps-m4row-darow-20270101/
  (README.md + scripts/verify_darow.py +
  output/darow_verification.json + MANIFEST.sha256):
  8 ゲート ALL PASS (~1.2 秒・3,774 チェック)・決定論的
  (再実行で byte-identical・出力 JSON md5
  70d7fb4220ef6a7670f5947c481dd99b)・stdlib のみ・完全数
  (int/Fraction)・fail-closed。
  G1-ENGINE-TIE 944 (閉形式 vs engine: a ∈ [5,40] × v ∈ [0,25]
  936 ボード + スパース点 (61,50),(80,13),(100,7),(150,9),(64,33),
  (200,5),(120,20),(90,45) 全て厳密一致) /
  G2-V1-COLLAPSE 468 (v=1 崩壊恒等式 a ∈ [5,200] + engine 照合
  a ∈ [5,80] + 判別式 pin −287 + 全称負値 a ∈ [5,200]) /
  G3-V0-ZERO 56 (閉形式が v=0 構造的ゼロを再現 a ∈ [5,60]) /
  G4-K8402-TIE 866 (K8402 例外ボード値 13 点の engine pin +
  閉形式 pin + v ≥ 2 符号分類整合 a ∈ [6,40] × v ∈ [2,25]) /
  G5-STIR-TOP2 87 (決定論的 LCG 多項式による Δ^a 帰着の検証・
  次数 a+1, a, a−1 (消滅) の 3 ケース × a ∈ [2,30]) /
  G6-PER-TERM 288 (6 項それぞれの [t^a], [t^{a+1}] を a+2 点
  補間で抽出し hand-proof ピンと照合・a ∈ [5,12] × v ∈ {1,2,3}) /
  G7-CORNER-TIE 51 (K8425 pin −18/−48/−768/−9360 + (4,4),(5,5)
  全負 (v ≤ 10) + (2,2),(3,3) v ≥ 2 正 + a=5 閉形式境界照合) /
  G8-ROW-COMPLETE 1,014 (統一 v⁺ 分類表の有限クロス照合
  a ∈ [2,40] × v ∈ [0,25])。
  捏造テスト 7 種 fail-closed 確認 (engine t=3 選択的破壊・
  S3 シフト・T シフト・c_a の v³ 係数 2→3・v=1 崩壊の二次項 +1・
  STIR-TOP2 の C(a+1,2)+1・per-term t4 ピンの a→a+1、いずれも
  検出・exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  DA-ROW-CLOSED・STIR-TOP2・DA-V1-NEG は hand proof + 機械完全:
  閉形式の engine 照合 (G1) は有限グリッドだが、証明自体は
  次数ペアリングによる全称議論 (項ごとの [t^a], [t^{a+1}] 陽計算 +
  STIR-TOP2) であり、G6 が per-term ピンで導出の各ステップを照合、
  G5 が帰着補題を独立に検証する。G1 のスパース点 (最大 (200,5)) は
  大 (a,v) での数値健全性確認。DA-ROW-COMPLETE は既刊全称定理
  (K8402, K8425) と本項目の合成であり、G8 は統一表の有限クロス
  照合 (全称性は各成分定理に由来)。
  verdicts は不消費。adoption-pending scratch。
  WIN/LOSS 判定は chain owner 専権。
